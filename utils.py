import json
import bcrypt
import os

USERS_FILE = "users.json"

def load_users():
    if not os.path.exists(USERS_FILE):
        print(f"DEBUG: {USERS_FILE} not found. Returning empty dict.")
        return {}
    try:
        with open(USERS_FILE, "r") as f:
            users = json.load(f)
            print(f"DEBUG: Loaded users: {users}")
            return users
    except json.JSONDecodeError:
        print(f"DEBUG: Error decoding JSON from {USERS_FILE}. Returning empty dict.")
        return {}
    except Exception as e:
        print(f"DEBUG: An unexpected error occurred while loading users: {e}")
        return {}

def save_users(users):
    try:
        with open(USERS_FILE, "w") as f:
            json.dump(users, f, indent=4)
            print(f"DEBUG: Saved users: {users}")
    except Exception as e:
        print(f"DEBUG: An unexpected error occurred while saving users: {e}")

def hash_password(password):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    print(f"DEBUG: Hashed password: {hashed}")
    return hashed

def check_password(password, hashed_password):
    is_valid = bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    print(f"DEBUG: Checking password for '{password}' against '{hashed_password}'. Result: {is_valid}")
    return is_valid

def add_user(username, password, region, tribe):
    print(f"DEBUG: Attempting to add user: {username}")
    users = load_users()
    if username in users:
        print(f"DEBUG: User {username} already exists.")
        return False  # User already exists
    
    hashed_pwd = hash_password(password)
    users[username] = {
        "password": hashed_pwd,
        "region": region,
        "tribe": tribe
    }
    save_users(users)
    print(f"DEBUG: User {username} added successfully.")
    return True

def authenticate_user(username, password):
    print(f"DEBUG: Attempting to authenticate user: {username}")
    users = load_users()
    user_data = users.get(username)
    if user_data:
        print(f"DEBUG: User {username} found. Checking password.")
        if check_password(password, user_data["password"]):
            print(f"DEBUG: User {username} authenticated successfully.")
            return True
        else:
            print(f"DEBUG: Password mismatch for user {username}.")
    else:
        print(f"DEBUG: User {username} not found.")
    return False