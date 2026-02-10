import pandas as pd

def transform_players(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie et normalise le DataFrame players selon les règles du sujet :
      1) Supprimer les doublons sur player_id
      2) Trim des espaces pour username
      3) Convertir registration_date en datetime (valeurs invalides -> NaT)
      4) Invalider les emails sans '@' (-> NaN)
    """
    df = df.copy()

    # 1) Doublons
    df = df.drop_duplicates(subset=["player_id"])

    # 2) Espaces parasites sur username
    if "username" in df.columns:
        # astype(str) pour gérer NaN, puis strip
        df["username"] = df["username"].astype(str).str.strip()
        # si tu préfères remettre NaN quand c'était NaN : 
        # df.loc[df["username"].str.lower() == "nan", "username"] = pd.NA

    # 3) Dates d'inscription
    if "registration_date" in df.columns:
        df["registration_date"] = pd.to_datetime(
            df["registration_date"], errors="coerce", infer_datetime_format=True
        )

    # 4) Emails invalides (sans '@')
    if "email" in df.columns:
        mask_invalid = ~df["email"].astype(str).str.contains("@", na=False)
        df.loc[mask_invalid, "email"] = pd.NA

    return df

def transform_scores(df: pd.DataFrame, valid_player_ids: pd.Series | list) -> pd.DataFrame:
    """
    Nettoie et normalise le DataFrame scores selon les règles du sujet :
      1) Supprimer les doublons sur score_id
      2) Convertir score, duration_minutes (numérique) et played_at (datetime)
      3) Retirer les lignes où score <= 0 (scores négatifs ou nuls)
      4) Retirer les références orphelines (player_id non présent dans valid_player_ids)
    """
    df = df.copy()

    # 1) Doublons
    df = df.drop_duplicates(subset=["score_id"])

    # 2) Conversions typées
    if "score" in df.columns:
        df["score"] = pd.to_numeric(df["score"], errors="coerce")
    if "duration_minutes" in df.columns:
        df["duration_minutes"] = pd.to_numeric(df["duration_minutes"], errors="coerce")
    if "played_at" in df.columns:
        df["played_at"] = pd.to_datetime(df["played_at"], errors="coerce", infer_datetime_format=True)

    # 3) Filtrer scores négatifs ou nuls
    if "score" in df.columns:
        df = df[df["score"] > 0]

    # 4) Filtrer références orphelines
    if "player_id" in df.columns:
        valid_ids = pd.Series(valid_player_ids).dropna().unique()
        df = df[df["player_id"].isin(valid_ids)]

    return df

from src.extract import extract
from src.transform import transform_players, transform_scores

# 1) Extraction
players_raw = extract("data/raw/Players.csv")
scores_raw  = extract("data/raw/Scores.csv")

# 2) Transform
players_clean = transform_players(players_raw)
valid_ids = players_clean["player_id"].dropna().astype(int).unique()

scores_clean  = transform_scores(scores_raw, valid_ids)

print(players_clean.shape, scores_clean.shape)
