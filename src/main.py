from src.extract import extract
from src.transform import transform_players, transform_scores
from src.load import load_players, load_scores
from src.report import generate_report

def run_pipeline():
    print("--- Démarrage du Pipeline ETL GameTracker ---")
    
    # 1. Extraction (Étape 3.1)
    # Lit les fichiers CSV bruts [cite: 108, 110]
    df_players_raw = extract("data/raw/Players.csv")
    df_scores_raw = extract("data/raw/Scores.csv")
    
    # 2. Transformation (Étape 3.2)
    # Nettoie les données selon les 7 problèmes identifiés [cite: 112, 113, 118]
    print("Nettoyage des données...")
    df_players_clean = transform_players(df_players_raw)
    
    # On récupère les IDs valides pour filtrer les références orphelines [cite: 122, 124]
    valid_ids = df_players_clean['player_id'].tolist()
    df_scores_clean = transform_scores(df_scores_raw, valid_ids)
    
    # 3. Chargement (Étape 3.3)
    # Insère les données nettoyées dans MySQL [cite: 126, 127]
    # IMPORTANT : Charger les joueurs AVANT les scores 
    print("Chargement en base de données...")
    load_players(df_players_clean)
    load_scores(df_scores_clean)
    
    # 4. Génération du rapport (Étape 4.1)
    # Analyse la BDD et crée le fichier output/rapport.txt [cite: 137, 139]
    generate_report()
    
    print("--- Pipeline terminé avec succès ! ---")

if __name__ == "__main__":
    run_pipeline()