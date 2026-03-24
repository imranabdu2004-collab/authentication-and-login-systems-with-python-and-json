import re
def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern,email) is not None

a = validate_email("imre34@gmail.com")

def validate_password(password):
    if len(password) < 8:
        return False
    
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)

    return has_letter and has_digit
def validate_username(name):
    name = name.strip()
    if len(name) < 4:
        print("very short name")
        return False
    if not name.isalnum():
        print("and inccorect format")
        return False
    return True

def sanitize_text(text):
    return text.strip()

def validate_phone(phone):
     phone.strip()
     if not phone.isdigit():    
       return False
    
     if phone.startswith("09") and len(phone) ==  10 :
        return True
    
     if  phone.startswith("2519") and len(phone) == 12:
      return True
    
     return False
