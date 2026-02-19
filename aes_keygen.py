from Crypto.Random import get_random_bytes

def generate_aes_key():
    #generate the key
    key = get_random_bytes(32)  # 256-bit AES key
    print("Generated AES key (hex):", key.hex())
    return key

# Run generator
generate_aes_key()
