#!/bin/bash

MAX_ATTEMPTS=30
ATTEMPT=1

echo "⏳ Attente de la base de données..."

until mysql -h "$MYSQL_HOST" -u "$MYSQL_USER" -p"$MYSQL_PASSWORD" -e "SELECT 1;" > /dev/null 2>&1; do
    if [ $ATTEMPT -ge $MAX_ATTEMPTS ]; then
        echo "❌ La base de données n'est pas accessible après $MAX_ATTEMPTS tentatives."
        exit 1
    fi

    echo "⏳ Tentative $ATTEMPT/$MAX_ATTEMPTS : base indisponible, nouvelle tentative dans 2s..."
    ATTEMPT=$((ATTEMPT+1))
    sleep 2
done

echo "✅ Base de données disponible !"