from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# ----- Input ciphertext in hex -----
ciphertext_hex = input("Enter ciphertext in hex: ")
ciphertext = bytes.fromhex(ciphertext_hex)

# ----- Read private key from file -----
with open("private_key.pem", "rb") as f:
    private_key = RSA.import_key(f.read())

# ----- Decrypt -----
cipher_rsa = PKCS1_OAEP.new(private_key)
decrypted = cipher_rsa.decrypt(ciphertext)

# ----- Show original message -----
print("Decrypted message:", decrypted.decode())
