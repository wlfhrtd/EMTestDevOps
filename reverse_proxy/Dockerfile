FROM nginxinc/nginx-unprivileged:1.29.8-alpine-perl

# Install envsubst (part of gettext) and curl for healthcheck (in docker-compose)
USER root

RUN apk add --no-cache \
            gettext \
            curl

WORKDIR /config

COPY nginx.conf.template /config/nginx.conf.template

RUN chown -R nginx:nginx /config

USER nginx

# Use entrypoint to substitute env variables and start nginx
CMD ["/bin/sh", "-c", "envsubst '$$APP_PORT' < /config/nginx.conf.template > /config/nginx.conf && exec nginx -g 'daemon off;' -c /config/nginx.conf"]
