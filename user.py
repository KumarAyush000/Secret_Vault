import random

class User:
    def __init__(self, username):
        self.username  =username
        self.password = ''
        self.phone = ''
        self.security_questions = {}
        self.blocked = False
        self.vault_no = random.randint(10000000, 99999999)
        self.vault = {}

    def sign_up(self, existing_vaults):
        """Initial account setup including password, phone, and security questions."""
        self.password = self._enter_password()
        self.phone = input("Enter your phone number: ")

        print('\nAnswer these two security questions.')
        print('These will help you log in if you forget your password.')

        try:
            with open('questions.txt', 'r') as file:
                questions = [line.strip() for line in file.readlines() if line.strip()]
            
            if len(questions) < 2:
                raise ValueError("questions.txt must contain at least 2 questions.")
                
            random.shuffle(questions)
            
            # Select and store two random questions
            for i in range(2):
                q = questions[i]
                answer = input(f"{q}: ")
                self.security_questions[q] = answer
                
        except FileNotFoundError:
            print("Error: questions.txt not found. Security questions skipped.")
        
        while True:
            new_vault = random.randint(10000000, 99999999)
            if new_vault not in existing_vaults:
             self.vault_no = new_vault
             break
            
        print(f"Your unique Vault ID is: {self.vault_no}")
        

    def _enter_password(self):
        """Handles password validation logic."""
        while True:
            password = input('Enter password: ')
            
            # Validation checks
            if len(password) < 7:
                print('Password should have at least 7 characters.')
                continue
            
            alpha_count = sum(1 for ch in password if ch.isalpha())
            digit_count = sum(1 for ch in password if ch.isdigit())
            has_space = any(ch.isspace() for ch in password)

            if alpha_count < 2:
                print("Password should have at least 2 letters.")
                continue
            if digit_count == 0:
                print('Password should have at least 1 digit.')
                continue
            if has_space:
                print("White space is not allowed.")
                continue

            # Strength check
            if len(password) < 12:
                print('Weak password.')
                choice = input('Do you want to try a stronger one? (yes/no): ').lower()
                if choice == 'yes':
                    continue
            else:
                print('Strong password!')
            
            return password
    def log_in(self):
        """Handles the login attempt and account locking."""
        if self.blocked:
            print('This account is blocked.')
            return

        attempts = 1
        max_attempts = 3

        while attempts <= max_attempts:
            entered_pw = input(f'Enter password (Attempt {attempts}/{max_attempts}): ')
            if entered_pw == self.password:
                print(f'Welcome, {self.username}!')
                return True
            
            print('Wrong password.')
            attempts += 1

        self.blocked = True
        print('Account blocked due to too many failed attempts.\n')

    def forgot_password(self):
        """Verification via security questions or OTP."""
        if self.blocked:
            print('This account is blocked.')
            return 

        for question, answer in self.security_questions.items():
            response = input(f"{question}: ")
            if response != answer:
                print('Incorrect answer.')
                print(f'Sending OTP to phone ending in ...{self.phone[-4:]}')
                self._send_and_check_otp()
                return # Exit after OTP check
        
        # If all questions were answered correctly
        print(f'Verification successful! Your password is: {self.password}')
        self.log_in()

    def _send_and_check_otp(self):
        """Generates and verifies a 6-digit OTP."""
        generated_otp = random.randint(100000, 999999)
        print(f"[SIMULATED SMS]: Your OTP is {generated_otp}")
        
        try:
            user_input = int(input('Enter the 6-digit OTP: '))
            if user_input == generated_otp:
                print(f'OTP Verified! Your password is: {self.password}')
                self.log_in()
            else:
                print('Wrong OTP. Access denied.')
        except ValueError:
            print('Invalid input. OTP must be numbers.')

    def open_vault(self):
        """The menu the user sees AFTER they log in."""
        while True:
            print(f"\n--- {self.username}'s Secure Vault (ID: {self.vault_no}) ---")
            print("1. View Secrets")
            print("2. Add New Secret")
            print("3. Delete Secret")
            print("4. Logout")
        
            choice = input("Select an option: ")
        
            if choice == '1':
                if not self.vault:
                    print("Vault is empty.")
                for title, secret in self.vault.items():
                    print(f"[{title}]: {secret}")
                
            elif choice == '2':
                title = input("Enter a title (e.g., Gmail): ")
                content = input("Enter the secret: ")
                self.vault[title] = content
                print("Secret saved!")
            
            elif choice == '3':
                title = input("Enter the title to delete: ")
                if title in self.vault:
                    del self.vault[title]
                    print("Deleted.")
                else:
                    print("Not found.")
                
            elif choice == '4':
                print("Closing vault...")
                break
