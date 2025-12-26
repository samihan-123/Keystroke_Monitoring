from cryptography.fernet import Fernet
import os

class LogEncryptor:
    def __init__(self, key_file="src/security/secret.key"):
        self.key_file = key_file
        self.key = self.load_or_create_key()
        self.cipher = Fernet(self.key)

    def load_or_create_key(self):
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(key)
            return key
        else:
            with open(self.key_file, "rb") as f:
                return f.read()

    def encrypt_file(self, input_file, output_file):
        with open(input_file, "rb") as f:
            data = f.read()

        encrypted_data = self.cipher.encrypt(data)

        with open(output_file, "wb") as f:
            f.write(encrypted_data)

        print(f"🔐 Encrypted: {input_file}")
    def encrypt_log(self, log_file, encrypted_file):
        self.encrypt_file(log_file, encrypted_file)             
if __name__ == "__main__":
    encryptor = LogEncryptor()
    encryptor.encrypt_log("logs/sample_log.txt", "logs/encrypted_sample_log.dat")       
        