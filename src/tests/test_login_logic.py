import unittest
from src.utils.database import DatabaseManager
import os


class TestLoginLogic(unittest.TestCase):

    TEST_DB = "test_login.db"

    def setUp(self):
        self.db = DatabaseManager(self.TEST_DB)

    def tearDown(self):
        self.db.close()
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)

    def test_valid_login(self):
        self.assertIsNotNone(
            self.db.validate_login("admin", "admin")
        )

    def test_invalid_login(self):
        self.assertIsNone(
            self.db.validate_login("wrong", "wrong")
        )


if __name__ == "__main__":
    unittest.main()
