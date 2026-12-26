#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

files=(
  docker-compose.yml
  pages/tjarksievers.de/docker-compose.yml
  pages/sunflower.tjarksievers.de/docker-compose.yml
  pages/monitoring.tjarksievers.de/docker-compose.yml
  pages/nc.tjarksievers.de/docker-compose.yml
  pages/mtg.tjarksievers.de/docker-compose.yml
  pages/usa.tjarksievers.de/docker-compose.yml
  pages/saboga.tjarksievers.de/docker-compose.yml
)

COMPOSE_FILE=$( IFS=:; printf '%s' "${files[*]}" )
export COMPOSE_FILE
# Pin the project name so container naming stays stable across deploys.
export COMPOSE_PROJECT_NAME=tjarksieversde

# List of build services as "service<TAB>context" lines.
build_ctx=$(docker compose config --format json | python3 -c '
import json, os, sys
d = json.load(sys.stdin)
for name, s in d["services"].items():
    b = s.get("build")
    if b:
        ctx = b["context"] if isinstance(b, dict) else "."
        print(f"{name}\t{os.path.relpath(ctx, os.getcwd())}")
')
[ -n "$build_ctx" ] || { echo "No build services found"; exit 1; }

# Tag each image with the git tree hash of its build context. A service whose
# files did not change keeps its tag, so the server does not pull or recreate
# it. The <SERVICE>_TAG variables are interpolated into the image: fields of
# the compose files.
while IFS=$'\t' read -r svc ctx; do
  tag=$(git rev-parse --short=12 "HEAD:$ctx")
  var="$(printf '%s' "$svc" | tr '[:lower:]-' '[:upper:]_')_TAG"
  export "$var=$tag"
  echo "image tag for $svc: $tag"
done <<< "$build_ctx"

# List of build services as "service<TAB>image<TAB>context<TAB>dockerfile",
# with the tags exported above interpolated into the image names.
build_list=$(docker compose config --format json | python3 -c '
import json, os, sys
d = json.load(sys.stdin)
for name, s in d["services"].items():
    b = s.get("build")
    if b:
        ctx = b["context"] if isinstance(b, dict) else "."
        dockerfile = b.get("dockerfile", "Dockerfile") if isinstance(b, dict) else "Dockerfile"
        image = s.get("image", "")
        print(f"{name}\t{image}\t{os.path.relpath(ctx, os.getcwd())}\t{dockerfile}")
')

# Build and push all images in parallel on this machine, using the registry as
# BuildKit cache so unchanged layers are neither rebuilt nor re-uploaded.
echo "Building and pushing images in parallel..."
pids=()
while IFS=$'\t' read -r svc image ctx dockerfile; do
  # Tags are immutable (they are the git tree hash of the build context), so
  # if the tag is already in the registry the image does not need rebuilding.
  if docker buildx imagetools inspect "$image" >/dev/null 2>&1; then
    echo "image $image already in registry, skipping build"
    continue
  fi
  # Cache ref is the image name without its tag, plus the fixed "buildcache"
  # tag (a reference like name:<tag>:buildcache would be invalid).
  cache_ref="${image%%:*}:buildcache"
  docker buildx build --push \
    --provenance=false \
    --cache-from "type=registry,ref=${cache_ref}" \
    --cache-to "type=registry,ref=${cache_ref},mode=max" \
    --tag "$image" \
    --file "${ctx}/${dockerfile}" \
    "$ctx" &
  pids+=("$!")
done <<< "$build_list"
status=0
if [ "${#pids[@]}" -gt 0 ]; then
  for pid in "${pids[@]}"; do
    wait "$pid" || status=1
  done
fi
if [ "$status" -ne 0 ]; then
  echo "Image build failed"
  exit 1
fi

services=$(printf '%s\n' "$build_list" | cut -f1)

# Remember which saboga-api image is running before up -d, so migrations can
# be skipped when the image did not change (migrations ship with the image).
running_api_image=$(docker --context=production inspect --format '{{.Config.Image}}' saboga-api 2>/dev/null || true)

echo "Pulling images on the server..."
docker --context=production compose pull $services

echo "Deploying..."
# up -d recreates only containers whose image or config changed and starts any
# that are stopped, so unchanged services are not restarted.
docker --context=production compose up -d

wanted_api_image=$(docker compose config --format json | python3 -c '
import json, sys
print(json.load(sys.stdin)["services"]["saboga-api"].get("image", ""))
')
if [ -n "$running_api_image" ] && [ "$running_api_image" = "$wanted_api_image" ]; then
  echo "saboga-api image unchanged ($wanted_api_image), skipping migrations"
else
  echo "Migrating database..."
  docker --context=production compose run --rm saboga-manage python manage.py migrate
fi
