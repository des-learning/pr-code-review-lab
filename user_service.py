import json
import re
from utils import is_empty

#Validasi Kompleksitas Password
def validate_password(password):
    if (len(password) >= 8
        and re.search("[a-z]", password)
        and re.search("[A-Z]", password)
        and re.search("[0-9]", password)
        and re.search("[_@$]", password)
        and not re.search("\s", password)):
        return True
    else:
        print("Invalid Password")
        return False
#Validasi Username Kosong (Tidak Diisi)
def validate_username(username):
    if is_empty(username):
        print("no username entered")
        return False
    else :
	    return True

#Registrasi Username dan Password Bila Valid
def register_user(username, password):
 
    with open("data/users.json") as f:
        users = json.load(f)

    users.append({
        "username": username,
        "password": password
    })

    with open("data/users.json", "w") as f:
        json.dump(users, f)

    return True

