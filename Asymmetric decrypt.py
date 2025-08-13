from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.fernet import Fernet

sender = input("Enter the name of the sender (e.g. bob): ").strip()

with open("Jarod_private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

key_filename = f"{sender}_encrypted_key.bin"
with open(key_filename, "rb") as f:
    encrypted_key = f.read()

symmetric_key = private_key.decrypt(
    encrypted_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

encrypted_file = f"{sender}_encrypted_file.bin"
with open(encrypted_file, "rb") as f:
    encrypted_data = f.read()

fernet = Fernet(symmetric_key)
plaintext = fernet.decrypt(encrypted_data)

output_file = f"decrypted_{sender}.docx"
with open(output_file, "wb") as f:
    f.write(plaintext)

print(f"Decryption successful. File saved as: {output_file}")
