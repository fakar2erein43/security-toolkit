import hashlib

def hash_text(text):
    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    return md5_hash, sha256_hash

text = input("Enter text to hash (e.g. a password): ")
md5_result, sha256_result = hash_text(text)

print("\nOriginal text:", text)
print("MD5:   ", md5_result)
print("SHA256:", sha256_result)

print("\n--- Important lesson ---")
print("Try running this again with the SAME text.")
print("You'll get the EXACT SAME hash every time.")
print("This is how websites check your password without storing it directly.")
