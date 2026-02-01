import sqlite3
import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def is_valid_email(email: str) -> bool:
    return isinstance(email, str) and "@" in email and "." in email


def process_user_data(user_data: dict) -> bool:
    if not isinstance(user_data, dict):
        return False

    email = user_data.get("email")
    password = user_data.get("password")

    if not email or not password:
        return False

    if not is_valid_email(email):
        return False

    if len(password) < 8:
        return False

    hashed_password = hash_password(password)

    try:
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, hashed_password)
        )

        conn.commit()
        return True

    except sqlite3.Error:
        return False

    finally:
        conn.close()


def get_user_orders(user_id: int):
    if not isinstance(user_id, int):
        return []

    try:
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM orders WHERE user_id = ?",
            (user_id,)
        )

        return cursor.fetchall()

    except sqlite3.Error:
        return []

    finally:
        conn.close()
