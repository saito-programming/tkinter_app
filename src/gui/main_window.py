import tkinter as tk
import tkinter.messagebox

class MainWindow:
    def __init__(self, master):
        self.master = master
        master.title("My Tkinter App")

        self.label = tk.Label(master, text="Hello, Tkinter!")
        self.label.pack()

        self.greet_button = tk.Button(master, text="おはようございます", command=self.greet)
        self.greet_button.pack()

        self.close_button = tk.Button(master, text="Close", command=master.quit)
        self.close_button.pack()

    def greet(self):
        tkinter.messagebox.showinfo("Greeting", "おはようございます")
