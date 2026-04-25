import random
import json
import os
import matplotlib.pyplot as plt

class ProbabilityStatsGenerator:
    def __init__(self, num_samples=1000, save_dir="probability_stats"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def rand_int(self, a=1, b=10):
        return random.randint(a, b)

    def rand_prob(self):
        return round(random.uniform(0.1, 0.9), 2)

    # ---------- EXPRESSIONS ----------

    def basic_probability(self):
        return f"P(A) = {self.rand_prob()}"

    def conditional_probability(self):
        return f"P(A \\mid B) = \\frac{{P(A \\cap B)}}{{P(B)}}"

    def bayes_theorem(self):
        return "P(A \\mid B) = \\frac{P(B \\mid A) P(A)}{P(B)}"

    def expectation(self):
        return "E[X] = \\sum x P(x)"

    def variance(self):
        return "Var(X) = E[X^2] - (E[X])^2"

    def binomial(self):
        n = self.rand_int(3, 10)
        k = self.rand_int(1, n)
        return f"P(X = {k}) = \\binom{{{n}}}{{{k}}} p^{k} (1-p)^{{{n-k}}}"

    def normal_distribution(self):
        mu = self.rand_int(0, 5)
        sigma = self.rand_int(1, 3)
        return f"X \\sim N({mu}, {sigma}^2)"

    def pdf_normal(self):
        return "f(x) = \\frac{1}{\\sqrt{2\\pi\\sigma^2}} e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}"

    def combination(self):
        n = self.rand_int(5, 10)
        r = self.rand_int(1, n-1)
        return f"\\binom{{{n}}}{{{r}}} = \\frac{{{n}!}}{{{r}!({n-r})!}}"

    def permutation(self):
        n = self.rand_int(5, 10)
        r = self.rand_int(1, n-1)
        return f"P({n},{r}) = \\frac{{{n}!}}{{({n-r})!}}"

    def joint_probability(self):
        return "P(A \\cap B) = P(A)P(B)"

    def total_probability(self):
        return "P(A) = \\sum_i P(A \\mid B_i)P(B_i)"

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.basic_probability,
            self.conditional_probability,
            self.bayes_theorem,
            self.expectation,
            self.variance,
            self.binomial,
            self.normal_distribution,
            self.pdf_normal,
            self.combination,
            self.permutation,
            self.joint_probability,
            self.total_probability
        ]
        return random.choice(funcs)()

    # ---------- IMAGE RENDER ----------

    def render_image(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.text(0.5, 0.5, f"${latex}$", fontsize=16,
                    ha='center', va='center')
            ax.axis('off')

            plt.savefig(path, bbox_inches='tight', dpi=150)
            plt.close(fig)  # 🔥 prevent memory leak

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

        with open(os.path.join(self.save_dir, "probability_stats.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Probability & Statistics dataset generated!")