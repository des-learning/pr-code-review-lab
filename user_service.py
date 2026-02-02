import json
import bcrypt

def register_user(username, password):
    try:
        with open("data/users.json", "r") as f:
            users = json.load(f)
            if not isinstance(users, list):
                users = []
    except (FileNotFoundError, json.JSONDecodeError):
        users = []

    if any(u['username'] == username for u in users):
        print("Username sudah ada!")
        return

    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    users.append({
        "username": username,
        "password": hashed.decode('utf-8')
    })

    with open("data/users.json", "w") as f:
        json.dump(users, f, indent=4)
    print(f"User {username} berhasil didaftarkan!")

