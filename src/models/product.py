class Product:
    """
    Product model representing a single inventory item.
    """

    def __init__(self, product_id: int, name: str, quantity: int, price: int):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price

    def __repr__(self):
        return (
            f"Product(id={self.product_id}, "
            f"name='{self.name}', "
            f"quantity={self.quantity}, "
            f"price={self.price})"
        )

    def to_tuple(self):
        """
        Convert product object to tuple format
        suitable for database insertion or UI display.
        """
        return (
            self.product_id,
            self.name,
            self.quantity,
            self.price
        )
