import random
import json
import os
import matplotlib.pyplot as plt

class AbstractAlgebraGenerator:
    def __init__(self, num_samples=1000, save_dir="abstract_algebra"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def rand_int(self, a=1, b=10):
        return random.randint(a, b)

    def rand_symbol(self):
        return random.choice(['a', 'b', 'c', 'x', 'y', 'g', 'h'])

    def rand_group(self):
        return random.choice([
            "\\mathbb{Z}", "\\mathbb{R}", "\\mathbb{Q}",
            "\\mathbb{Z}_n", "G", "H"
        ])

    # ---------- EXPRESSIONS ----------

    def group_operation(self):
        a = self.rand_symbol()
        b = self.rand_symbol()
        return f"{a} \\cdot {b}"

    def associativity(self):
        a, b, c = self.rand_symbol(), self.rand_symbol(), self.rand_symbol()
        return f"({a} \\cdot {b}) \\cdot {c} = {a} \\cdot ({b} \\cdot {c})"

    def identity_element(self):
        a = self.rand_symbol()
        return f"{a} \\cdot e = e \\cdot {a} = {a}"

    def inverse_element(self):
        a = self.rand_symbol()
        return f"{a} \\cdot {a}^{{-1}} = e"

    def subgroup(self):
        return "H \\leq G"

    def cyclic_group(self):
        g = self.rand_symbol()
        return f"G = \\langle {g} \\rangle"

    def lagrange_theorem(self):
        return "|H| \\mid |G|"

    def coset(self):
        g = self.rand_symbol()
        return f"{g}H = \\{{gh \\mid h \\in H\\}}"

    def ring_definition(self):
        return "(R, +, \\cdot)"

    def distributive_law(self):
        a, b, c = self.rand_symbol(), self.rand_symbol(), self.rand_symbol()
        return f"{a}({b} + {c}) = {a}{b} + {a}{c}"

    def field_definition(self):
        return "(F, +, \\cdot)"

    def homomorphism(self):
        return "\\phi(a \\cdot b) = \\phi(a) \\cdot \\phi(b)"

    def kernel(self):
        return "\\ker(\\phi) = \\{ g \\in G \\mid \\phi(g) = e \\}"

    def image(self):
        return "\\text{Im}(\\phi) = \\{ \\phi(g) \\mid g \\in G \\}"

    def isomorphism(self):
        return "G \\cong H"

    def polynomial_ring(self):
        return "R[x]"

    def ideal(self):
        return "I \\triangleleft R"

    def quotient_group(self):
        return "G / N"

    def direct_product(self):
        return "G \\times H"

    def order_element(self):
        a = self.rand_symbol()
        return f"{a}^n = e"

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.group_operation,
            self.associativity,
            self.identity_element,
            self.inverse_element,
            self.subgroup,
            self.cyclic_group,
            self.lagrange_theorem,
            self.coset,
            self.ring_definition,
            self.distributive_law,
            self.field_definition,
            self.homomorphism,
            self.kernel,
            self.image,
            self.isomorphism,
            self.polynomial_ring,
            self.ideal,
            self.quotient_group,
            self.direct_product,
            self.order_element
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER ----------

    def render_image(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.text(0.5, 0.5, f"${latex}$",
                    fontsize=16,
                    ha='center', va='center')
            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=120)
            plt.close(fig)  # 🔥 IMPORTANT (fix memory leak)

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

        with open(os.path.join(self.save_dir, "abstract_algebra.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Abstract Algebra dataset generated!")