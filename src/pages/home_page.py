from tkinter import *
from pages.add_product_page import AddProductPage
from pages.view_product_page import ViewProductPage
from utils.messagebox import confirm_action


class HomePage:
    def __init__(self):
        self.root = Tk()
        self.root.title("Simple Inventory System - Home")
        self.root.geometry("1024x720")
        self.root.resizable(False, False)
        self.root.configure(bg="#99ff99")

        self._build_menu()
        self._build_title()

        self.root.mainloop()

    def _build_title(self):
        frame = Frame(self.root, bd=1, relief=SOLID)
        frame.pack(pady=20)

        Label(
            frame,
            text="Simple Inventory System",
            font=("Arial", 40)
        ).pack()

    def _build_menu(self):
        menubar = Menu(self.root)

        account_menu = Menu(menubar, tearoff=0)
        account_menu.add_command(label="Logout", command=self.logout)
        account_menu.add_command(label="Exit", command=self.exit_app)

        inventory_menu = Menu(menubar, tearoff=0)
        inventory_menu.add_command(label="Add New Product", command=self.open_add)
        inventory_menu.add_command(label="View Products", command=self.open_view)

        menubar.add_cascade(label="Account", menu=account_menu)
        menubar.add_cascade(label="Inventory", menu=inventory_menu)

        self.root.config(menu=menubar)

    def open_add(self):
        AddProductPage(self.root)

    def open_view(self):
        ViewProductPage(self.root)

    def logout(self):
        if confirm_action("Are you sure you want to logout?"):
            self.root.destroy()
            from app import main
            main()

    def exit_app(self):
        if confirm_action("Are you sure you want to exit?"):
            self.root.destroy()
