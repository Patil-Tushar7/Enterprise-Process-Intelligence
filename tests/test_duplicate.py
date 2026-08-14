from app.database import get_connection


connection = get_connection()

connection.execute(
    """
    DELETE FROM process_intelligence
    WHERE process_id = ?
    """,
    (1,)
)

connection.commit()

connection.close()

print("Old analyses for Process 1 deleted.")