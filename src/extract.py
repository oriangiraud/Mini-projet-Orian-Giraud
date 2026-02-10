import pandas as pd
from pathlib import Path

def extract(filepath: str) -> pd.DataFrame:
    """
    Extrait les données d’un fichier CSV.

    Args:
        filepath (str): Chemin vers le fichier CSV.

    Returns:
        pd.DataFrame: DataFrame contenant les données extraites.

    Raises:
        FileNotFoundError: Si le fichier n'existe pas.
    """
    path = Path(filepath)

    if not path.exists():
        raise FileNotFoundError(f"❌ Fichier non trouvé : {filepath}")
    
    df = pd.read_csv(path)
    print(f"📄 Extrait {len(df)} lignes depuis {path.name}")

    return df
