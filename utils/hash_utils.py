import hashlib

def generate_hash(text):

    text = text.encode('utf-8')

    return hashlib.sha256(text).hexdigest()