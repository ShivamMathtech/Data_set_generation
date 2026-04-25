import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

# Safe LaTeX rendering
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class SequenceSeriesGenerator:
    def __init__(self, num_samples=1000, save_dir="sequence_series"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def rand_int(self, a=1, b=10):
        return random.randint(a, b)

    def rand_n(self):
        return random.randint(5, 20)

    # ---------- AP ----------

    def arithmetic_sequence(self):
        a = self.rand_int()
        d = self.rand_int()

        return {
            "latex": f"a_n = {a} + (n-1){d}",
            "type": "AP"
        }

    def arithmetic_sum(self):
        n = self.rand_n()
        a = self.rand_int()
        d = self.rand_int()

        return {
            "latex": f"S_n = \\frac{{{n}}}{{2}} (2\\cdot{a} + ({n}-1){d})",
            "type": "AP_sum"
        }

    # ---------- GP ----------

    def geometric_sequence(self):
        a = self.rand_int()
        r = self.rand_int(1, 5)

        return {
            "latex": f"a_n = {a} \\cdot {r}^{{n-1}}",
            "type": "GP"
        }

    def geometric_sum(self):
        n = self.rand_n()
        a = self.rand_int()
        r = self.rand_int(2, 5)

        return {
            "latex": f"S_n = {a}\\frac{{1 - {r}^{n}}}{{1 - {r}}}",
            "type": "GP_sum"
        }

    # ---------- SUMMATION ----------

    def summation(self):
        n = self.rand_n()

        return {
            "latex": f"\\sum_{{i=1}}^{{{n}}} i",
            "type": "summation"
        }

    def summation_square(self):
        n = self.rand_n()

        return {
            "latex": f"\\sum_{{i=1}}^{{{n}}} i^2",
            "type": "summation_square"
        }

    # ---------- RECURSIVE ----------

    def recursive_sequence(self):
        return {
            "latex": "a_n = a_{n-1} + 2",
            "type": "recursive"
        }

    # ---------- SERIES ----------

    def infinite_series(self):
        return {
            "latex": "\\sum_{n=0}^{\\infty} \\frac{1}{2^n}",
            "type": "infinite_series"
        }

    def taylor_like(self):
        return {
            "latex": "\\sum_{n=0}^{\\infty} \\frac{x^n}{n!}",
            "type": "taylor_series"
        }

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.arithmetic_sequence,
            self.arithmetic_sum,
            self.geometric_sequence,
            self.geometric_sum,
            self.summation,
            self.summation_square,
            self.recursive_sequence,
            self.infinite_series,
            self.taylor_like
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
            plt.close(fig)  # 🔥 important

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

            success = self.render_image(expr["latex"], img_path)

            if not success:
                continue

            data.append({
                "id": i,
                "latex": expr["latex"],
                "type": expr["type"],
                "image": f"images/{i}.png"
            })

        with open(os.path.join(self.save_dir, "sequence_series.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Sequence & Series dataset generated successfully!")