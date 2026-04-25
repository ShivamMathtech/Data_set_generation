import os
import json
import random
from tqdm import tqdm
import matplotlib.pyplot as plt

# ----------------------------
# CONFIG
# ----------------------------
NUM_SAMPLES = 1000
BASE_DIR = "multivar_calculus"
IMG_DIR = os.path.join(BASE_DIR, "images")
JSON_PATH = os.path.join(BASE_DIR, "multivar.json")

plt.rcParams["text.usetex"] = False  # 🔥 IMPORTANT


# ----------------------------
# GENERATOR
# ----------------------------
class MultiVarGenerator:

    def coef(self, a):
        return "" if a == 1 else str(a)

    def poly2(self):
        a, b, c = [random.randint(1, 5) for _ in range(3)]
        return f"{self.coef(a)}x^2 + {self.coef(b)}y^2 + {c}"

    def poly3(self):
        a, b, c = [random.randint(1, 5) for _ in range(3)]
        return f"{self.coef(a)}x^2 + {self.coef(b)}y^2 + {self.coef(c)}z^2"

    # ----------------------------
    # RANDOM PROBLEMS
    # ----------------------------

    def partial_dx(self):
        f = random.choice([self.poly2(), "xy", "\\sin(xy)", "e^{xy}"])
        return f"\\frac{{\\partial}}{{\\partial x}}\\left({f}\\right)"

    def partial_dy(self):
        f = random.choice([self.poly2(), "xy", "\\cos(xy)", "e^{x+y}"])
        return f"\\frac{{\\partial}}{{\\partial y}}\\left({f}\\right)"

    def gradient(self):
        return f"\\nabla ({self.poly2()})"

    def divergence(self):
        return "\\nabla \\cdot (x^2 \\hat{i} + y^2 \\hat{j})"

    def curl(self):
        return "\\nabla \\times (x^2 \\hat{i} + y^2 \\hat{j})"

    # ----------------------------
    # DOUBLE INTEGRALS
    # ----------------------------

    def double_integral_rect(self):
        return f"\\iint_{{0 \\le x \\le 2,\\ 0 \\le y \\le 3}} ({self.poly2()}) \\, dx \\, dy"

    def double_integral_var(self):
        return "\\int_{0}^{1} \\int_{0}^{x} (x + y) \\, dy \\, dx"

    def double_integral_trig(self):
        return "\\int_{0}^{\\pi} \\int_{0}^{\\pi} \\sin(xy) \\, dx \\, dy"

    # ----------------------------
    # TRIPLE INTEGRALS
    # ----------------------------

    def triple_integral_cube(self):
        return f"\\iiint_{{0 \\le x,y,z \\le 1}} ({self.poly3()}) \\, dx \\, dy \\, dz"

    def triple_integral_simplex(self):
        return "\\int_{0}^{1} \\int_{0}^{1-x} \\int_{0}^{1-x-y} (x+y+z) \\, dz \\, dy \\, dx"

    def triple_integral_exp(self):
        return "\\int_{0}^{1} \\int_{0}^{1} \\int_{0}^{1} e^{x+y+z} \\, dx \\, dy \\, dz"

    # ----------------------------
    # EQUATIONS
    # ----------------------------

    def plane(self):
        return "2x + 3y + z = 6"

    def sphere(self):
        return "x^2 + y^2 + z^2 = 9"

    def surface(self):
        return "z = x^2 + y^2"

    def level_curve(self):
        return "x^2 + y^2 = 4"

    # ----------------------------
    # MAIN RANDOM SELECTOR
    # ----------------------------

    def generate(self, idx):
        funcs = [
            self.partial_dx,
            self.partial_dy,
            self.gradient,
            self.divergence,
            self.curl,
            self.double_integral_rect,
            self.double_integral_var,
            self.double_integral_trig,
            self.triple_integral_cube,
            self.triple_integral_simplex,
            self.triple_integral_exp,
            self.plane,
            self.sphere,
            self.surface,
            self.level_curve
        ]

        fn = random.choice(funcs)

        return {
            "id": idx,
            "type": fn.__name__,
            "question": fn()
        }


# ----------------------------
# RENDER FUNCTION
# ----------------------------
def render(expr, path):
    try:
        fig = plt.figure(figsize=(4, 2))

        plt.text(
            0.5, 0.5,
            f"${expr}$",
            ha="center",
            va="center",
            fontsize=16
        )

        plt.axis("off")
        plt.savefig(path, dpi=110, bbox_inches="tight")
        plt.close(fig)

        return True

    except Exception as e:
        print("[ERROR]", expr)
        plt.close("all")
        return False


# ----------------------------
# MAIN
# ----------------------------
def main():
    os.makedirs(IMG_DIR, exist_ok=True)

    gen = MultiVarGenerator()
    data = []

    for i in tqdm(range(NUM_SAMPLES)):
        sample = gen.generate(i)
        img_path = os.path.join(IMG_DIR, f"{i}.png")

        ok = render(sample["question"], img_path)

        if ok:
            data.append({
                "id": i,
                "type": sample["type"],
                "question": sample["question"],
                "image": f"images/{i}.png"
            })

    with open(JSON_PATH, "w") as f:
        json.dump(data, f, indent=2)

    print("\n✅ DONE")
    print("Saved in:", BASE_DIR)
    print("Valid samples:", len(data))


# ----------------------------
if __name__ == "__main__":
    main()