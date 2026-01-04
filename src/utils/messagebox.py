from tkinter import messagebox


def confirm_action(message):
    return messagebox.askyesno(
        title="Confirmation",
        message=message
    )


def show_error(message):
    messagebox.showerror(
        title="Error",
        message=message
    )


def show_info(message):
    messagebox.showinfo(
        title="Information",
        message=message
    )
