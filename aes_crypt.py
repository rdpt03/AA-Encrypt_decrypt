from Crypto.Cipher import AES


def is_valid_hex_key(key):
    #Check if the key is 64-character hexadecimal
    #if len(key) != 64:
        #return False
    try:
        bytes.fromhex(key)
        return True
    except ValueError:
        return False


def crypt_string_to_file(key, uncrypted_text):
    # convert key from hex
    aes_key = bytes.fromhex(key)

    # encrypt
    cipher = AES.new(aes_key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(uncrypted_text)

    # save to file
    with open("aes_encrypted.bin", "wb") as f:
        f.write(cipher.nonce + tag + ciphertext)  # nonce + tag + ciphertext

    print("Encryption complete! Data saved in 'aes_encrypted.bin'.")


if __name__ == "__main__":
    # input AES key (must be 64 hex chars for 256-bit)
    key_input = input("Enter AES key in hex (64 chars for 256-bit): ")

    # validate key
    if not is_valid_hex_key(key_input):
        print("ERROR: Invalid AES key! Must be 64 hexadecimal characters (0-9, a-f).")
        exit(1)

    # input message
    plaintext = input("Enter message to encrypt: ").encode()

    # encrypt
    crypt_string_to_file(key_input, plaintext)
