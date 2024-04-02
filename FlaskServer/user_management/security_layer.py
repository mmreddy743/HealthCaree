import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def verify_password(password, hashed_password):
    return hashlib.md5(password.encode()).hexdigest() == hashed_password