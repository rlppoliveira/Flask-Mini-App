from database import get_connection
from datetime import datetime

def create_task(data):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (title, description, completed, created_at, user_id)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["title"],
        data.get("description", ""),
        0,
        datetime.now().isoformat(),
        data["user_id"]
    ))

    conn.commit()

    task_id = cursor.lastrowid

    conn.close()

    return {"id": task_id}