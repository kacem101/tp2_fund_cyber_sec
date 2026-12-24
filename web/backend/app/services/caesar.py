import string

ALPHABET_SIZE = 26

ENGLISH_FREQUENCIES = {
    "a": 8.167, "b": 1.492, "c": 2.782, "d": 4.253, "e": 12.702,
    "f": 2.228, "g": 2.015, "h": 6.094, "i": 6.966, "j": 0.153,
    "k": 0.772, "l": 4.025, "m": 2.406, "n": 6.749, "o": 7.507,
    "p": 1.929, "q": 0.095, "r": 5.987, "s": 6.327, "t": 9.056,
    "u": 2.758, "v": 0.978, "w": 2.360, "x": 0.150, "y": 1.974,
    "z": 0.074,
}


def _shift(text: str, key: int) -> str:
    key %= ALPHABET_SIZE
    result = []
    for ch in text:
        if ch.isupper():
            result.append(chr((ord(ch) - ord("A") + key) % 26 + ord("A")))
        elif ch.islower():
            result.append(chr((ord(ch) - ord("a") + key) % 26 + ord("a")))
        else:
            result.append(ch)
    return "".join(result)


def caesar_encrypt(text: str, key: int) -> str:
    return _shift(text, key)


def caesar_decrypt(text: str, key: int) -> str:
    return _shift(text, -key)


def chi_squared_score(text: str) -> float:
    counts = dict.fromkeys(string.ascii_lowercase, 0)
    for ch in text.lower():
        if ch in counts:
            counts[ch] += 1
    total = sum(counts.values())
    if total == 0:
        return 0.0
    score = 0.0
    for letter, observed in counts.items():
        expected = ENGLISH_FREQUENCIES[letter] / 100 * total
        score += (observed - expected) ** 2 / expected
    return score


def caesar_crack(ciphertext: str, limit: int) -> list[dict]:
    candidates = [
        {
            "key": key,
            "text": caesar_decrypt(ciphertext, key),
            "score": chi_squared_score(caesar_decrypt(ciphertext, key)),
        }
        for key in range(ALPHABET_SIZE)
    ]
    candidates.sort(key=lambda candidate: candidate["score"])
    return candidates[:limit]
