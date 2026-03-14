from database import get_connection

def create_user(name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
    "INSERT INTO users (name) VALUES (?)",
        (name,)
    )

    conn.commit()
    user_id = cursor.lastrowid

    conn.close()

    return {"id": user_id, "name":name}

def get_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]