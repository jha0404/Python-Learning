import tkinter as tk
from tkinter import ttk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Learning")
        self.root.geometry("300x200")

        self.label = ttk.Label(self.root, text="Hello, Tkinter!")
        self.label.pack(pady=10)
        self.root.resizable(True, True)

        self.button = ttk.Button(self.root, text="Click me", command=self.on_click)
        self.button.pack(pady=10)

    def on_click(self):
        self.label.config(text="Button clicked!")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()