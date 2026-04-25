import os
import json
import random
import sympy as sp
import matplotlib.pyplot as plt

# Symbol
z = sp.symbols('z')

class ComplexAnalysisGenerator:
    def __init__(self, output_dir="complex_analysis", num_samples=1000):
        self.output_dir = output_dir
        self.num_samples = num_samples
        self.samples = []

        os.makedirs(os.path.join(output_dir, "images"), exist_ok=True)

    # -----------------------------
    # SAFE RENDER FUNCTION
    # -----------------------------
    def render_latex(self, latex_str, filename):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.text(0.5, 0.5, f"${latex_str}$", ha='center', va='center')
            ax.axis('off')

            filepath = os.path.join(self.output_dir, "images", filename)
            plt.savefig(filepath, bbox_inches='tight', dpi=150)
            plt.close(fig)

            return filepath

        except Exception as e:
            print(f"[ERROR] {latex_str}")
            return None

    # -----------------------------
    # GENERATORS
    # -----------------------------

    # 1. Complex numbers
    def generate_complex_number(self):
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)

        expr = a + b * sp.I
        latex_expr = sp.latex(expr)

        return {
            "type": "complex_number",
            "expression": latex_expr
        }

    # 2. Modulus
    def generate_modulus(self):
        a = random.randint(1, 5)
        b = random.randint(1, 5)

        expr = abs(a + b * sp.I)
        latex_expr = f"\\left|{sp.latex(a + b*sp.I)}\\right|"

        return {
            "type": "modulus",
            "expression": latex_expr
        }

    # 3. Argument
    def generate_argument(self):
        a = random.randint(1, 5)
        b = random.randint(1, 5)

        expr = sp.arg(a + b * sp.I)
        latex_expr = f"\\arg({sp.latex(a + b*sp.I)})"

        return {
            "type": "argument",
            "expression": latex_expr
        }

    # 4. Euler form
    def generate_euler_form(self):
        theta = random.randint(1, 5)

        latex_expr = f"e^{{i{theta}}}"

        return {
            "type": "euler_form",
            "expression": latex_expr
        }

    # 5. Complex derivative
    def generate_derivative(self):
        f = random.choice([
            z**2,
            z**3,
            sp.exp(z),
            sp.sin(z)
        ])

        latex_expr = f"\\frac{{d}}{{dz}}\\left({sp.latex(f)}\\right)"

        return {
            "type": "derivative",
            "expression": latex_expr
        }

    # 6. Contour integral (safe form)
    def generate_contour_integral(self):
        latex_expr = "\\oint_C z^2 \\, dz"

        return {
            "type": "contour_integral",
            "expression": latex_expr
        }

    # 7. Residue theorem
    def generate_residue(self):
        latex_expr = "\\text{Res}(f, z_0)"

        return {
            "type": "residue",
            "expression": latex_expr
        }

    # 8. Laurent series
    def generate_laurent(self):
        latex_expr = "\\sum_{n=-\\infty}^{\\infty} a_n (z - z_0)^n"

        return {
            "type": "laurent_series",
            "expression": latex_expr
        }

    # -----------------------------
    # MAIN GENERATOR
    # -----------------------------
    def generate_sample(self):
        generators = [
            self.generate_complex_number,
            self.generate_modulus,
            self.generate_argument,
            self.generate_euler_form,
            self.generate_derivative,
            self.generate_contour_integral,
            self.generate_residue,
            self.generate_laurent
        ]

        gen = random.choice(generators)
        sample = gen()

        filename = f"{len(self.samples)}.png"
        img_path = self.render_latex(sample["expression"], filename)

        if img_path:
            sample["image"] = img_path
            self.samples.append(sample)

    # -----------------------------
    # RUN
    # -----------------------------
    def generate_dataset(self):
        for _ in range(self.num_samples):
            self.generate_sample()

        with open(os.path.join(self.output_dir, "complex_analysis.json"), "w") as f:
            json.dump(self.samples, f, indent=4)

        print("✅ Complex Analysis dataset generated successfully!")