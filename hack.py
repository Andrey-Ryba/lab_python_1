def decrypt(text: str, key: int) -> str:
    result = []
    
    for ch in text:
        if 32 <= ord(ch) <= 126:
            # Сдвиг с учётом ключа
            offset = (ord(ch) - 32 - key) % 95  # 95 = 126 - 32 + 1
            result.append(chr(32 + offset))
        else:
            # Оставляем символы вне диапазона как есть
            result.append(ch)
    
    return ''.join(result)


def get_letter_freq(text: str) -> dict:
    text = text.lower()
    # заполняем массив нулями
    counts = {chr(c): 0 for c in range(32, 126+1)}
    total_letters = 0

    for ch in text:
        # заполняем количество каждого символа
        if ch in counts:
            counts[ch] += 1
            total_letters += 1
        # если букв нет, то возвращаем массив с нулями
    if total_letters == 0:
        return counts
    
    return {c: (count / total_letters) * 100 for c, count in counts.items()}


def freq_score(text_freq: dict) -> float:
    # через score определяем сумму отклонений. чем меньше отклонение - тем больше текст похож на оригинал
    score = 0
    # примерная частота символов из ASCII
    english_freq = {
        ' ': 15.0, '!': 0.1, '"': 0.2, '#': 0.1, '$': 0.1, '%': 0.1, 
        '&': 0.1, "'": 0.2, '(': 0.1, ')': 0.1, '*': 0.1, '+': 0.1, 
        ',': 0.5, '-': 0.3, '.': 0.6, '/': 0.1, '0': 0.5, '1': 0.5, 
        '2': 0.5, '3': 0.3, '4': 0.3, '5': 0.3, '6': 0.3, '7': 0.3, 
        '8': 0.3, '9': 0.3, ':': 0.1, ';': 0.1, '<': 0.1, '=': 0.1, 
        '>': 0.1, '?': 0.1, '@': 0.1, 'A': 0.6, 'B': 0.1, 'C': 0.2, 
        'D': 0.3, 'E': 1.0, 'F': 0.2, 'G': 0.2, 'H': 0.5, 'I': 0.5, 
        'J': 0.1, 'K': 0.1, 'L': 0.3, 'M': 0.2, 'N': 0.5, 'O': 0.5, 
        'P': 0.2, 'Q': 0.1, 'R': 0.5, 'S': 0.5, 'T': 0.7, 'U': 0.2, 
        'V': 0.1, 'W': 0.2, 'X': 0.1, 'Y': 0.1, 'Z': 0.1, '[': 0.1, 
        '\\': 0.1, ']': 0.1, '^': 0.1, '_': 0.1, '`': 0.1, 'a': 6.0, 
        'b': 1.2, 'c': 2.2, 'd': 3.5, 'e': 10.0, 'f': 2.0, 'g': 1.8, 
        'h': 5.0, 'i': 5.5, 'j': 0.1, 'k': 0.6, 'l': 3.0, 'm': 2.0, 
        'n': 5.5, 'o': 6.0, 'p': 1.5, 'q': 0.1, 'r': 5.0, 's': 5.0, 
        't': 7.5, 'u': 2.5, 'v': 0.8, 'w': 1.8, 'x': 0.1, 'y': 1.5, 
        'z': 0.1, '{': 0.1, '|': 0.1, '}': 0.1, '~': 0.1
    }

    # сумма отклонений
    for c in range(32, 126+1):
        char = chr(c)
        # get берет букву из словаря, если её нет, то возвращает ноль
        score += abs(text_freq.get(char, 0) - english_freq.get(char, 0))
    return score


def hack(ciphertext: str) -> tuple[str, int]:
    best_key = None
    best_text = None
    best_score = float('inf')

    for key in range(1, 95):
        decrypted = decrypt(ciphertext, key)
        freq = get_letter_freq(decrypted)
        score = freq_score(freq)

        # ищем лучщий score, то есть где меньше отклонений
        if score < best_score:
            best_score = score
            best_key = key
            best_text = decrypted

    return best_text, best_key


