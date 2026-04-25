import os
import json
import random
from tqdm import tqdm
import matplotlib.pyplot as plt

# ----------------------------
# CONFIG
# ----------------------------
NUM_SAMPLES = 1000
BASE_DIR = "vector_calculus"
IMG_DIR = os.path.join(BASE_DIR, "images")
JSON_PATH = os.path.join(BASE_DIR, "vector_calculus.json")

plt.rcParams["text.usetex"] = False  # IMPORTANT


# ----------------------------
# GENERATOR
# ----------------------------
class VectorCalculusGenerator:

    def coef(self, a):
        return "" if a == 1 else str(a)

    # ----------------------------
    # SCALAR FIELDS
    # ----------------------------

    def scalar_field(self):
        a, b, c = [random.randint(1, 5) for _ in range(3)]
        return f"{self.coef(a)}x^2 + {self.coef(b)}y^2 + {self.coef(c)}z^2"

    def scalar_mixed(self):
        return f"x^2 + y^2 + z^2 + xy + yz + zx"

    # ----------------------------
    # VECTOR FIELDS
    # ----------------------------

    def vector_field(self):
        return "x^2 \\hat{i} + y^2 \\hat{j} + z^2 \\hat{k}"

    def vector_field_mixed(self):
        return "xy \\hat{i} + yz \\hat{j} + zx \\hat{k}"

    # ----------------------------
    # OPERATIONS
    # ----------------------------

    def gradient(self):
        f = random.choice([self.scalar_field(), self.scalar_mixed()])
        return f"\\nabla ({f})"

    def divergence(self):
        F = random.choice([self.vector_field(), self.vector_field_mixed()])
        return f"\\nabla \\cdot ({F})"

    def curl(self):
        F = random.choice([self.vector_field(), self.vector_field_mixed()])
        return f"\\nabla \\times ({F})"

    def laplacian(self):
        f = self.scalar_field()
        return f"\\nabla^2 ({f})"

    # ----------------------------
    # LINE INTEGRALS
    # ----------------------------

    def line_integral_scalar(self):
        return "\\int_C (x^2 + y^2) \\, ds"

    def line_integral_vector(self):
        return "\\int_C (x \\hat{i} + y \\hat{j}) \\cdot d\\mathbf{r}"

    # ----------------------------
    # SURFACE INTEGRALS
    # ----------------------------

    def surface_integral_scalar(self):
        return "\\iint_S (x^2 + y^2 + z^2) \\, dS"

    def surface_integral_vector(self):
        return "\\iint_S (x \\hat{i} + y \\hat{j} + z \\hat{k}) \\cdot d\\mathbf{S}"

    # ----------------------------
    # FLUX / THEOREMS
    # ----------------------------

    def flux(self):
        return "\\iint_S \\mathbf{F} \\cdot \\hat{n} \\, dS"

    def greens_theorem(self):
        return "\\oint_C (P \\, dx + Q \\, dy)"

    def stokes_theorem(self):
        return "\\oint_C \\mathbf{F} \\cdot d\\mathbf{r} = \\iint_S (\\nabla \\times \\mathbf{F}) \\cdot d\\mathbf{S}"

    def gauss_theorem(self):
        return "\\iiint_V (\\nabla \\cdot \\mathbf{F}) \\, dV = \\iint_S \\mathbf{F} \\cdot d\\mathbf{S}"

    # ----------------------------
    # RANDOM SELECTOR
    # ----------------------------

    def generate(self, idx):
        funcs = [
            self.gradient,
            self.divergence,
            self.curl,
            self.laplacian,
            self.line_integral_scalar,
            self.line_integral_vector,
            self.surface_integral_scalar,
            self.surface_integral_vector,
            self.flux,
            self.greens_theorem,
            self.stokes_theorem,
            self.gauss_theorem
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

    gen = VectorCalculusGenerator()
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