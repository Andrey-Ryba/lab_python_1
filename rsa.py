def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False

    return True

def gcd(a: int, b: int) -> int:
    while b != 0:
        #алгоритм Евклида, вычисляем НОД
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1

    return gcd_val, x, y


def multiplicative_inverse(e: int, phi: int) -> int:
    g, x, y = extended_gcd(e, phi)

    if g != 1:
        raise ValueError("Multiplicative inverse does not exist")
    
    return x % phi


def generate_keypair(p: int, q: int) -> tuple[tuple[int, int], tuple[int, int]]:
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both p and q must be prime numbers")
    if p == q:
        raise ValueError("p and q must be distinct")
    
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Common choice for e
    e = 65537
    if gcd(e, phi) != 1:
        raise ValueError("e and phi are not coprime")
    
    d = multiplicative_inverse(e, phi)
    
    public_key = (e, n)
    private_key = (d, n)
    
    return public_key, private_key

def encrypt(public_key: tuple[int, int], text: str) -> list[int]:
    e, n = public_key
    cipher_list = []
    for char in text:
        m = ord(char)  # Convert character to its ASCII value
        if m >= n:
            raise ValueError(f"Character '{char}' has ASCII value {m} which is >= n ({n}). Choose larger primes.")
        c = pow(m, e, n)  # Modular exponentiation
        cipher_list.append(c)
    return cipher_list

def decrypt(private_key: tuple[int, int], cipher_list: list[int]) -> str:
    d, n = private_key
    text = []
    for c in cipher_list:
        m = pow(c, d, n)  # Modular exponentiation
        text.append(chr(m))  # Convert back to character
    return ''.join(text)


