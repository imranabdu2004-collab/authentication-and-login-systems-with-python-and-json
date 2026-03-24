import json
filename = "users.json"

def read_users():
    try:
        with open(filename,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def write_users(users):
    with open(filename,"w") as file:
        return  json.dump(users, file, indent=4)