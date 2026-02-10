import os
from datetime import datetime
from src.database import database_connection

OUTPUT_PATH = "output/rapport.txt"

def generate_report():
    with database_connection() as conn:
        cursor = conn.cursor(dictionary=True)

        # 1) Statistiques générales
        cursor.execute("SELECT COUNT(*) AS nb FROM players")
        nb_players = cursor.fetchone()["nb"]

        cursor.execute("SELECT COUNT(*) AS nb FROM scores")
        nb_scores = cursor.fetchone()["nb"]

        cursor.execute("SELECT COUNT(DISTINCT game) AS nb FROM scores")
        nb_games = cursor.fetchone()["nb"]

        # 2) Top 5 des meilleurs scores
        cursor.execute("""
            SELECT s.score, p.username, s.game
            FROM scores s
            JOIN players p ON s.player_id = p.player_id
            ORDER BY s.score DESC
            LIMIT 5
        """)
        top_scores = cursor.fetchall()

        # 3) Score moyen par jeu
        cursor.execute("""
            SELECT game, AVG(score) AS avg_score
            FROM scores
            GROUP BY game
            ORDER BY game ASC
        """)
        avg_scores = cursor.fetchall()

        # 4) Répartition des joueurs par pays
        cursor.execute("""
            SELECT country, COUNT(*) AS nb
            FROM players
            GROUP BY country
            ORDER BY nb DESC
        """)
        players_by_country = cursor.fetchall()

        # 5) Répartition par plateforme
        cursor.execute("""
            SELECT platform, COUNT(*) AS nb
            FROM scores
            GROUP BY platform
            ORDER BY nb DESC
        """)
        sessions_by_platform = cursor.fetchall()

    # Génération du fichier texte
    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("====================================================\n")
        f.write("GAMETRACKER - Rapport de synthese\n")
        f.write(f"Genere le : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("====================================================\n\n")

        f.write("--- Statistiques generales ---\n")
        f.write(f"Nombre de joueurs : {nb_players}\n")
        f.write(f"Nombre de scores  : {nb_scores}\n")
        f.write(f"Nombre de jeux    : {nb_games}\n\n")

        f.write("--- Top 5 des meilleurs scores ---\n")
        for i, row in enumerate(top_scores, start=1):
            f.write(f"{i}. {row['username']}   {row['game']}   {row['score']}\n")
        f.write("\n")

        f.write("--- Score moyen par jeu ---\n")
        for row in avg_scores:
            f.write(f"{row['game']} : {row['avg_score']:.2f}\n")
        f.write("\n")

        f.write("--- Joueurs par pays ---\n")
        for row in players_by_country:
            f.write(f"{row['country']} : {row['nb']}\n")
        f.write("\n")

        f.write("--- Sessions par plateforme ---\n")
        for row in sessions_by_platform:
            f.write(f"{row['platform']} : {row['nb']}\n")

    print(f"📄 Rapport généré : {OUTPUT_PATH}")
