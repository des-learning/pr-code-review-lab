import getpass
import sys
from auth import login
from user_service import register_user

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

    username = input("Username: ")
    password = getpass.getpass("Password: ") # Password jadi hidden

    if action == "login":
        # Perbaikan variabel u/p menjadi username/password
        result = login(username, password)
        print(f"Login Status: {result}")
    elif action == "register":
        # Pastikan register_user me-return True/False atau pesan
        success = register_user(username, password)
        print('akun telah berhasil dibuat')
        
    if action == 'quit':
        print('exit system')
        sys.exit(0)

if __name__ == "__main__":
    main()
