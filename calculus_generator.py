import random

class CalculusGenerator:
    def __init__(self):
        self.var = "x"

    # ----------------------------
    # HELPERS (CLEAN LATEX)
    # ----------------------------

    def clean_coef(self, a):
        if a == 1:
            return ""
        return str(a)

    def poly(self):
        a, b, c = [random.randint(1, 5) for _ in range(3)]

        A = f"{self.clean_coef(a)}{self.var}^2"
        B = f"{self.clean_coef(b)}{self.var}"
        C = f"{c}"

        return f"{A} + {B} + {C}"

    def simple_poly(self):
        a, b = random.randint(1, 9), random.randint(1, 9)
        A = f"{self.clean_coef(a)}{self.var}"
        B = f"{b}"
        return f"{A} + {B}"

    def trig(self):
        return random.choice([
            f"\\sin({self.var})",
            f"\\cos({self.var})",
            f"\\tan({self.var})"
        ])

    def exp_log(self):
        return random.choice([
            f"e^{{{self.var}}}",
            f"\\ln({self.var})"
        ])

    def composite(self):
        inner = self.simple_poly()
        outer = random.choice(["\\sin", "\\cos", "\\ln"])
        return f"{outer}({inner})"

    def poly_plus_trig(self):
        return f"{self.poly()} + {random.randint(1,5)}\\cdot {self.trig()}"

    # ----------------------------
    # SAFE GENERATORS
    # ----------------------------

    def derivative(self):
        f = random.choice([
            self.poly(),
            self.trig(),
            self.exp_log(),
            f"{self.var}^{random.randint(2,5)}"
        ])
        return f"\\frac{{d}}{{d{self.var}}}\\left({f}\\right)"

    def second_derivative(self):
        return f"\\frac{{d^2}}{{d{self.var}^2}}\\left({self.poly()}\\right)"

    def product_rule(self):
        return f"\\frac{{d}}{{d{self.var}}}\\left({self.poly()} \\cdot {self.trig()}\\right)"

    def quotient_rule(self):
        num = self.poly()
        den = self.simple_poly()
        return f"\\frac{{d}}{{d{self.var}}}\\left(\\frac{{{num}}}{{{den}}}\\right)"

    def chain_rule(self):
        return f"\\frac{{d}}{{d{self.var}}}\\left({self.composite()}\\right)"

    def mixed_derivative(self):
        return f"\\frac{{d}}{{d{self.var}}}\\left({self.poly_plus_trig()}\\right)"

    def integral(self):
        f = random.choice([
            self.poly(),
            self.trig(),
            self.exp_log()
        ])
        return f"\\int \\left({f}\\right) \\, d{self.var}"

    def definite_integral(self):
        a = random.randint(0, 3)
        b = random.randint(4, 7)
        return f"\\int_{{{a}}}^{{{b}}} \\left({self.poly()}\\right) \\, d{self.var}"

    def power(self):
        n = random.randint(2, 6)
        return f"\\frac{{d}}{{d{self.var}}}\\left({self.var}^{n}\\right)"

    def log_derivative(self):
        return f"\\frac{{d}}{{d{self.var}}}\\left(\\ln({self.simple_poly()})\\right)"

    def trig_chain(self):
        a = random.randint(2, 8)
        b = random.randint(1, 6)
        return f"\\frac{{d}}{{d{self.var}}}\\left(\\sin({a}{self.var} + {b})\\right)"

    # ----------------------------
    # MAIN GENERATOR
    # ----------------------------

    def generate(self, idx):
        choice = random.choice([
            self.derivative,
            self.second_derivative,
            self.product_rule,
            self.quotient_rule,
            self.chain_rule,
            self.mixed_derivative,
            self.integral,
            self.definite_integral,
            self.power,
            self.log_derivative,
            self.trig_chain
        ])

        return {
            "id": idx,
            "type": choice.__name__,
            "question": choice()
        }