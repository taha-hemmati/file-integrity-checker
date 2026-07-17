import hashlib
def generate_hash(text):
    hash_text = hashlib.sha256(text)
    final_hash = hash_text.hexdigest()
    return final_hash
    