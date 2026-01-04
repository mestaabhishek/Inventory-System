import unittest
from src.models.product import Product


class TestProductModel(unittest.TestCase):

    def test_product_creation(self):
        product = Product(1, "Laptop", 2, 50000)
        self.assertEqual(product.name, "Laptop")
        self.assertEqual(product.quantity, 2)
        self.assertEqual(product.price, 50000)


if __name__ == "__main__":
    unittest.main()
