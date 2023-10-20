from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import binascii
#import os

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def AESCBC_ECB_decrypt(key, nonce, cipher_data):
    try:
        # Convert key, nonce, and cipher_data from hex to bytes
        key = binascii.unhexlify(key)
        nonce = binascii.unhexlify(nonce)
        cipher_data = binascii.unhexlify(cipher_data)

        # Initialize AES in ECB mode
        cipher = Cipher(algorithms.AES(key), modes.ECB(), backend=default_backend()).decryptor()

        # Split cipher_data into blocks of 16 bytes
        blocks = [cipher_data[i:i+16] for i in range(0, len(cipher_data), 16)]

        # Initialize plaintext and iv
        plaintext = b""
        iv = nonce

        # Decrypt each block
        for block in blocks:
            decrypted_block = cipher.update(block)
            plaintext_block = xor_bytes(decrypted_block, iv)
            plaintext += plaintext_block
            iv = block

        # Unpad plaintext
        unpadder = padding.PKCS7(128).unpadder()
        plaintext = unpadder.update(plaintext) + unpadder.finalize()

        return plaintext.decode('utf-8')
    except Exception as e:
        print(f"An error occurred: {e}")

# Main code to check the functions
if __name__ == "__main__":
    try:
        key = "f95a00c0b178acb6c24a85146024146c1bb51d26d93182394228742f58ead6d1"
        nonce = "e0751dcbafd5612e14013c23ac20600f"
        
        # Test = cipher_ data = c1052aee4cd8af8218c965f770326a2ff0860770154d7e783b3686b80c45d3f0
        cipher_data = "e0d32b6e335d7ff45f567b77403b122bdacfd94163377bd0039a807ed20d015c".strip()
      
        #Error handeler 
        print(AESCBC_ECB_decrypt(key, nonce, cipher_data))
    except Exception as e:
        print(f"An error occurred: {e}")
