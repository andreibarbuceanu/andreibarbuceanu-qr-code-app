import tkinter as tk
from ui_app import QrApp


def main():
    root = tk.Tk()
    QrApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
