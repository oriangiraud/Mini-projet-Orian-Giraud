#!/bin/bash

MAX_RETRIES=30
COUNTER=0

echo "⏳ Attente de la base de données..."

while ! mysqladmin ping -h"$MYSQL_HOST" --silent; do
    COUNTER=$((COUNTER+1))
    if [ $COUNTER -gt $MAX_RETRIES ]; then
        echo "❌ La base de données n'a pas répondu après $MAX_RETRIES tentatives."
        exit 1
    fi
    echo "Tentative $COUNTER / $MAX_RETRIES..."
    sleep 2
done

echo "✅ Base de données disponible !"