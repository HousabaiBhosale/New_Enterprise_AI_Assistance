import unittest
from datetime import timedelta
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import auth

class TestAuth(unittest.TestCase):
    def test_password_hashing_and_verification(self):
        raw_pass = "SecurePass123!"
        hashed = auth.hash_password(raw_pass)
        self.assertNotEqual(hashed, raw_pass)
        self.assertIn("$", hashed)
        self.assertTrue(auth.verify_password(raw_pass, hashed))
        self.assertFalse(auth.verify_password("WrongPassword", hashed))

    def test_jwt_token_generation_and_decoding(self):
        payload = {"sub": "admin@enterprise.com", "role": "admin", "user_id": 1}
        token = auth.create_access_token(payload, expires_delta=timedelta(hours=2))
        self.assertIsInstance(token, str)
        self.assertEqual(len(token.split(".")), 3)

        decoded = auth.decode_access_token(token)
        self.assertEqual(decoded["sub"], "admin@enterprise.com")
        self.assertEqual(decoded["role"], "admin")
        self.assertEqual(decoded["user_id"], 1)
        self.assertIn("exp", decoded)

    def test_jwt_tampered_token_rejection(self):
        payload = {"sub": "user@enterprise.com", "role": "employee"}
        token = auth.create_access_token(payload)
        parts = token.split(".")
        tampered_token = f"{parts[0]}.{parts[1]}.invalidsignature123"
        
        with self.assertRaises(Exception):
            auth.decode_access_token(tampered_token)

    def test_jwt_expired_token(self):
        payload = {"sub": "user@enterprise.com", "role": "employee"}
        token = auth.create_access_token(payload, expires_delta=timedelta(seconds=-10))
        with self.assertRaises(Exception):
            auth.decode_access_token(token)

if __name__ == "__main__":
    unittest.main()
