from tkinter import Tk, Button, StringVar, Entry, Frame
import math
from asteval import Interpreter  # Safe expression evaluator

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")
        master.configure(bg="#f5f5f5")
        master.resizable(False, False)

        # Safe evaluator for expressions
        self.asteval = Interpreter()
        self.asteval.symtable['pi'] = math.pi

        # Outer frame for rounded corners effect
        self.outer_frame = Frame(master, bg="#e6e6e6", bd=2, relief="groove")
        self.outer_frame.grid(row=0, column=0, padx=8, pady=8)

        self.result_var = StringVar()
        self.entry = Entry(self.outer_frame, textvariable=self.result_var, width=16, font=('Arial', 24), bd=2, insertwidth=2, bg="white", justify='right', relief="groove")
        self.entry.grid(row=0, column=0, columnspan=4, pady=(10, 0), padx=6, sticky="ew")

        self.result_var.set("0")
        self.memory = 0.0  # Memory variable
        self.create_buttons()

    def create_buttons(self):
        # Button text, row, column, color, tag
        # tag: 'gray', 'yellow', 'white', 'wide'
        self.button_defs = [
            ('mc', 1, 0, '#d3d3d3', 'gray'), ('mr', 1, 1, '#d3d3d3', 'gray'), ('m-', 1, 2, '#d3d3d3', 'gray'), ('m+', 1, 3, '#d3d3d3', 'gray'),
            ('AC', 2, 0, '#d3d3d3', 'gray'), ('√x', 2, 1, '#d3d3d3', 'gray'), ('%', 2, 2, '#d3d3d3', 'gray'), ('÷', 2, 3, '#ffd700', 'yellow'),
            ('7', 3, 0, '#f5f5f5', 'white'), ('8', 3, 1, '#f5f5f5', 'white'), ('9', 3, 2, '#f5f5f5', 'white'), ('×', 3, 3, '#ffd700', 'yellow'),
            ('4', 4, 0, '#f5f5f5', 'white'), ('5', 4, 1, '#f5f5f5', 'white'), ('6', 4, 2, '#f5f5f5', 'white'), ('−', 4, 3, '#ffd700', 'yellow'),
            ('1', 5, 0, '#f5f5f5', 'white'), ('2', 5, 1, '#f5f5f5', 'white'), ('3', 5, 2, '#f5f5f5', 'white'), ('+', 5, 3, '#ffd700', 'yellow'),
            ('0', 6, 0, '#f5f5f5', 'white'), ('.', 6, 1, '#f5f5f5', 'white'), ('+/-', 6, 2, '#d3d3d3', 'gray'), ('=', 6, 3, '#ffd700', 'yellow'),
            ('π', 7, 0, '#d3d3d3', 'gray'), ('xy', 7, 1, '#d3d3d3', 'gray'), ('R2', 7, 2, '#d3d3d3', 'gray'), ('R0', 7, 3, '#d3d3d3', 'gray'),
        ]

        self.buttons = {}
        for (text, row, col, color, tag) in self.button_defs:
            btn = Button(
                self.outer_frame, text=text, padx=12, pady=12, font=('Arial', 18),
                bg=color, fg='black',
                bd=0, relief="flat",
                activebackground=color,
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            self.buttons[text] = btn

        # Make columns and rows expand
        for i in range(4):
            self.outer_frame.grid_columnconfigure(i, weight=1)
        for i in range(1, 8):
            self.outer_frame.grid_rowconfigure(i, weight=1)

        # Update the AC/CE button label whenever the display value changes
        self.result_var.trace_add('write', self.update_ac_ce_button)

    def update_ac_ce_button(self, *args):
        # If display is "0", show "AC", else show "CE"
        btn = self.buttons.get('AC')
        if btn:
            if self.result_var.get() == "0":
                btn.config(text="AC")
            else:
                btn.config(text="CE")

    def on_button_click(self, char):
        # Handle dynamic AC/CE button
        if char in ("AC", "CE"):
            if char == "AC" or self.result_var.get() == "0":
                self.result_var.set("0")
                self.memory = 0.0
            else:
                # Clear Entry (CE)
                self.result_var.set("0")
        elif char == '+/-':
            current = self.result_var.get()
            if current.startswith('-'):
                self.result_var.set(current[1:])
            else:
                self.result_var.set('-' + current)
        elif char == '√x':
            try:
                value = float(self.result_var.get())
                if value < 0:
                    self.result_var.set("Error")
                else:
                    self.result_var.set(str(value ** 0.5))
            except Exception:
                self.result_var.set("Error")
        elif char == 'π':
            current_text = self.result_var.get()
            if current_text == "0" or current_text == "Error":
                self.result_var.set(str(math.pi))
            else:
                self.result_var.set(current_text + 'π')
        elif char == 'xy':
            current_text = self.result_var.get()
            if current_text == "Error":
                current_text = ""
            # Only add '**' if current_text ends with a digit or a closing parenthesis
            if current_text and (current_text[-1].isdigit() or current_text[-1] == ')'):
                self.result_var.set(current_text + '**')
            else:
                # Optionally, show error or ignore
                pass
                current_text = ""
            self.result_var.set(current_text + 'xy')
        elif char == 'R2':
            try:
                value = float(self.result_var.get())
                self.result_var.set(str(round(value, 2)))
            except Exception:
                self.result_var.set("Error")
        elif char == 'R0':
            try:
                value = float(self.result_var.get())
                self.result_var.set(str(round(value, 0)))
            except Exception:
                self.result_var.set("Error")
        elif char == 'mc':
            self.memory = 0.0
        elif char == 'mr':
            self.result_var.set(str(self.memory))
        elif char == 'm+':
            try:
                self.memory += float(self.result_var.get())
            except Exception:
                self.result_var.set("Error")
        elif char == 'm-':
            try:
                self.memory -= float(self.result_var.get())
            except Exception:
                self.result_var.set("Error")
        else:
            current_text = self.result_var.get()
            if current_text == "0" or current_text == "Error":
                current_text = ""
            # Prevent consecutive operators
            operators = {'+', '-', '×', '÷', '**', '%'}
            if char in operators:
                if not current_text or current_text[-1] in operators:
                    # Don't add operator if last char is also an operator or empty
                    return
            # Prevent multiple decimals in a number
            if char == '.':
                parts = current_text.split()
                if parts and '.' in parts[-1]:
                    return
            self.result_var.set(current_text + char)
            if current_text == "0" or current_text == "Error":
                current_text = ""
            self.result_var.set(current_text + char)

if __name__ == "__main__":
    root = Tk()
    calculator = Calculator(root)
    root.mainloop()