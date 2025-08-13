import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

recipient = input("Enter the name of the recipient: ").strip()
sender = input("Enter your name: ").strip()
file_path = r""  # Enter your file path

key_filename = f"{recipient}_public_key.pem"
if not os.path.exists(key_filename):
    raise FileNotFoundError(f"Public key not found: {key_filename}")

with open(key_filename, "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

symmetric_key = Fernet.generate_key()
fernet = Fernet(symmetric_key)

with open(file_path, "rb") as f:
    plaintext = f.read()

ciphertext = fernet.encrypt(plaintext)

with open(f"{sender}_encrypted_file.bin", "wb") as f:
    f.write(ciphertext)

encrypted_key = public_key.encrypt(
    symmetric_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

with open(f"{sender}_encrypted_key.bin", "wb") as f:
    f.write(encrypted_key)

print("File encrypted and ready to send to", recipient)
print("Send them: encrypted_file.bin + encrypted_key.bin")
