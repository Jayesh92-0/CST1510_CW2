import os 
import bcrypt

def generate_hash(psw):
    psw_bytes = psw.encode("utf-8")
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(psw_bytes, salt).decode("utf-8")

def is_valid_hash(psw, hash_str):
    return bcrypt.checkpw(psw.encode("utf-8"), hash_str.encode("utf-8"))

def register_user(name, password, filepath="lab_users.txt"):
    """Hash the password and append 'name, hash' as a new line in the file"""
    hashed = generate_hash(password)
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(f"{name},{hashed}\n")
    print(f"Registered {name}.")

def login_user(name, password, filepath= "lab_users.txt"):
    """Return True if name +password match an entry in the file"""    
    if not os.path.exists(filepath):
        return False

    with open (filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            stored_name, stored_hash = line.split(",", 1)
            if stored_name == name and is_valid_hash(password, stored_hash):
                return True
    return False

open("lab_users.txt", "w").close()

register_user("alice", "Wonderland1")
register_user("bob", "Builder42")

print()

print("alice, correct password: ", login_user("alice","Wonderland1"))
print("alice, wrong password: ", login_user("alice", "wrongpass"))
print("unknown user 'carol': ", login_user("carol", "Wonderland1"))