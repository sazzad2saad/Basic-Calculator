import customtkinter as ctk
import math

# Set appearance and theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


button_values = [ 
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"


class CalculatorApp(ctk.CTk):
    # initialize the calculator application
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)

        # Variables
        self.A = "0"
        self.operator = None
        self.B = None
        self.waiting_for_B = False

        # Display label
        self.display = ctk.CTkLabel(self,
                                    text="0",
                                    font=("Arial", 45),
                                    fg_color=color_black,
                                    text_color=color_white,
                                    anchor="e",
                                    justify="right",
                                    height=80)
        self.display.grid(row=0, column=0, columnspan=4, padx=5, pady=(5,10), sticky="we")

        # Buttons
        for r, row in enumerate(button_values):
            for c, value in enumerate(row):
                btn = ctk.CTkButton(self,
                                    text=value,
                                    font=("Arial", 30),
                                    corner_radius=15,
                                    width=80,
                                    height=60,
                                    command=lambda val=value: self.on_button_click(val))
                
                # colors
                if value in top_symbols:
                    btn.configure(fg_color=color_light_gray, text_color=color_black,
                                  hover_color=color_dark_gray)
                elif value in right_symbols:
                    btn.configure(fg_color=color_orange, text_color=color_white,
                                  hover_color="#e08900")
                else:
                    btn.configure(fg_color=color_dark_gray, text_color=color_white,
                                  hover_color="#6b6b6b")

                btn.grid(row=r+1, column=c, padx=5, pady=5)

    # helper functions
    def clear_all(self):
        self.A = "0"
        self.B = None
        self.operator = None
        self.display.config(text="0")

    def remove_zero_decimal(self, number):
        number = float(number)    
        number = round(number, 3)
        if number.is_integer():
            return str(int(number))
        return str(number)

    def calculate(self):
        if self.A is not None and self.operator is not None:
            try:
                self.B = self.display.cget("text")

                if self.operator == "+":
                    result = float(self.A) + float(self.B)

                elif self.operator == "-":
                    result = float(self.A) - float(self.B)

                elif self.operator == "×":
                    result = float(self.A) * float(self.B)

                elif self.operator == "÷":
                    if float(self.B) == 0:
                        self.clear_all()
                        self.display.configure(text="Error")
                        return
                    result = float(self.A) / float(self.B)

                self.display.configure(text=self.remove_zero_decimal(result))
                self.A = None
                self.B = None
                self.operator = None
                self.waiting_for_B = False
            
            except:
                self.clear_all()
                self.display.configure(text="Error")

    def on_button_click(self, value):
        if value in top_symbols:
            if value == "AC":
                self.clear_all()

            elif value == "+/-":
                result = float(self.display.cget("text")) * -1
                self.display.configure(text=self.remove_zero_decimal(result))

            elif value == "%":
                result = float(self.display.cget("text")) / 100
                self.display.configure(text=self.remove_zero_decimal(result))

        elif value in right_symbols:
            if value == "=":
                self.calculate()
            
            elif value in ["+", "-", "×", "÷"]:
                if self.waiting_for_B:
                    self.operator = value
                    return
                if self.operator is None:
                    self.A = self.display.cget("text")
                    self.operator = value

                self.waiting_for_B = True
            
        elif value == "√":
            try:
                result = math.sqrt(float(self.display.cget("text")))
                self.display.configure(text=self.remove_zero_decimal(result))
            except ValueError:
                self.display.configure(text="Error")

        else:
            if self.waiting_for_B:
                self.display.configure(text=value if value != "." else "0.")
                self.waiting_for_B = False
            
            else:
                if value == ".":
                    if value not in self.display.cget("text"):
                        self.display.configure(text=self.display.cget("text") + value)

                elif value in "0123456789":
                    if self.display.cget("text") == "0":
                        self.display.configure(text=value)

                    else:
                        self.display.configure(text=self.display.cget("text") + value)





if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()