import bcrypt

def generate_hash(psw):
    psw_bytpes = psw.encode("utf-8")

    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(psw_bytpes, salt)
    return hashed.decode("utf-8")

def is_valid_hash(psw, hashed_str):
    """retuns true if the plain-text password matches the stored hash"""
    psw_bytes = psw.encode("utf-8")
    hash_bytes = hashed_str.encode("utf-8")
    return bcrypt.checkpw(psw_bytes, hash_bytes)

stored_hash = generate_hash("Iliketrains")

print(f"Correct password: 'Iliketrains", {is_valid_hash("Iliketrains", stored_hash)})
print(f"Wrong password:   'iloketrains', {is_valid_hash("iloketrains", stored_hash)}")