from tkinter import Tk
from pages.login_page import LoginPage
from config.settings import APP_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT, BG_COLOR


def main():
    root = Tk()
    root.title(APP_TITLE)
    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    root.configure(bg=BG_COLOR)

    LoginPage(root)
    root.mainloop()


if __name__ == "__main__":
    main()
