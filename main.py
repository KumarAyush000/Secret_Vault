import pickle
from user import User

# Configuration
DATA_FILE = 'users.pck'

def main():
    # 1. Load existing users or initialize empty list
    try:
        with open(DATA_FILE, 'rb') as file:
            users = pickle.load(file)
    except (FileNotFoundError, EOFError):
        users = []

    # Create a lookup list for existing usernames
    usernames = [user.username for user in users]

    # 2. Display menu
    print('\n--- Account System ---')
    print('1. Sign up')
    print('2. Log in')
    print('3. Forgot password')
    print('4. Exit')

    try:
        choice = int(input('Enter your choice (1-4): '))
        
        if choice == 1:
            # --- Sign Up Logic ---
            name = input('Enter a username for your account: ')
            while name in usernames:
                name = input('Username already exists. Enter another: ')
            taken_vaults = [u.vault_no for u in users]
            
            new_user = User(name)
            new_user.sign_up(taken_vaults)
            users.append(new_user)
            print(f"Account for {name} created successfully!")
            
        elif choice in [2, 3]:
            # --- Login / Forgot Password Logic ---
            name = input('Enter your username: ')
            while name not in usernames:
                print('Invalid Username.')
                name = input('Enter a valid username (or type "exit"): ')
                if name.lower() == 'exit': return

            # Find the specific user object
            for user in users:
                if user.username == name:
                    success = False
                    if choice == 2:
                        success = user.log_in()

                    else:
                        success = user.forgot_password()
                    
                    if success:
                        user.open_vault()
                    break
                    
        elif choice == 4:
            print("Goodbye!")
            return
        else:
            print("Invalid choice selected.")

        # 3. Save updated user list (only if changes were made)
        with open(DATA_FILE, 'wb') as file:
            pickle.dump(users, file)
            
    except ValueError:
        print("Error: Please enter a valid number.")

if __name__ == "__main__":
    main()
