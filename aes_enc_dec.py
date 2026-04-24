from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import os
def generate_key(password):
    return hashlib.sha256(password.encode()).digest()
def encrypt(filename, password):
    key = generate_key(password)

    with open(filename, "rb") as file:
        data = file.read()

    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    with open(filename + ".enc", "wb") as file:
        file.write(cipher.nonce)   
        file.write(tag)            
        file.write(ciphertext)

    print("File encrypted successfully")
def decrypt(filename, password):
    key = generate_key(password)

    with open(filename, "rb") as file:
        nonce = file.read(16)
        tag = file.read(16)
        ciphertext = file.read()

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    try:
        data = cipher.decrypt_and_verify(ciphertext, tag)
    except:
        print("Invalid password or corrupted file")
        return

    output_file = filename.replace(".enc", "_decrypted")

    with open(output_file, "wb") as file:
        file.write(data)

    print("File decrypted successfully")
choice = input("Enter 'E' to encrypt or 'D' to decrypt: ").lower()

if choice == 'e':
    filename = input("Enter file name: ")
    password = input("Enter password: ")

    if os.path.exists(filename):
        encrypt(filename, password)
    else:
        print(f"{filename} not found")

elif choice == 'd':
    filename = input("Enter file name: ")
    password = input("Enter password: ")

    if os.path.exists(filename):
        decrypt(filename, password)
    else:
        print(f"{filename} not found")

else:
    print("Invalid choice")