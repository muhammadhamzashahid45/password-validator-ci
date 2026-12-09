import unittest
from password_validator import is_strong_password

class PasswordValidatorTests(unittest.TestCase):
    def test_strong_password(self):
        self.assertTrue(is_strong_password("SecurePass1"))

    def test_short_password(self):
        self.assertFalse(is_strong_password("Ab1"))
