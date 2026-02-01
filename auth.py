import json
import bcrypt

def login(username, password):
    try:
        with open("data/users.json", "r") as f:
            users = json.load(f) 
        
        for user_data in users:
            if user_data["username"] == username:
                stored_hash = user_data["password"].encode('utf-8')
                
        
                if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                    return "LOGIN SUCCESS"
        
        return "LOGIN FAILED"
    except FileNotFoundError:
        return "File database belum ada."
