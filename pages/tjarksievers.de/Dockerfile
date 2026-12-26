FROM node:current-bookworm AS hugo

RUN mkdir /src
WORKDIR /src

RUN apt-get -y update \
    && apt-get -y install curl ca-certificates \
    && curl -fsSL https://github.com/gohugoio/hugo/releases/download/v0.162.1/hugo_extended_0.162.1_linux-amd64.tar.gz -o /tmp/hugo.tar.gz \
    && tar -xzf /tmp/hugo.tar.gz -C /usr/local/bin hugo \
    && rm /tmp/hugo.tar.gz

# Install theme dependencies before copying site content so that content
# edits do not invalidate the npm install layer.
COPY themes/sunflower/package.json themes/sunflower/package-lock.json /src/themes/sunflower/

RUN npm install ./themes/sunflower

COPY assets /src/assets/
COPY content/ /src/content/
COPY data/ /src/data/
COPY layouts/ /src/layouts/
COPY static/ /src/static/
COPY themes/ /src/themes/
COPY config.toml /src/

RUN hugo -d /target

FROM nginx:latest

COPY nginx-config/default.conf /etc/nginx/conf.d/
COPY --from=hugo --chown=nginx /target /usr/share/nginx/html/
