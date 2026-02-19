from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# ----- Input message -----
message = input("Enter message to encrypt: ").encode()

# ----- Read public key from file -----
with open("public_key.pem", "rb") as f:
    public_key = RSA.import_key(f.read())

# ----- Encrypt -----
cipher_rsa = PKCS1_OAEP.new(public_key)
ciphertext = cipher_rsa.encrypt(message)

# ----- Show ciphertext in hex -----
print("Encrypted message (hex):", ciphertext.hex())
