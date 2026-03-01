#Python encryption program

import random
import string

chars = " " + string.ascii_letters + string.digits + string.punctuation
chars = list(chars)
key = chars.copy()

random.shuffle(key)
#Encript the key using a simple substitution cipher
print(f"chars: {chars}")
print(f"key: {key}")

plain_text = input("Enter the text to encrypt: ")
cipher_text = ""

for char in plain_text:
    index = chars.index(char)
    cipher_text += key[index]

print(f"Plain text: {plain_text}")
print(f"Encrypted text: {cipher_text}")

#Decryption
cipher_text = input("Enter the text to decrypt: ")
plain_text = ""

for char in cipher_text:
    index = key.index(char)
    plain_text += chars[index]

print(f"Cipher text: {cipher_text}")
print(f"Decrypted text: {plain_text}")