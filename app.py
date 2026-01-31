from auth import login
from user_service import register_user, validate_password, validate_username

def get_user_action():
    import sys
    while True:
        action = input("login/register: ")
        if action in ('login', 'register', 'quit'):
            return action
        print('unknown action')

def main():
    print("Welcome to User System")

    action = get_user_action()

    if action == "login":
        u = input("username: ")
        p = input("password: ")
        print(login(u, p))
    #Validasi dan Registrasi User Baru Bila Memenuhi Syarat
    if action == "register":
        u = input("username: ")
        if not validate_username(u) :
            print("registration failed")
            return
        p = input("password: ")
        if not validate_password(p) :
            print("registration failed")
            return
        register_user(u, p)
        print("user created")
    if action == 'quit':
        print('exit system')
        

if __name__ == "__main__":
    main()
