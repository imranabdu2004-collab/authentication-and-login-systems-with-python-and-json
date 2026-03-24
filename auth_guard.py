def require_login(user):
    if not user:
        print("login required")
        return False
    return True

def require_admin(user):
    if not user:
        print("login required")
        return False
    
    if user.get("role") != "admin":
        print("admin permission required")
        return False
    
    return True