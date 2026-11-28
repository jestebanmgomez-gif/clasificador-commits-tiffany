#!/bin/sh
set -eu

: "${DB_PASSWORD:?Debes definir DB_PASSWORD en .env}"

psql \
  --set=ON_ERROR_STOP=1 \
  --username "$POSTGRES_USER" \
  --dbname "$POSTGRES_DB" \
  --set=app_password="$DB_PASSWORD" \
  --file=/db/init.sql
