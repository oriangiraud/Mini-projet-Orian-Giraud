"""Module de connexion à la base de données."""
import time
from contextlib import contextmanager
import mysql.connector
from src.config import Config


def get_connection():
    return mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB,
        port=Config.MYSQL_PORT,
    )


def get_connection_with_retry(max_attempts=10, delay=2):
    for attempt in range(max_attempts):
        try:
            return get_connection()
        except mysql.connector.Error as err:
            print(f"Connexion MySQL impossible, tentative {attempt+1}/{max_attempts}... ({err})")
            time.sleep(delay)
    raise RuntimeError("Impossible de se connecter à MySQL.")


@contextmanager
def database_connection():
    conn = get_connection_with_retry()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    try:
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            print(cursor.fetchone())
    except Exception as e:
        print("Erreur lors de la connexion ou de l'exécution :", e)