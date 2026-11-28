# Login and Registration System

usernames = []
emails = []
passwords = []

while True:

    print("\n===== Welcome to Login System =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    # Registration
    if choice == "1":

        print("\n--- Registration ---")

        username = input("Enter username: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        usernames.append(username)
        emails.append(email)
        passwords.append(password)

        print("Registration Successful!")

    # Login
    elif choice == "2":

        print("\n--- Login ---")

        username = input("Enter username: ")
        password = input("Enter password: ")

        if username in usernames:

            index = usernames.index(username)

            if passwords[index] == password:
                print("Login Successful!")
            else:
                print("Incorrect Password!")

        else:
            print("Username Not Found!")

    # Exit
    elif choice == "3":

        print("Thank you for using our system!")
        break

    else:
        print("Invalid Choice! Please try again.")











