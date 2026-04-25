import random
import json
import os


class MathLanguageGenerator:
    def __init__(self, num_samples=1000, save_dir="math_language"):
        self.num_samples = num_samples
        self.save_dir = save_dir

        os.makedirs(save_dir, exist_ok=True)

    # ---------- BASIC SYMBOLS ----------

    def rand_int(self):
        return random.randint(1, 50)

    def rand_var(self):
        return random.choice(['x', 'y', 'z'])

    # ---------- EXPRESSIONS ----------

    def addition(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"{a} + {b}",
            "text": f"{a} plus {b}",
            "type": "addition"
        }

    def multiplication(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"{a} \\times {b}",
            "text": f"{a} multiplied by {b}",
            "type": "multiplication"
        }

    def power(self):
        a = self.rand_int()
        return {
            "latex": f"{a}^2",
            "text": f"{a} squared",
            "type": "power"
        }

    def fraction(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"\\frac{{{a}}}{{{b}}}",
            "text": f"{a} divided by {b}",
            "type": "fraction"
        }

    def linear_expr(self):
        a, b = self.rand_int(), self.rand_int()
        x = self.rand_var()
        return {
            "latex": f"{a}{x} + {b}",
            "text": f"{a} {x} plus {b}",
            "type": "linear_expression"
        }

    def equation(self):
        a, b = self.rand_int(), self.rand_int()
        x = self.rand_var()
        return {
            "latex": f"{a}{x} = {b}",
            "text": f"{a} {x} equals {b}",
            "type": "equation"
        }

    def derivative(self):
        x = self.rand_var()
        return {
            "latex": f"\\frac{{d}}{{d{x}}}({x}^2)",
            "text": f"derivative of {x} squared",
            "type": "derivative"
        }

    def integral(self):
        x = self.rand_var()
        return {
            "latex": f"\\int {x}^2 \\, d{x}",
            "text": f"integral of {x} squared",
            "type": "integral"
        }

    # ---------- TOKENIZER ----------

    def tokenize(self, latex):
        tokens = []
        current = ""

        for char in latex:
            if char.isalnum():
                current += char
            else:
                if current:
                    tokens.append(current)
                    current = ""
                if char.strip():
                    tokens.append(char)

        if current:
            tokens.append(current)

        return tokens

    # ---------- STRUCTURED FORM ----------

    def structure(self, expr):
        return {
            "type": expr["type"],
            "symbols": self.tokenize(expr["latex"])
        }

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.addition,
            self.multiplication,
            self.power,
            self.fraction,
            self.linear_expr,
            self.equation,
            self.derivative,
            self.integral
        ]
        return random.choice(funcs)()

    # ---------- MAIN ----------

    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            expr = self.generate_expression()

            tokens = self.tokenize(expr["latex"])
            struct = self.structure(expr)

            data.append({
                "id": i,
                "latex": expr["latex"],
                "text": expr["text"],
                "tokens": tokens,
                "structure": struct,
                "type": expr["type"]
            })

        with open(os.path.join(self.save_dir, "math_language.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Math Language dataset generated successfully!")