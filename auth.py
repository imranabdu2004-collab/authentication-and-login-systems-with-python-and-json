from cmath import log
import hashlib
from database import read_users, write_users
from logger import log_action
from validation import validate_email,validate_password,sanitize_text, validate_phone, validate_username
from datetime import datetime,timedelta
import random
import urllib.parse
import urllib.request



def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(name,email,password,phone,role = "user"):
    users = read_users()
    name= sanitize_text(name)
    email = sanitize_text(email)
    if not validate_email(email):
         print("invalid email format")
         return False
    if not validate_password(password):
         print("weak password: minimum 8 chars with letters and numbers")
         return False
    if not validate_phone(phone):
         print("phone number isnt correct format")
         return False
    if not validate_username(name):
         return False

    for user in users:
        if user["email"] == email:
            print("user already exist")
            return False
        
    users.append({
        "name":name.strip(),
        "email":email.strip(),
        "password":hash_password(password),
        "phone number":phone,
        "active":True,
        "role":role,
        "login_attempts":0,
        "locked_until":None,
        "RESET_CODE" : None
         })
    write_users(users)
    print("user registered successfully")
    return True

MAX_ATTEMPTS = 3
LOCK_TIME = 60


def login_user(email,password):
    users = read_users()
    hashed = hash_password(password)
    now = datetime.now()

    for user in users:
        if user["email"] == email:
                if user["locked_until"]:
                     lock_time = datetime.strptime(user["locked_until"], "%Y-%m-%d %H:%M:%S")
                     if now < lock_time:
                       remaining = (lock_time - now).seconds
                       print(f"Account locked. Try again in {remaining} seconds")
                       return None
                     else:
                      user["locked_until"] = None
                      user["login_attempts"] = 0
                if user["password"] == hashed:
                    if not user["active"]:
                        print("account deactivated")
                        return None
                    user["login_attempts"] = 0
                    write_users(users)
                    log_action(email,"login success")
                    print("login successful")
                    log_action(email, "successful login after security check")
                    return user
                else:
                    user["login_attempts"] += 1
                    log_action(email, "failed login")

                    if user["login_attempts"] >= MAX_ATTEMPTS:
                        user["locked_until"] = (now + timedelta(seconds=LOCK_TIME)).strftime("%Y-%m-%d %H:%M:%S")
                        print("too many attempts. account locked temporarily")
                    write_users(users)
                    return None
    print("invalid email or password")
    
    return None
    
def deactivate_user(admin, email):
     log_action(admin["email"],"deactivated user",email)
     if admin["role"] != "admin":
          print("permission denied")
          return
     users = read_users()
     for user in users:
          if user["email"] == email:
               user["active"] = False
               write_users(users) 
               print("user deactivated")
               return
     print("user not found")

def get_all_users(admin):
     if admin["role"] != "admin":
        print("permission denied")
        return []
     
     print(read_users())
     return True     
def activate_user(admin, email):
     log_action(admin["email"],"activated user",email)
     if admin["role"] != "admin":
          print("permission denied")
          return
     users = read_users()
     for user in users:
          if user["email"]== email:
                user["active"] = True
                write_users(users)
                print("user activated")
                return
     print("user not found")

def get_active_users():
     users = read_users()
     active = []
     for user in users:
          if user["active"]:
              active.append(user)
     return active

def change_password(logged_user,old_pass,new_pass):
     log_action(logged_user["email"],"password changed")
     users = read_users()
     for user in users:
       if user["email"] == logged_user["email"]:
          if user["password"] != hash_password(old_pass):
               print("password incorrect")
               return False
          if not validate_password(new_pass):
           print("new password invalid format")
           return False
          user["password"] = hash_password(new_pass)
          write_users(users)
          print("password changed successfully")
          return True
     print("user not found")
     return False
          
     

def generate_reset_code():
    return str(random.randint(100000, 999999))

def request_password_reset(email):
    users = read_users()
    for user in users:
        if user["email"]== email:
            code = generate_reset_code()
            user["reset_code"] = code
            write_users(users)

            return code
    print("email not found")
    return False

def reset_password(email, code, new_password):
    users = read_users()
    for user in users:
        if request_password_reset(email):
         if user["email"] == email:
            if user["reset_code"] != code:
                print("invalid reset code")
                return False
            if not validate_password(new_password):
                print("weak password")
                return False
            
            user["password"]= hash_password(new_password)
            user["reset_code"] = None

            write_users(users)
            print("password reset successful")
            log_action(email,"password reset")
            return True
        
    print("user not found")
    return False

def send_code_telegram(code):
    text = f"your reset code is{code}"
    TOKEN = "YOUR_BOT_TOKEN"
    CHAT_ID = "YOUR_CHAT_ID"
    url = f"https://api.telegram.org/bot8729662269:AAFLJpRjzWtaK6Ai3yLpYpnI5FK4c0AcaRI/sendMessage?chat_id=1355374886&text={urllib.parse.quote(text)}"
    with urllib.request.urlopen(url ) as response:
        result = response.read().decode()
        print("message sent:", result)