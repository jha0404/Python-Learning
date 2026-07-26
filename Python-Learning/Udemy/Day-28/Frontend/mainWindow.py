import tkinter as tk
from login import LoginWindow
class MainWindow:
    def __init__(self, root):
        self.root = root
        root.title("Welecom to BMI Calculator")
        root.geometry("300x200")

        #Create a frame for the buttons
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(side="top", fill="x")

        #Create Button for login and register
        self.login_button = tk.Button(self.button_frame, text="Login", command=self.login)
        self.login_button.pack(side="right", padx=2)
        self.register_button = tk.Button(self.button_frame, text="Register", command=self.register)
        self.register_button.pack(side="right", padx=2)

        #Create a frame for the label
        self.label_frame = tk.Frame(root)
        self.label_frame.pack(expand=True, fill="both")

        self.label = tk.Label(self.label_frame, text="Welcome to BMI Calculator")
        self.label.pack(expand=True, fill="both")
    
    def login(self):
        if hasattr(self, 'login_window') and self.login_window.winfo_exists():
            self.login_window.lift()
            return
        print("Login button clicked")
        login = LoginWindow(self.root)
        self.login_window = login.root
        #print(type(self.login_window))
        #print(type(login))
    def register(self):
        print("Register button clicked")


