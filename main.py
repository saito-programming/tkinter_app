import tkinter as tk
from src.gui.main_window import MainWindow

def main():
    root = tk.Tk()
    root.geometry("400x300")
    app = MainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
