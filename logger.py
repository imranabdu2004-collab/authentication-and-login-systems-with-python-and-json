import json 
from datetime import datetime

def log_action(user_email, action, target = None):
    try:
        with open("logs.json", "r") as file:
            logs = json.load(file)
    except:
        logs = []

    logs.append({
        "user": user_email,
        "action":action,
        "target": target,
        "time": datetime.now().strftime("%y-%M-%d %H:%m:%S")
    })

    with open("logs.json","w" )as file:
        json.dump(logs,file,indent=4)
        
print("LOGGER FUNCTION CALLED")
