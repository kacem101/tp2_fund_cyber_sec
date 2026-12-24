from math import gcd

ALPHABET_SIZE = 26


def _validate_key(a: int, b: int) -> None:
    if not 1 <= a < ALPHABET_SIZE or gcd(a, ALPHABET_SIZE) != 1:
        raise ValueError(
            f"Invalid key: a must be coprime with 26 (gcd(a, 26) = 1), got a = {a}"
        )
    if not 0 <= b < ALPHABET_SIZE:
        raise ValueError(f"Invalid key: b must be between 0 and 25, got b = {b}")


def affine_encrypt(text: str, a: int, b: int) -> str:
    _validate_key(a, b)
    result = []
    for ch in text:
        if ch.isupper():
            x = ord(ch) - ord("A")
            result.append(chr((a * x + b) % 26 + ord("A")))
        elif ch.islower():
            x = ord(ch) - ord("a")
            result.append(chr((a * x + b) % 26 + ord("a")))
        else:
            result.append(ch)
    return "".join(result)


def affine_decrypt(text: str, a: int, b: int) -> str:
    _validate_key(a, b)
    a_inv = pow(a, -1, ALPHABET_SIZE)
    result = []
    for ch in text:
        if ch.isupper():
            y = ord(ch) - ord("A")
            result.append(chr((a_inv * (y - b)) % 26 + ord("A")))
        elif ch.islower():
            y = ord(ch) - ord("a")
            result.append(chr((a_inv * (y - b)) % 26 + ord("a")))
        else:
            result.append(ch)
    return "".join(result)
