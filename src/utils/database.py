import sqlite3
from src.config.settings import DATABASE_NAME


class DatabaseManager:
    def __init__(self, db_name=DATABASE_NAME):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._initialize_tables()

    def _initialize_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS admin (
                admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                password TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS product (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT,
                product_qty INTEGER,
                product_price INTEGER
            )
        """)
        self._create_default_admin()
        self.conn.commit()

    def _create_default_admin(self):
        self.cursor.execute(
            "SELECT * FROM admin WHERE username='admin' AND password='admin'"
        )
        if not self.cursor.fetchone():
            self.cursor.execute(
                "INSERT INTO admin (username, password) VALUES ('admin','admin')"
            )

    def validate_login(self, username, password):
        self.cursor.execute(
            "SELECT * FROM admin WHERE username=? AND password=?",
            (username, password)
        )
        return self.cursor.fetchone()

    def add_product(self, name, qty, price):
        self.cursor.execute(
            "INSERT INTO product VALUES (NULL,?,?,?)",
            (name, qty, price)
        )
        self.conn.commit()

    def fetch_products(self, keyword=None):
        if keyword:
            self.cursor.execute(
                "SELECT * FROM product WHERE product_name LIKE ?",
                (f"%{keyword}%",)
            )
        else:
            self.cursor.execute("SELECT * FROM product")
        return self.cursor.fetchall()

    def delete_product(self, product_id):
        self.cursor.execute(
            "DELETE FROM product WHERE product_id=?",
            (product_id,)
        )
        self.conn.commit()

    def close(self):
        self.conn.close()
