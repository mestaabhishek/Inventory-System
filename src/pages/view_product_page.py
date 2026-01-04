from tkinter import *
from tkinter import ttk
from utils.database import DatabaseManager
from utils.messagebox import confirm_action, show_error


class ViewProductPage:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.window = Toplevel(parent)
        self.window.title("View Products")
        self.window.geometry("700x400")
        self.window.resizable(False, False)

        self.search_text = StringVar()

        self._build_ui()
        self.load_data()

    def _build_ui(self):
        top = Frame(self.window, bd=1, relief=SOLID)
        top.pack(fill=X)

        Label(top, text="View Products", font=("Arial", 18)).pack(pady=5)

        left = Frame(self.window)
        left.pack(side=LEFT, fill=Y, padx=10)

        Label(left, text="Search").pack(anchor=W)
        Entry(left, textvariable=self.search_text).pack(fill=X)

        Button(left, text="Search", command=self.search).pack(fill=X, pady=5)
        Button(left, text="Reset", command=self.reset).pack(fill=X, pady=5)
        Button(left, text="Delete", command=self.delete).pack(fill=X, pady=5)

        right = Frame(self.window)
        right.pack(side=RIGHT, fill=BOTH, expand=True)

        self.tree = ttk.Treeview(
            right,
            columns=("ID", "Name", "Qty", "Price"),
            show="headings"
        )

        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Product Name")
        self.tree.heading("Qty", text="Quantity")
        self.tree.heading("Price", text="Price")

        self.tree.column("ID", width=50)
        self.tree.column("Name", width=200)
        self.tree.column("Qty", width=80)
        self.tree.column("Price", width=80)

        self.tree.pack(fill=BOTH, expand=True)

    def load_data(self, keyword=None):
        self.tree.delete(*self.tree.get_children())
        records = self.db.fetch_products(keyword)
        for row in records:
            self.tree.insert("", END, values=row)

    def search(self):
        if not self.search_text.get():
            show_error("Enter product name to search")
            return
        self.load_data(self.search_text.get())

    def reset(self):
        self.search_text.set("")
        self.load_data()

    def delete(self):
        selected = self.tree.focus()
        if not selected:
            show_error("Please select a product to delete")
            return

        if confirm_action("Are you sure you want to delete this product?"):
            product_id = self.tree.item(selected)["values"][0]
            self.db.delete_product(product_id)
            self.load_data()
