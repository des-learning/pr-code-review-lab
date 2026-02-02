import json

SECRET_KEY = "123456"  # hardcoded secret 😬

def login(username, password):
    with open("data/users.json") as f:
        users = json.load(f)

    for username in users:
        if username ["username"] == username and username ["password"] == password:
            return "LOGIN SUCCESS"

    return "LOGIN FAILED"

