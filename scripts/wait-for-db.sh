#!/bin/bash
set -euo pipefail

HOST=${MYSQL_HOST:-"db"}
PORT=${MYSQL_PORT:-"3306"}
USER=${MYSQL_USER:-"root"}
PASSWORD=${MYSQL_PASSWORD:-"root"}

MAX_TRIES=30
WAIT_SECONDS=2

echo "Attente de la base de données sur $HOST:$PORT..."

counter=1
while [ $counter -le $MAX_TRIES ]; do
    if mysql --ssl-mode=DISABLED \
        -h "$HOST" -P "$PORT" \
        -u "$USER" -p"$PASSWORD" \
        -e "SELECT 1;" >/dev/null 2>&1; then
        echo "Base de données prête !"
        exit 0
    fi

    echo "Tentative $counter/$MAX_TRIES - Attente..."
    sleep "$WAIT_SECONDS"
    counter=$((counter+1))
done

echo "Erreur: La base de données n'est pas disponible"
exit 1