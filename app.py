from auth import*
from auth_guard import require_login ,require_admin
current_user = None


def main_menu():
    print("\n ---main menu")
    print("1.register")
    print("2.login")
    print("3.exit")

def user_menu(user):
    print(f"\n--- welcome{user["name"]}---")
    print("1.change password")
    print("2. admins zone")
    print("3. logout")

def admins_menu():
    print("wellcome admin")
    print("1. view all users ")
    print("2. activate users ")
    print("3. deactivate users ")
    print("4. logout")
while True:
        main_menu()
        choice = input("choose: ")

        if choice == "1":
            name = input("name: ")
            email = input("email: ")
            password = input("password: ")
            phone= input("enter your phone number please")
            register_user(name,email,password,phone)
        elif choice == "2":
            email = input("email: ")
            password = input("password: ")
            user = login_user(email, password)
            
            if user:
                current_user = user
                while True:
        
                 user_menu(current_user)
                 action = input("choose: ")

                 if action == "1":
                   old = input("old password: ")
                   new = input("new password ")
                   if change_password(current_user,old,new):
                    print("password update successfully")
        
                 elif action =="2":
                     if require_admin(current_user):
                        while True:
                            admins_menu()
                            adm = input("enter your choice")
                            if adm == "1":
                              print(get_all_users(current_user))
                            elif adm == '2':
                             email =  input("enter email address of user which you want to activate")
                             activate_user(current_user,email)
                            elif adm == "3":
                             email = input("enter email address to deactivate")
                             deactivate_user(current_user,email)   
                            elif adm == "4":
                             print("leaving admin dashboard")
                             break
                            else:
                             print("invalid admin option")

                 elif action == "3":
                   print("logged out successfully")
                 current_user = None
                 break
        
                else:
                    print("invalid option ")
            else:
               print("wrong password or user name")
        elif choice == "3":
         print("goodbye")
        else:
           print("invalid option")
