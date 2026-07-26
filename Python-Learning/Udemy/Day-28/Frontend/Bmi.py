import tkinter as tk

class BmiWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator")
        self.root.geometry("300x200")

        #Frame for the height and weight
        self.frame = tk.Frame(self.root)
        self.frame.pack(expand=True, fill="both")
        
        #Label for the height
        self.height_label = tk.Label(self.frame, text="Height (cm)")
        self.height_label.grid(row=0, column=0, padx=2, pady=2)

        #Entry for the height
        self.height_entry = tk.Entry(self.frame)
        self.height_entry.grid(row=0, column=1, padx=2, pady=2)
        
        #Label for the weight
        self.weight_label = tk.Label(self.frame, text="Weight (kg)")
        self.weight_label.grid(row=1, column=0, padx=2, pady=2)

        #Entry for the weight
        self.weight_entry = tk.Entry(self.frame)
        self.weight_entry.grid(row=1, column=1, padx=2, pady=2)

        #Button for the calculate
        self.calculate_button = tk.Button(self.frame, text="Calculate", command=self.calculate)
        self.calculate_button.grid(row=2, column=0, columnspan=2, padx=2, pady=2)

        #Label for the result
        self.result_label = tk.Label(self.frame, text="")
    
    def calculate(self):
        height = float(self.height_entry.get())
        weight = float(self.weight_entry.get())
        bmi = weight / (height ** 2)
        print(f"BMI: {bmi}")
        self.result_label.config(text=f"BMI: {bmi}")
        self.result_label.grid(row=3, column=0, columnspan=2, padx=2, pady=2)