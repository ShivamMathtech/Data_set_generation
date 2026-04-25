import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib
import numpy as np

# Safe LaTeX rendering
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class TrigonometryGenerator:
    def __init__(self, num_samples=1000, save_dir="trigonometry"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def rand_int(self, a=1, b=5):
        return random.randint(a, b)

    # ---------- BASIC TRIG ----------

    def basic_trig(self):
        funcs = ["\\sin(x)", "\\cos(x)", "\\tan(x)"]
        return {
            "latex": random.choice(funcs),
            "type": "basic"
        }

    # ---------- IDENTITIES ----------

    def trig_identity(self):
        identities = [
            "\\sin^2(x) + \\cos^2(x) = 1",
            "1 + \\tan^2(x) = \\sec^2(x)",
            "1 + \\cot^2(x) = \\csc^2(x)"
        ]
        return {
            "latex": random.choice(identities),
            "type": "identity"
        }

    # ---------- INVERSE TRIG ----------

    def inverse_trig(self):
        funcs = [
            "\\sin^{-1}(x)",
            "\\cos^{-1}(x)",
            "\\tan^{-1}(x)"
        ]
        return {
            "latex": random.choice(funcs),
            "type": "inverse"
        }

    # ---------- DOMAIN ----------

    def domain(self):
        funcs = [
            "\\text{Domain of } \\tan(x)",
            "\\text{Domain of } \\sec(x)",
            "\\text{Domain of } \\ln(x)"
        ]
        return {
            "latex": random.choice(funcs),
            "type": "domain"
        }

    # ---------- RANGE ----------

    def range_func(self):
        funcs = [
            "\\text{Range of } \\sin(x)",
            "\\text{Range of } \\cos(x)",
            "\\text{Range of } \\tan^{-1}(x)"
        ]
        return {
            "latex": random.choice(funcs),
            "type": "range"
        }

    # ---------- FUNCTION DEFINITION ----------

    def function_def(self):
        a = self.rand_int()
        b = self.rand_int()

        funcs = [
            f"f(x) = {a}\\sin({b}x)",
            f"f(x) = {a}\\cos({b}x)",
            f"f(x) = {a}\\tan({b}x)"
        ]

        return {
            "latex": random.choice(funcs),
            "type": "function"
        }

    # ---------- TRANSFORMATIONS ----------

    def transformation(self):
        a = self.rand_int()
        b = self.rand_int()
        c = self.rand_int()

        return {
            "latex": f"{a}\\sin({b}x + {c})",
            "type": "transformation"
        }

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.basic_trig,
            self.trig_identity,
            self.inverse_trig,
            self.domain,
            self.range_func,
            self.function_def,
            self.transformation
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER (FORMULA) ----------

    def render_formula(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))

            ax.text(0.5, 0.5, f"${latex}$",
                    fontsize=18,
                    ha='center', va='center')

            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=120)
            plt.close(fig)

            return True

        except Exception:
            print("[ERROR]", latex)
            return False

    # ---------- GRAPH RENDER ----------

    def render_graph(self, latex, path):
        try:
            x = np.linspace(-2*np.pi, 2*np.pi, 200)

            fig, ax = plt.subplots()

            if "sin" in latex:
                y = np.sin(x)
            elif "cos" in latex:
                y = np.cos(x)
            elif "tan" in latex:
                y = np.tan(x)
                y = np.clip(y, -10, 10)
            else:
                return self.render_formula(latex, path)

            ax.plot(x, y)
            ax.set_title(latex)

            plt.savefig(path)
            plt.close(fig)

            return True

        except Exception:
            print("[ERROR GRAPH]", latex)
            return False

    # ---------- MAIN ----------

    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            expr = self.generate_expression()
            img_path = os.path.join(self.image_dir, f"{i}.png")

            # choose graph or formula
            if expr["type"] in ["basic", "function", "transformation"]:
                success = self.render_graph(expr["latex"], img_path)
            else:
                success = self.render_formula(expr["latex"], img_path)

            if not success:
                continue

            data.append({
                "id": i,
                "latex": expr["latex"],
                "type": expr["type"],
                "image": f"images/{i}.png"
            })

        with open(os.path.join(self.save_dir, "trigonometry.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Trigonometry dataset generated successfully!")