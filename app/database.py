import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DB_PATH = DATA_DIR / "process_intelligence.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def add_process(
    process_id,
    process_name,
    business_function,
    description
):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO processes (
            process_id,
            process_name,
            business_function,
            description
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            process_id,
            process_name,
            business_function,
            description,
        ),
    )

    connection.commit()
    connection.close()


def initialize_database():
    DATA_DIR.mkdir(exist_ok=True)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS processes (
            process_id INTEGER PRIMARY KEY,
            process_name TEXT NOT NULL,
            business_function TEXT,
            description TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS process_intelligence (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_id INTEGER NOT NULL,
            business_purpose TEXT,
            key_activities TEXT,
            current_challenges TEXT,
            ai_opportunity TEXT,
            automation_potential TEXT,
            human_involvement TEXT,
            technologies TEXT,
            business_benefit TEXT,
            risks TEXT,
            evidence TEXT,
            FOREIGN KEY (process_id)
                REFERENCES processes(process_id)
        )
        """
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
    print(f"Database initialized at: {DB_PATH}")