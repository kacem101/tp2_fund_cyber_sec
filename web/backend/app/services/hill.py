from math import gcd

ALPHABET_SIZE = 26
Matrix = list[list[int]]


def _to_nums(text: str) -> list[int]:
    return [ord(c) - ord("a") for c in text.lower() if c.isalpha()]


def _to_text(nums: list[int]) -> str:
    return "".join(chr(n % ALPHABET_SIZE + ord("a")) for n in nums)


def _validate_matrix(matrix: Matrix) -> None:
    (a, b), (c, d) = matrix
    det = (a * d - b * c) % ALPHABET_SIZE
    if gcd(det, ALPHABET_SIZE) != 1:
        raise ValueError(
            f"Key matrix is not invertible mod 26 "
            f"(det = {det}, gcd(det, 26) = {gcd(det, ALPHABET_SIZE)})"
        )


def _inverse_matrix(matrix: Matrix) -> Matrix:
    (a, b), (c, d) = matrix
    det = (a * d - b * c) % ALPHABET_SIZE
    det_inv = pow(det, -1, ALPHABET_SIZE)
    return [
        [(d * det_inv) % ALPHABET_SIZE, (-b * det_inv) % ALPHABET_SIZE],
        [(-c * det_inv) % ALPHABET_SIZE, (a * det_inv) % ALPHABET_SIZE],
    ]


def _multiply(matrix: Matrix, text: str) -> str:
    nums = _to_nums(text)
    if len(nums) % 2 != 0:
        nums.append(ord("x") - ord("a"))
    result = []
    for i in range(0, len(nums), 2):
        x, y = nums[i], nums[i + 1]
        (a, b), (c, d) = matrix
        result.append((a * x + b * y) % ALPHABET_SIZE)
        result.append((c * x + d * y) % ALPHABET_SIZE)
    return _to_text(result)


def hill_encrypt(text: str, matrix: Matrix) -> str:
    _validate_matrix(matrix)
    return _multiply(matrix, text)


def hill_decrypt(text: str, matrix: Matrix) -> str:
    _validate_matrix(matrix)
    return _multiply(_inverse_matrix(matrix), text)
