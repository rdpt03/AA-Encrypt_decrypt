from Crypto.Hash import SHA256

# ----- Input message -----
message = input("Enter message to hash (SHA-256): ").encode()

# ----- Create SHA-256 hash -----
hash_obj = SHA256.new(message)

# ----- Show result -----
print("SHA-256 digest (hex):", hash_obj.hexdigest())
