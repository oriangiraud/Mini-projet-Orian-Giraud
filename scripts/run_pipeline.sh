#!/bin/bash
set -euo pipefail

echo "==============================================="
echo "   🎮 GameTracker - Exécution du pipeline ETL"
echo "==============================================="

# ------------------------------------------------------
# 1) Attendre que la base MySQL soit prête
# ------------------------------------------------------
echo "[1/4] ⏳ Attente de la base de données..."
sh scripts/wait-for-db.sh


# ------------------------------------------------------
# 2) Initialisation du schéma SQL
# ------------------------------------------------------
echo "[2/4] 🗄️ Initialisation du schéma..."

mysql --ssl-mode=DISABLED \
  -h "$MYSQL_HOST" \
  -P "$MYSQL_PORT" \
  -u "$MYSQL_USER" \
  -p"$MYSQL_PASSWORD" \
  "$MYSQL_DB" < scripts/init-db.sql

echo "   ✔ Tables créées (players + scores)"


# ------------------------------------------------------
# 3) Exécution du pipeline ETL (Python)
# ------------------------------------------------------
echo "[3/4] 🔄 Exécution du pipeline ETL Python..."
python3 -m src.main
echo "   ✔ ETL terminé"


# ------------------------------------------------------
# 4) Génération du rapport
# ------------------------------------------------------
echo "[4/4] 📊 Génération du rapport..."
python3 -c "from src.report import generate_report; generate_report()"
echo "   ✔ Rapport généré dans output/rapport.txt"


echo "==============================================="
echo "   🎉 Pipeline GameTracker terminé avec succès !"
echo "==============================================="
