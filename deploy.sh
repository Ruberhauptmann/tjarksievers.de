set -euo pipefail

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
# Pin the project name so image names stay stable across deploys.
export COMPOSE_PROJECT_NAME=tjarksieversde

echo "Building images in parallel..."
# Build each image in its own background job; a single `compose build` would
# build them sequentially.
build_services=$(docker compose config --format json \
  | python3 -c 'import json,sys; print(" ".join(k for k,v in json.load(sys.stdin)["services"].items() if "build" in v))')

pids=()
for svc in $build_services; do
  docker --context=production compose build "$svc" &
  pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do
  wait "$pid" || status=1
done
if [ "$status" -ne 0 ]; then
  echo "Image build failed"
  exit 1
fi

echo "Deploying..."
# up -d recreates only containers whose image or config changed and starts any
# that are stopped, so unchanged services are not restarted.
docker --context=production compose up -d

echo "Migrating database..."
docker --context=production compose run --rm saboga-manage python manage.py migrate
