from auth import *

def menu():
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

def user_menu():
    print("\n1.change password")
    print("2. view active users")
    print("3. logout")


while True:
    menu()
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        password = input("Password: ")
        phone = input("phone_number: ")
        register_user(name, email, password,phone)
        
    elif choice == "2":
        email = input("Email: ")
        password = input("Password: ")
        user = login_user(email, password)


        if user:
            print(f"Welcome {user['name']}")

            while True:
                user_menu()
                action = input("choose: ")
                if action == "1":
                    old_pass = input("enter old password: ")
                    new_pass = input("enter new password: ")
                    if change_password(user, old_pass, new_pass):
                        print("password changed successfully")
                    else:
                        print("password change failed")
                elif action == "2":
                    if user["role"] == "admin":
                        active = get_active_users()
                        for u in active:
                            print(f"{u["name"]}-- {u[email]}")
                    else:
                        print("you need to be admin")
                elif action == "3":
                    print("logged out successfully")
                    break 
                else:
                    print("invalid option")


    elif choice == "3":
        print("Goodbye")
        break

    else:
        print("Invalid choice")
