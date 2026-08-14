import pandas as pd

from database import get_connection


CSV_PATH = "data/processes.csv"


def load_processes():
    # Read the CSV file
    df = pd.read_csv(CSV_PATH)

    connection = get_connection()

    # Insert processes into the database
    for _, row in df.iterrows():
        connection.execute(
            """
            INSERT OR REPLACE INTO processes
            (process_id, process_name, business_function, description)
            VALUES (?, ?, ?, ?)
            """,
            (
                int(row["process_id"]),
                row["process_name"],
                row["business_function"],
                row["description"],
            ),
        )

    connection.commit()

    # Verify count
    cursor = connection.execute(
        "SELECT COUNT(*) FROM processes"
    )

    count = cursor.fetchone()[0]

    connection.close()

    print(f"Successfully loaded {count} processes into SQLite.")


if __name__ == "__main__":
    load_processes()