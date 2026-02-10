import pandas as pd
from typing import Iterable, Tuple

def _nan_to_none(value):
    """Convertit NaN/NaT (pandas) en None (compatible MySQL)."""
    return None if pd.isna(value) else value


def _rows_as_tuples(df: pd.DataFrame, columns: Iterable[str]) -> Iterable[Tuple]:
    """
    Rend chaque ligne du DataFrame comme un tuple ordonné selon `columns`,
    en convertissant NaN/NaT -> None pour MySQL.
    """
    for _, row in df[columns].iterrows():
        yield tuple(_nan_to_none(row[col]) for col in columns)


def load_players(df: pd.DataFrame, conn) -> int:
    """
    Charge les joueurs dans la table `players`.
    Utilise ON DUPLICATE KEY UPDATE pour éviter les doublons.
    
    Colonnes attendues dans df :
      - player_id, username, email, registration_date, country, level

    Retourne le nombre de lignes traitées (insérées ou mises à jour).
    """
    cursor = conn.cursor()

    query = """
        INSERT INTO players
            (player_id, username, email, registration_date, country, level)
        VALUES
            (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            username = VALUES(username),
            email = VALUES(email),
            registration_date = VALUES(registration_date),
            country = VALUES(country),
            level = VALUES(level)
    """

    cols = ["player_id", "username", "email", "registration_date", "country", "level"]
    data_iter = list(_rows_as_tuples(df, cols))

    count = 0
    try:
        # executemany est plus rapide, mais on garde un fallback clair
        cursor.executemany(query, data_iter)
        count = len(data_iter)
    finally:
        cursor.close()

    print(f"✅ {count} joueurs chargés (insert/update).")
    return count


def load_scores(df: pd.DataFrame, conn) -> int:
    """
    Charge les scores dans la table `scores`.
    Utilise ON DUPLICATE KEY UPDATE pour éviter les doublons.
    
    Colonnes attendues dans df :
      - score_id, player_id, game, score, duration_minutes, played_at, platform

    Retourne le nombre de lignes traitées (insérées ou mises à jour).
    """
    cursor = conn.cursor()

    query = """
        INSERT INTO scores
            (score_id, player_id, game, score, duration_minutes, played_at, platform)
        VALUES
            (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            player_id = VALUES(player_id),
            game = VALUES(game),
            score = VALUES(score),
            duration_minutes = VALUES(duration_minutes),
            played_at = VALUES(played_at),
            platform = VALUES(platform)
    """

    cols = ["score_id", "player_id", "game", "score", "duration_minutes", "played_at", "platform"]
    data_iter = list(_rows_as_tuples(df, cols))

    count = 0
    try:
        cursor.executemany(query, data_iter)
        count = len(data_iter)
    finally:
        cursor.close()

    print(f"✅ {count} scores chargés (insert/update).")
    return count