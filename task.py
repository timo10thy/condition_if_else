users_db = []
user_details = {
    "Alice": {"name": "Alice", "balance": 2000, "password": 1234, "is_verified": True},
    "Amos": {"name": "Amos", "balance": 4000, "password": 1111, "is_verified": True},
    "Aisha": {"name": "Aisha", "balance": 5000, "password": 2222, "is_verified": True},
    "Adams": {"name": "Adams", "balance": 3000, "password": 3333, "is_verified": True}
}
users_db.append(user_details)
print('''
        MAIN MENU:
        Welcome to VISUAL PERSONALITY.
        - For old and existing members type (1) to login
        - New members type (2) to register
        - Type 0 to exit the page
''')
user = int(input("Enter (1) for login, (2) for registration, and (0) for exit\n>> "))
if user == 0:
    print("Exiting the page...")
elif user == 1:
    print("Enter your login details")
    username = input("Enter username: ").strip().title()
    password = int(input("Enter password: "))
    user_data = users_db[0]
    if username in user_data and user_data[username]["password"] == password:
        print(f"Welcome, {username}")
    else:
        print("Invalid username or password.")
elif user == 2:
    new_user = input("Register name:\n>> ").strip().title()
    balance = float(input("Enter balance:\n>> "))
    password = int(input("Enter password:\n>> "))
    is_verified = False
    new_member = {
        "name": new_user,
        "balance": balance,
        "password": password,
        "is_verified": is_verified
    }
    user_details[new_user] = new_member
    verification_amount = 1500
    verification = input("Do you want to verify your account for ₦1500? (yes/no)\n>> ").lower()
    if verification == "yes":
        if balance >= verification_amount:
            user_details[new_user]["is_verified"] = True
            user_details[new_user]["balance"] -= verification_amount
            print(f"{new_user} is now verified. New balance: {user_details[new_user]['balance']}")
        else:
            print("Insufficient balance for verification.")
    elif verification == "no":
        print(f"{new_user} is not verified.")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
    login_now = input("Would you like to log in now? (yes/no)\n>> ").lower()
    if login_now == "yes":
        username = input("Enter username: ").strip().title()
        passwd = int(input("Enter password: "))
        if username in user_details and user_details[username]["password"] == passwd:
            print(f"Welcome, {username}")
        else:
            print("Invalid username or password.")
    elif login_now == "no":
        print("Thank you for registering.")
    else:
        print("Invalid input.")
else:
    print("Invalid option. Please type 1, 2, or 0.")


