import hashlib
import base64
def hash_generator_256(password):
    object_hashed = hashlib.sha256(password.encode())
    result = object_hashed.hexdigest()
    return result

def hash_generator_512(password):
    obj = hashlib.sha512(password.encode())
    result = obj.hexdigest()
    return result

def encode_base64(text):
    obj = base64.b64encode(text.encode())
    result = obj.decode()
    return result

def decode_base64(text):
    obj = base64.b64decode(text.encode().decode())
    result = obj.decode()
    return result

def is_base64(text: str) -> bool:
    try:
        obj = base64.b64decode(text, validate=True)
        return True
    except Exception:
        return False