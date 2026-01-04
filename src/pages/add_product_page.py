from tkinter import *
from utils.database import DatabaseManager


class AddProductPage:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.window = Toplevel(parent)
        self.window.title("Add Product")

        self.name = StringVar()
        self.qty = IntVar()
        self.price = IntVar()

        self._build_ui()

    def _build_ui(self):
        Label(self.window, text="Product Name").grid(row=0, column=0)
        Entry(self.window, textvariable=self.name).grid(row=0, column=1)

        Label(self.window, text="Quantity").grid(row=1, column=0)
        Entry(self.window, textvariable=self.qty).grid(row=1, column=1)

        Label(self.window, text="Price").grid(row=2, column=0)
        Entry(self.window, textvariable=self.price).grid(row=2, column=1)

        Button(self.window, text="Save", command=self.save).grid(
            row=3, columnspan=2, pady=10
        )

    def save(self):
        self.db.add_product(
            self.name.get(),
            self.qty.get(),
            self.price.get()
        )
        self.window.destroy()
