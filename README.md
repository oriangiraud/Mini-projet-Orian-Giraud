"""
PROJET : GameTracker - Pipeline ETL de scores de jeux vidéo
CADRE  : BUT Science des Données 2025-2026 - Automatisation et tests en python - Mini-Projet Individuel
DURÉE  : 6 heures (TD)

OBJECTIFS DU PROJET :
    Développer un pipeline de données complet incluant la conteneurisation,
    l'automatisation Bash, le traitement Python/Pandas et la gestion MySQL.
"""

# ==============================================================================
# 1. ARCHITECTURE ET DÉPLOIEMENT
# ==============================================================================
# - Structure modulaire : data/raw, scripts, src, et output.
# - Dockerisation : Utilisation d'un Dockerfile (python:3.11-slim) et 
#   d'un docker-compose.yml orchestrant MySQL 8.0 et l'application.
# - Volume : Montage des dossiers pour assurer la persistance des données
#   et la récupération du rapport final.

# ==============================================================================
# 2. INITIALISATION ET SÉCURITÉ
# ==============================================================================
# - Schéma SQL : Création automatisée des tables avec clés primaires et 
#   contraintes de clés étrangères (FK) pour assurer l'intégrité.
# - Résilience : Script wait-for-db.sh pour garantir que la base est prête
#   avant le lancement du traitement Python.
# - Connexion : Gestion via Context Manager pour assurer le commit et la 
#   fermeture propre des sessions.

# ==============================================================================
# 3. PIPELINE ETL (EXTRACT, TRANSFORM, LOAD)
# ==============================================================================
# - Extraction : Lecture des fichiers Players.csv et Scores.csv via Pandas.
# - Transformation : Traitement des 7 problèmes de qualité des données :
#     1. Suppression des doublons (player_id / score_id).
#     2. Filtrage des emails invalides (absence de @).
#     3. Normalisation des formats de dates hétérogènes.
#     4. Nettoyage des espaces blancs dans les pseudonymes.
#     5. Élimination des scores négatifs ou nuls.
#     6. Gestion des valeurs manquantes.
#     7. Suppression des références orphelines (intégrité référentielle).
# - Chargement : Insertion SQL avec clause 'ON DUPLICATE KEY UPDATE'.

# ==============================================================================
# 4. ANALYSE ET AUTOMATISATION
# ==============================================================================
# - Rapport : 
#     - Statistiques globales (joueurs, scores, jeux).
#     - Top 5 des meilleurs scores (Leaderboard).
#     - Moyennes de scores par titre.
#     - Répartition démographique et par plateforme.
# - Master Script : run_pipeline.sh centralisant l'exécution complète.

# ==============================================================================
# CONSIGNES (PROCEDURES)
# ==============================================================================
# Le projet est conçu pour être évalué via les deux commandes suivantes :
#
# 1. Construction et démarrage :
#    $ docker compose up -d --build
#
# 2. Exécution du pipeline automatisé :
#    $ docker compose exec app ./scripts/run_pipeline.sh
# ==============================================================================