import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

# 🔥 Fix LaTeX rendering
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class BasicMathGenerator:
    def __init__(self, num_samples=1000, save_dir="basic_math"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- BASIC NUMBERS ----------

    def rand_int(self, a=1, b=100):
        return random.randint(a, b)

    # ---------- ARITHMETIC ----------

    def addition(self):
        a, b = self.rand_int(), self.rand_int()
        return f"{a} + {b}"

    def subtraction(self):
        a, b = self.rand_int(), self.rand_int()
        return f"{a} - {b}"

    def multiplication(self):
        a, b = self.rand_int(1, 20), self.rand_int(1, 20)
        return f"{a} \\times {b}"

    def division(self):
        b = self.rand_int(1, 20)
        a = b * self.rand_int(1, 20)
        return f"{a} \\div {b}"

    # ---------- FRACTIONS ----------

    def fraction_add(self):
        a, b = self.rand_int(1, 10), self.rand_int(1, 10)
        c, d = self.rand_int(1, 10), self.rand_int(1, 10)
        return f"\\frac{{{a}}}{{{b}}} + \\frac{{{c}}}{{{d}}}"

    def fraction_mul(self):
        a, b = self.rand_int(1, 10), self.rand_int(1, 10)
        c, d = self.rand_int(1, 10), self.rand_int(1, 10)
        return f"\\frac{{{a}}}{{{b}}} \\times \\frac{{{c}}}{{{d}}}"

    # ---------- RATIO ----------

    def ratio(self):
        a, b = self.rand_int(1, 20), self.rand_int(1, 20)
        return f"{a}:{b}"

    def proportion(self):
        a, b = self.rand_int(1, 10), self.rand_int(1, 10)
        c, d = self.rand_int(1, 10), self.rand_int(1, 10)
        return f"\\frac{{{a}}}{{{b}}} = \\frac{{{c}}}{{{d}}}"

    # ---------- PERCENTAGE ----------

    def percentage(self):
        a = self.rand_int(1, 100)
        b = self.rand_int(1, 200)
        return f"{a}\\% \\text{{ of }} {b}"

    def percentage_increase(self):
        a = self.rand_int(50, 200)
        b = self.rand_int(1, 50)
        return f"{a} + {b}\\%"

    # ---------- POWERS ----------

    def square(self):
        a = self.rand_int(1, 20)
        return f"{a}^2"

    def cube(self):
        a = self.rand_int(1, 10)
        return f"{a}^3"

    # ---------- ROOT ----------

    def square_root(self):
        a = self.rand_int(1, 20)
        return f"\\sqrt{{{a}}}"

    # ---------- WORD STYLE ----------

    def simple_expression(self):
        a, b = self.rand_int(), self.rand_int()
        return f"{a} + {b} \\times 2"

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.addition,
            self.subtraction,
            self.multiplication,
            self.division,
            self.fraction_add,
            self.fraction_mul,
            self.ratio,
            self.proportion,
            self.percentage,
            self.percentage_increase,
            self.square,
            self.cube,
            self.square_root,
            self.simple_expression
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER ----------

    def render_image(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.text(0.5, 0.5, f"${latex}$",
                    fontsize=18,
                    ha='center', va='center')
            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=120)
            plt.close(fig)  # 🔥 IMPORTANT

            return True

        except Exception:
            print("[ERROR]", latex)
            return False

    # ---------- MAIN ----------

    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            expr = self.generate_expression()
            img_path = os.path.join(self.image_dir, f"{i}.png")

            success = self.render_image(expr, img_path)

            if not success:
                continue

            data.append({
                "id": i,
                "expression": expr,
                "image": f"images/{i}.png"
            })

        with open(os.path.join(self.save_dir, "basic_math.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Basic Math dataset generated successfully!")