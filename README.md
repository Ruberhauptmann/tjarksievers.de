# Deployment for my webpages

This repository controls the deployment for all the websites I host.

![Workflow](https://github.com/Ruberhauptmann/tjarksievers.de/actions/workflows/deploy.yml/badge.svg)

## Overview

Deployment is done via GitHub Actions, using Docker containers to separate the different services running on the server.
All the pages can be found under `pages` in respective directories.
Each page has its own `docker-compose.yml` file; these are added to `deploy.sh`, which is run by the GitHub Actions workflow.
All pages get deployed on every commit to main.

Images for services with a `build:` section are built on the CI runner and pushed to the GitHub Container Registry (`ghcr.io/ruberhauptmann/<image>`); the server only pulls them and never builds anything itself.
Each image is tagged with the git tree hash of its build context, so a service whose files did not change keeps its tag and is not rebuilt, re-pushed, pulled, or recreated.
BuildKit's cache is stored in the registry as `<image>:buildcache`, so unchanged layers are neither rebuilt nor re-uploaded.
`deploy.sh` therefore expects to run where it can build (CI, or locally after `docker login ghcr.io` with a token that has `packages:write`) and uses the `production` docker context only to pull and `compose up` on the server.

Current pages under the domain:
- Landing page with my CV and project showcases at [tjarksievers.de](https://tjarksievers.de)
- Backend for saboga at [saboga.tjarksievers.de/api](https://saboga.tjarksievers.de/api)
- Frontend for saboga at [saboga.tjarksievers.de](https://saboga.tjarksievers.de)
- Example site for the sunflower theme at [sunflower.tjarksievers.de](https://sunflower.tjarksievers.de)

## Setup server for deployment

* Add 2 users: `tjark`, `deploy`
* Add public key from this repo (`deploy_key.pub`) as authorised key for the `deploy` user
* Get host key from the server and save it in this repo as `host_key.txt`
* Disable root ssh login (and lock down further as much as wanted)

## How to add new subpages

Create a new directory under `pages`, named like the subdomain it should run under.

All that is needed is a `docker-compose.yml` file, for example for the main page:
```yaml
services:
  tjarksievers-de:
    build: pages/tjarksievers.de
    image: ghcr.io/ruberhauptmann/tjarksievers-de:${TJARKSIEVERS_DE_TAG:-latest}
    container_name: tjarksievers-de
    labels:
      - "traefik.http.routers.tjarksievers-de.rule=Host(`tjarksievers.de`)"
      - "traefik.http.routers.tjarksievers-de.tls=true"
      - "traefik.http.routers.tjarksievers-de.tls.certresolver=certresolver"
    restart: always
    networks:
      - reverse-proxy
    depends_on:
      - reverse-proxy
```
The labels determine the domain under which the container is hosted, the network ensures that the reverse-proxy container can see and serve the container.
The `image:` field is the registry name CI pushes the built image to. Its tag is interpolated from an environment variable named after the service — uppercased, `-` replaced by `_`, plus `_TAG` (here `TJARKSIEVERS_DE_TAG`) — which `deploy.sh` sets to the git tree hash of the build context.
`deploy.sh` automatically builds and pushes every service that has a `build:` section, so no extra wiring is needed beyond the compose file.
For deployment, add the path to the `docker-compose.yml` file under files in the `deploy.sh` file.

## Database for saboga

Authentication is enabled via the docker-compose environment file

This user can authenticate to mongo:
```shell
docker exec -it saboga-database mongosh --authenticationDatabase admin -u "siteUserAdmin" -p
```
Then add the user ``api-user``, give role ``readWrite`` on database ``boardgames``

Add user ``backup``, give role ``backup``on database ``admin``

## Curated public notes

The main Hugo site publishes a small, explicitly selected library at `/notes/`. The private lecture-notes submodule is excluded from both Hugo builds via `ignoreFiles` in `pages/tjarksievers.de/config.toml` and from the Docker build context via `pages/tjarksievers.de/.dockerignore`, so unselected notes are not included in public pages, taxonomies, feeds, or the sitemap. The `/categories/lecture-notes/` category remains available and contains only explicitly allowlisted public copies. The old password-protected `/lecture-notes/` area is no longer deployed.

Edit `pages/tjarksievers.de/notes-curation.toml` and add the exact source folder names to the `notes` array. For example:

```toml
notes = [
  "PHY-E4 - Festkörperphysik",
]
```

Run the shared publisher locally with Python 3.11 or newer:

```shell
python3 pages/tjarksievers.de/scripts/publish_notes.py
```

Lecture notes are selected by the `notes` array. Obsidian notes are selected by the wiki-links in `obsidian_toc`; `obsidian_vault` points to the local vault. Selection is transitive: every note linked from a selected note is pulled in as well (recursively), so internal links resolve on the site. A note's category comes from its own folder under the TOC's directory (the TOC headings provide the display names, e.g. `Software and Programming` is shown as `Software and Tooling`), not from the note that links to it. Atomic reference notes (the `reference_folder`, default `Paper`) are pulled in like any other linked note, but all share the single `reference_category` (default `References`) and are published with `build.list = "never"`, so they stay out of the `/notes/` overview, the homepage, and taxonomy counts while their pages still render and internal links to them resolve; their arXiv/DOI link is kept as the page's `link` parameter. Both sources generate the same `content/notes/` tree and use Sunflower's notes templates, including the recent-notes homepage section. The Obsidian importer converts wiki-links and embeds and copies only referenced attachments and PDFs. Note links use the target note's title. Every Obsidian output receives `date` and `lastmod` fields: an explicit `date`, `date_finished`, `published`, `created`, `lastmod`, or `modified` field takes precedence, otherwise the source file's modification date in UTC is used. The matching `lastmod` value lets the theme metadata partial display the selected date. You can later set an explicit date in Obsidian and rerun the publisher to override it.

The selected public outputs live in `content/notes/` and should be committed so CI can build them without access to iCloud. After editing the manifest or Obsidian TOC, rerun the publisher and commit the resulting changes. Unselected notes, LaTeX sources, chapter files, and vault content are not copied. The Docker build only runs Hugo.

Run the publisher tests with:

```shell
python3 -m unittest discover -s pages/tjarksievers.de/scripts -p 'test_*.py'
```
