import json
import hashlib
from pathlib import Path

DATA_FILE = Path("data/users.json")


def register_user(username: str, password: str) -> bool:
    """
    Register a new user by saving data into users.json.
    Returns True if registration successful, otherwise False.
    """

    # Input validation
    if not username or not password:
        return False

    if len(password) < 6:
        return False

    # Ensure data file exists
    if not DATA_FILE.exists():
        users = []
    else:
        with open(DATA_FILE, "r") as f:
            users = json.load(f)

    # Check duplicate username
    for user in users:
        if user["username"] == username:
            return False

    # Hash password before storing
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    users.append({
        "username": username,
        "password": hashed_password
    })

    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

    return True
