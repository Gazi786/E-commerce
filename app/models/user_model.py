from app.db.database import get_connection

def find_user_by_email(email: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, password, role FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(name: str, email: str, password: str, role: str = 'user'):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
        (name, email, password, role)
    )
    conn.commit()
    conn.close()
    return True
