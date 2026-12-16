import bcrypt

def generate_hash(psw):
    """Hash a plaintext password with a fresh salt and return it as a string."""
    psw_bytes = psw.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(psw_bytes, salt)
    return hashed.decode("utf-8")

if __name__ == "__main__":
    hash1 = generate_hash("Magic123")
    hash2 = generate_hash("Magic123")

    print("Hash1: ", hash1)
    print("Hash2: ", hash2)
    print("Are they the same?", hash1 == hash2)