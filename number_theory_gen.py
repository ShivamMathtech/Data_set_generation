import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

# Safe math rendering
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class NumberTheoryGenerator:
    def __init__(self, num_samples=1000, save_dir="number_theory"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------

    def rand_int(self, a=2, b=50):
        return random.randint(a, b)

    def rand_prime(self):
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        return random.choice(primes)

    # ---------- PRIME ----------

    def prime_check(self):
        n = self.rand_int()
        return {
            "latex": f"\\text{{Is }} {n} \\text{{ prime?}}",
            "type": "prime_check"
        }

    def nth_prime(self):
        n = random.randint(1, 10)
        return {
            "latex": f"p_{{{n}}}",
            "type": "nth_prime"
        }

    # ---------- GCD / LCM ----------

    def gcd(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"\\gcd({a}, {b})",
            "type": "gcd"
        }

    def lcm(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"\\mathrm{{lcm}}({a}, {b})",
            "type": "lcm"
        }

    # ---------- MODULAR ----------

    def mod_arithmetic(self):
        a, b = self.rand_int(), self.rand_int()
        m = self.rand_int(2, 20)

        return {
            "latex": f"{a} + {b} \\mod {m}",
            "type": "mod_add"
        }

    def mod_multiply(self):
        a, b = self.rand_int(), self.rand_int()
        m = self.rand_int(2, 20)

        return {
            "latex": f"{a} \\cdot {b} \\mod {m}",
            "type": "mod_mul"
        }

    def congruence(self):
        a, b = self.rand_int(), self.rand_int()
        m = self.rand_int(2, 20)

        return {
            "latex": f"{a} \\equiv {b} \\pmod{{{m}}}",
            "type": "congruence"
        }

    # ---------- EXPONENT MOD ----------

    def mod_power(self):
        a = self.rand_int(2, 10)
        n = self.rand_int(2, 10)
        m = self.rand_int(2, 20)

        return {
            "latex": f"{a}^{{{n}}} \\mod {m}",
            "type": "mod_power"
        }

    # ---------- TOTIENT ----------

    def totient(self):
        n = self.rand_int(2, 20)
        return {
            "latex": f"\\phi({n})",
            "type": "totient"
        }

    # ---------- DIVISIBILITY ----------

    def divisibility(self):
        a, b = self.rand_int(), self.rand_int()
        return {
            "latex": f"{a} \\mid {b}",
            "type": "divisibility"
        }

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.prime_check,
            self.nth_prime,
            self.gcd,
            self.lcm,
            self.mod_arithmetic,
            self.mod_multiply,
            self.congruence,
            self.mod_power,
            self.totient,
            self.divisibility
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
            plt.close(fig)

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

        with open(os.path.join(self.save_dir, "number_theory.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Number Theory dataset generated successfully!")