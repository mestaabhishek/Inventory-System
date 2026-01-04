from tkinter import *
from utils.database import DatabaseManager
from pages.home_page import HomePage
from utils.messagebox import show_error


class LoginPage:
    def __init__(self, root):
        self.root = root
        self.db = DatabaseManager()
        self.username = StringVar()
        self.password = StringVar()
        self._build_ui()

    def _build_ui(self):
        Label(self.root, text="Administrator Login", font=("Arial", 20)).pack(pady=20)

        Entry(self.root, textvariable=self.username).pack()
        Entry(self.root, textvariable=self.password, show="*").pack()

        Button(self.root, text="Login", command=self.login).pack(pady=10)

    def login(self):
        result = self.db.validate_login(
            self.username.get(),
            self.password.get()
        )
        if result:
            self.root.destroy()
            HomePage()
        else:
            show_error("Invalid username or password")
