import pytest

from app.services.affine import affine_decrypt, affine_encrypt
from app.services.caesar import caesar_crack, caesar_decrypt, caesar_encrypt
from app.services.hill import hill_decrypt, hill_encrypt


class TestCaesar:
    def test_known_vector(self):
        assert caesar_encrypt("ATTACK", 3) == "DWWDFN"

    def test_roundtrip(self):
        text = "Meet me at the bridge at dawn!"
        assert caesar_decrypt(caesar_encrypt(text, 17), 17) == text

    def test_non_alphabetic_characters_unchanged(self):
        assert caesar_encrypt("ABC 123!", 5) == "FGH 123!"

    def test_key_wraps_mod_26(self):
        assert caesar_encrypt("abc", 29) == caesar_encrypt("abc", 3)

    def test_crack_recovers_english_plaintext(self):
        plaintext = "the quick brown fox jumps over the lazy dog"
        ciphertext = caesar_encrypt(plaintext, 11)
        candidates = caesar_crack(ciphertext, limit=3)
        assert candidates[0]["text"] == plaintext
        assert candidates[0]["key"] == 11
        scores = [candidate["score"] for candidate in candidates]
        assert scores == sorted(scores)


class TestAffine:
    def test_known_vector(self):
        assert affine_encrypt("A", 5, 8) == "I"

    def test_roundtrip(self):
        text = "Affine cipher test 42"
        assert affine_decrypt(affine_encrypt(text, 7, 3), 7, 3) == text

    def test_invalid_a_raises(self):
        with pytest.raises(ValueError, match="coprime"):
            affine_encrypt("hello", 2, 3)

    def test_invalid_b_raises(self):
        with pytest.raises(ValueError, match="between 0 and 25"):
            affine_encrypt("hello", 5, 26)


class TestHill:
    KEY = [[3, 3], [2, 5]]

    def test_known_vector(self):
        assert hill_encrypt("HI", self.KEY) == "tc"

    def test_roundtrip(self):
        text = "Hill cipher"
        ciphertext = hill_encrypt(text, self.KEY)
        assert hill_decrypt(ciphertext, self.KEY) == text.replace(" ", "").lower()

    def test_odd_length_input_is_padded(self):
        ciphertext = hill_encrypt("ABC", self.KEY)
        assert len(ciphertext) == 4

    def test_non_invertible_matrix_raises(self):
        with pytest.raises(ValueError, match="not invertible"):
            hill_encrypt("hello", [[1, 2], [2, 4]])
