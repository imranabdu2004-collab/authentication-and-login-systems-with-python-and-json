from auth import *
code = request_password_reset("ali@gmail.com")


send_code_telegram(code)
code1 = input("code sent to telegram")
reset_password("ali@gmail.com", code1, "newpass123")