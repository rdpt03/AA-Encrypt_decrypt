from Crypto.Cipher import AES


def is_valid_hex_key(key):
    #Check if the key is 64-character hexadecimal.
    if len(key) != 64:
        return False
    try:
        bytes.fromhex(key)
        return True
    except ValueError:
        return False


def decrypt_file_to_string(key):
    # convert key from hex
    aes_key = bytes.fromhex(key)

    # read encrypted file
    try:
        with open("aes_encrypted.bin", "rb") as f:
            data = f.read()
    except FileNotFoundError:
        print("ERROR: File 'aes_encrypted.bin' not found!")
        return

    # split nonce, tag, ciphertext
    nonce = data[:16]       # AES EAX nonce is 16 bytes
    tag = data[16:32]       # tag is 16 bytes
    ciphertext = data[32:]  # rest is ciphertext

    # decrypt
    try:
        cipher = AES.new(aes_key, AES.MODE_EAX, nonce=nonce)
        decrypted = cipher.decrypt_and_verify(ciphertext, tag)
        print("Decryption complete! Original message:")
        print(decrypted.decode())
    except ValueError:
        print("ERROR: Decryption failed! Wrong key or corrupted file.")


if __name__ == "__main__":
    # input AES key
    key_input = input("Enter AES key in hex (64 chars for 256-bit): ")

    # validate key
    if not is_valid_hex_key(key_input):
        print("ERROR: Invalid AES key! Must be 64 hexadecimal characters (0-9, a-f).")
        exit(1)

    # decrypt
    decrypt_file_to_string(key_input)
