def encrypt(plaintext: str, shift: int):
    result_encrypt = ''

    for i in plaintext:
        result_encrypt += chr(32 + (ord(i) - 32 + shift) % 95)

    return result_encrypt


def decrypt(ciphertext: str, shift: int):
    result_decrypt = ''
    
    for i in ciphertext:
        result_decrypt += chr(32 + (ord(i) - 32 - shift) % 95)

    return result_decrypt


