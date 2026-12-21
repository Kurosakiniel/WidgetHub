import sqlite3
import sys
from pathlib import Path


if getattr(sys, "frozen", False):
    # Aplicativo empacotado
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    # Aplicativo em desenvolvimento
    BASE_DIR = Path(__file__).resolve().parents[2]


DATABASE_PATH = BASE_DIR / "data" / "widgets.db"


def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS widgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                url TEXT NOT NULL,
                platform TEXT DEFAULT 'Outro',
                active INTEGER DEFAULT 1,
                position_x INTEGER DEFAULT 0,
                position_y INTEGER DEFAULT 0,
                width INTEGER DEFAULT 400,
                height INTEGER DEFAULT 300,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()