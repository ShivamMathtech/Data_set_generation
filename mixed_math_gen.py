import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams['mathtext.fontset'] = 'cm'


class MixedMathGenerator:
    def __init__(self, num_samples=1000, save_dir="mixed_math"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def r(self, a=1, b=10):
        return random.randint(a, b)

    def var(self):
        return random.choice(["x", "y"])

    # ---------- BASIC BUILDING BLOCKS ----------

    def polynomial(self):
        a, b, c = self.r(), self.r(), self.r()
        x = self.var()
        return f"{a}{x}^2 + {b}{x} + {c}"

    def trig(self):
        x = self.var()
        return random.choice([
            f"\\sin({x})",
            f"\\cos({x})",
            f"\\tan({x})"
        ])

    def exponential(self):
        x = self.var()
        return random.choice([
            f"e^{{{x}}}",
            f"2^{{{x}}}"
        ])

    def logarithm(self):
        x = self.var()
        return f"\\ln({x})"

    def fraction(self):
        num = self.polynomial()
        den = self.polynomial()
        return f"\\frac{{{num}}}{{{den}}}"

    # ---------- MIXED EXPRESSIONS ----------

    def algebra_trig(self):
        return f"{self.polynomial()} + {self.trig()}"

    def trig_fraction(self):
        return f"\\frac{{{self.trig()}}}{{{self.polynomial()}}}"

    def calculus_derivative(self):
        expr = random.choice([
            self.polynomial(),
            self.trig(),
            self.exponential(),
            self.fraction()
        ])
        x = self.var()
        return f"\\frac{{d}}{{d{x}}}\\left({expr}\\right)"

    def calculus_integral(self):
        expr = random.choice([
            self.polynomial(),
            self.trig(),
            self.exponential()
        ])
        return f"\\int {expr} \\, dx"

    def number_theory_mix(self):
        a, b = self.r(), self.r()
        m = self.r(2, 20)
        return f"({a} + {b}) \\mod {m}"

    def sequence_mix(self):
        a = self.r()
        d = self.r()
        return f"a_n = {a} + (n-1){d}"

    def geometry_mix(self):
        r = self.r()
        return f"\\pi {r}^2 + {self.polynomial()}"

    # ---------- COMPLEX MIX ----------

    def full_mixed(self):
        parts = [
            self.polynomial(),
            self.trig(),
            self.exponential(),
            self.logarithm()
        ]
        return " + ".join(random.sample(parts, 2))

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.algebra_trig,
            self.trig_fraction,
            self.calculus_derivative,
            self.calculus_integral,
            self.number_theory_mix,
            self.sequence_mix,
            self.geometry_mix,
            self.full_mixed
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER ----------

    def render(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))

            ax.text(0.5, 0.5, f"${latex}$",
                    fontsize=16,
                    ha='center', va='center')

            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=120)
            plt.close(fig)

            return True

        except Exception:
            print("[ERROR]", latex)
            return False

    # ---------- MAIN ----------

    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            latex = self.generate_expression()
            img_path = os.path.join(self.image_dir, f"{i}.png")

            if not self.render(latex, img_path):
                continue

            data.append({
                "id": i,
                "latex": latex,
                "image": f"images/{i}.png",
                "type": "mixed"
            })

        with open(os.path.join(self.save_dir, "mixed_math.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Mixed math dataset generated!")