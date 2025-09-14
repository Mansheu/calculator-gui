class Calculator:
    def __init__(self):
        self.current_input = ""
        self.result = None

    def press(self, key):
        if key in "0123456789":
            self.current_input += key
        elif key in "+-×÷":
            if self.current_input:
                self.result = self.current_input
                self.current_input = ""
            self.current_input += key
        elif key == ".":
            if "." not in self.current_input.split()[-1]:
                self.current_input += key
        elif key == "=":
            self.calculate()

    def calculate(self):
        if self.current_input:
            try:
                expression = self.current_input.replace("×", "*").replace("÷", "/")
                self.result = str(eval(expression))
                self.current_input = self.result
            except Exception:
                self.result = "Error"
                self.current_input = ""

    def clear(self):
        self.current_input = ""
        self.result = None

    def get_display(self):
        return self.current_input if self.current_input else str(self.result) if self.result is not None else "0"