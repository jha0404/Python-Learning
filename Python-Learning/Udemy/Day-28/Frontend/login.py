import tkinter as tk
from Backend.users.validation import Validation
from Bmi import BmiWindow
class LoginWindow:
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title("Login")
        self.root.geometry("300x200")

        #Frame for the username and password
        self.frame = tk.Frame(self.root)
        self.frame.pack(expand=True, fill="both")

        #Label for the username
        self.username_label = tk.Label(self.frame, text="User ID")
        self.username_label.grid(row=0, column=0, padx=2, pady=2)

        #Entry for the username
        self.username_id = tk.Entry(self.frame)
        self.username_id.grid(row=0, column=1, padx=2, pady=2)

        #Label for the password
        self.password_label = tk.Label(self.frame, text="Password")
        self.password_label.grid(row=1, column=0, padx=2, pady=2)

        #Entry for the password
        self.password_entry = tk.Entry(self.frame)
        self.password_entry.grid(row=1, column=1, padx=2, pady=2)

        #Button for the login
        self.login_button = tk.Button(self.frame, text="Login", command=self.login)
        self.login_button.grid(row=2, column=0, columnspan=2, padx=2, pady=2)
        

        #label for login message
        self.login_message = tk.Label(self.frame, text="")
    def login(self):
        print("Login button clicked")
        user_id = self.username_id.get()
        password = self.password_entry.get()
        validation = Validation()
        if validation.validate(user_id, password):
            print("Login successful")
            self.login_message.config(text="Login successful")
            self.login_message.grid(row=3, column=0, columnspan=2, padx=2, pady=2)
            bmi_window = BmiWindow(self.root)

        else:
            print("Login failed")
            self.root.destroy()
        print(f"User ID: {user_id}, Password: {password}")