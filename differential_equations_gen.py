import random
import json
import os
import matplotlib.pyplot as plt

class DifferentialEquationsGenerator:
    def __init__(self, num_samples=1000, save_dir="differential_equations"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def coeff(self):
        return random.randint(1, 9)

    def clean_term(self, coeff, var="x", power=1):
        if power == 0:
            return f"{coeff}"
        if coeff == 1:
            return f"{var}" if power == 1 else f"{var}^{power}"
        return f"{coeff}{var}" if power == 1 else f"{coeff}{var}^{power}"

    def poly(self, var="x"):
        return " + ".join([
            self.clean_term(random.randint(1, 5), var, 2),
            self.clean_term(random.randint(1, 5), var, 1),
            self.clean_term(random.randint(1, 5), var, 0),
        ])

    # ---------- EQUATIONS ----------

    def first_order(self):
        return f"\\frac{{dy}}{{dx}} + {self.coeff()}y = {self.coeff()}x"

    def separable(self):
        return f"\\frac{{dy}}{{dx}} = {self.coeff()}x y^{self.coeff()}"

    def linear(self):
        return f"\\frac{{dy}}{{dx}} + {self.coeff()}y = e^x"

    def homogeneous(self):
        return "\\frac{dy}{dx} = \\frac{x + y}{x}"

    def exact(self):
        a, b = self.coeff(), self.coeff()
        return f"({a}x + {b}y)dx + ({b}x + {a}y)dy = 0"

    def second_order(self):
        return f"\\frac{{d^2y}}{{dx^2}} + {self.coeff()}\\frac{{dy}}{{dx}} + {self.coeff()}y = 0"

    def ivp(self):
        return f"\\frac{{dy}}{{dx}} = {self.coeff()}x,\\; y(0)=1"

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.first_order,
            self.separable,
            self.linear,
            self.homogeneous,
            self.exact,
            self.second_order,
            self.ivp
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER ----------

    def render_image(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.text(0.5, 0.5, f"${latex}$", fontsize=16, ha='center', va='center')
            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=150)
            plt.close(fig)   # 🔥 VERY IMPORTANT (fix memory leak)

            return True
        except Exception as e:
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

        # save json
        with open(os.path.join(self.save_dir, "differential_equations.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Dataset + Images generated successfully!")