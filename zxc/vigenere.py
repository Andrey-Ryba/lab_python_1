def clear_word(word):
    clean_w = ''

    for i in word:
        if i.isalpha():
            clean_w += i

    return clean_w


def word_to_num(text: str, wordenter: str):
    wordenter = clear_word(wordenter)
    keyword_in_numbers = []
    i = 0

    while i < len(text):
        if len(wordenter) != 0:
            keyword_in_numbers.append(ord(wordenter[i%len(wordenter)]) - 65)
        else:
            #если защифрованное слово равно пустой строке, то сдвиг равен 0
            keyword_in_numbers.append(0)
        i += 1

    return keyword_in_numbers
    

def encrypt(plaintext: str, keyword: str):
    result_encrypt = ''
    gaps = word_to_num(plaintext, keyword.upper())
    j = 0

    for i in plaintext:
        result_encrypt += chr((ord(i) - 32 + gaps[j]) % 95 + 32)
        j += 1

    return result_encrypt


def decrypt(ciphertext: str, keyword: str):
    result_decrypt = ''
    gaps = word_to_num(ciphertext, keyword.upper())
    j = 0

    for i in ciphertext:
        result_decrypt += chr((ord(i) - 32 - gaps[j]) % 95 + 32)
        j += 1

    return result_decrypt

