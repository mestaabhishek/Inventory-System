import unittest
from src.utils.database import DatabaseManager
import os


class TestDatabaseManager(unittest.TestCase):

    TEST_DB = "test_inventory.db"

    def setUp(self):
        self.db = DatabaseManager(self.TEST_DB)

    def tearDown(self):
        self.db.close()
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)

    def test_admin_login_valid(self):
        result = self.db.validate_login("admin", "admin")
        self.assertIsNotNone(result)

    def test_add_product(self):
        self.db.add_product("Mouse", 10, 500)
        products = self.db.fetch_products()
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0][1], "Mouse")

    def test_search_product(self):
        self.db.add_product("Keyboard", 5, 1000)
        results = self.db.fetch_products("Key")
        self.assertEqual(len(results), 1)

    def test_delete_product(self):
        self.db.add_product("Monitor", 3, 7000)
        product_id = self.db.fetch_products()[0][0]
        self.db.delete_product(product_id)
        self.assertEqual(len(self.db.fetch_products()), 0)


if __name__ == "__main__":
    unittest.main()
