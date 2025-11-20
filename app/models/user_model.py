# Assuming app.db.connection is the correct path for the connection function
from app.db.connection import get_connection

def find_user_by_email(email: str):
    """Retrieves user data by email."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, email, password, role FROM users WHERE email=%s", (email,)
        )
        user = cursor.fetchone()
        return user
    finally:
        if conn:
            conn.close()

def create_user(name: str, email: str, password: str, role: str = 'user'):
    """Inserts a new user into the database."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
            (name, email, password, role)
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Error creating user: {e}")
        if conn:
            conn.rollback()
        return False
    finally:
        if conn:
            conn.close()


def get_user_by_id(user_id: int):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, name, email, phone, bio, role FROM users WHERE id=%s",
            (user_id,)
        )
        return cursor.fetchone()


def update_user_profile(user_id: int, data: dict):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            UPDATE users 
            SET name=%s, phone=%s, bio=%s
            WHERE id=%s
        """, (
            data.get('name'),
            data.get('phone'),
            data.get('bio'),
            user_id
        ))
        conn.commit()
        return get_user_by_id(user_id)




# from app.db.database import get_connection
# from app.db.connection import get_connection

# def find_user_by_email(email: str):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT id, name, email, password, role FROM users WHERE email=%s", (email,))
#     user = cursor.fetchone()
#     conn.close()
#     return user

# def create_user(name: str, email: str, password: str, role: str = 'user'):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute(
#         "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
#         (name, email, password, role)
#     )
#     conn.commit()
#     conn.close()
#     return True

# def get_user_by_id(user_id: int):
#     conn = get_connection()
#     with conn.cursor() as cursor:
#         cursor.execute("SELECT id, name, email, phone, bio, role FROM users WHERE id=%s", (user_id,))
#         return cursor.fetchone()
    
# def update_user_profile(user_id: int, data: dict):
#     conn= get_connection()
#     with conn.cursor() as cursor:
#         cursor.execute("""
#             UPDATE users SET name=%s, phone=%s, bio=%s
#              WHERE id=%s
#             """, (data.get('name'), data.get('phone'), data.get('bio'), user_id))
#         conn.commit()
#         return get_user_by_id(user_id)