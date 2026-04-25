import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

# Safe math rendering
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class MixedMathWithSteps:
    def __init__(self, num_samples=1000, save_dir="mixed_steps"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- HELPERS ----------
    def r(self, a=1, b=10):
        return random.randint(a, b)

    # ---------- PROBLEMS ----------

    def derivative_poly(self):
        a, b, c = self.r(), self.r(), self.r()

        q = f"\\frac{{d}}{{dx}}({a}x^2 + {b}x + {c})"

        steps = [
            f"d/dx({a}x^2) = {2*a}x",
            f"d/dx({b}x) = {b}",
            f"d/dx({c}) = 0"
        ]

        ans = f"{2*a}x + {b}"
        return q, steps, ans

    def integral_poly(self):
        a, b = self.r(), self.r()

        q = f"\\int ({a}x + {b}) \\, dx"

        steps = [
            f"\\int {a}x dx = \\frac{{{a}}}{{2}}x^2",
            f"\\int {b} dx = {b}x"
        ]

        ans = f"\\frac{{{a}}}{{2}}x^2 + {b}x + C"
        return q, steps, ans

    def trig_derivative(self):
        q = "\\frac{d}{dx}(\\sin(x))"
        steps = ["Derivative of sin(x) is cos(x)"]
        ans = "\\cos(x)"
        return q, steps, ans

    def mixed_expression(self):
        a = self.r()

        q = f"\\frac{{d}}{{dx}}({a}x^2 + \\sin(x))"

        steps = [
            f"d/dx({a}x^2) = {2*a}x",
            "d/dx(\\sin(x)) = \\cos(x)"
        ]

        ans = f"{2*a}x + \\cos(x)"
        return q, steps, ans

    def mod_problem(self):
        a, b = self.r(), self.r()
        m = self.r(2, 10)

        result = (a + b) % m

        q = f"({a} + {b}) \\bmod {m}"

        steps = [
            f"{a} + {b} = {a+b}",
            f"{a+b} \\bmod {m} = {result}"
        ]

        ans = str(result)
        return q, steps, ans

    def sequence_problem(self):
        a = self.r()
        d = self.r()
        n = self.r(2, 10)

        term = a + (n - 1) * d

        q = f"a_n = {a} + (n-1){d}, \\quad find\\ a_{{{n}}}"

        steps = [
            f"a_{n} = {a} + ({n}-1) \\cdot {d}",
            f"a_{n} = {a} + {(n-1)*d}"
        ]

        ans = str(term)
        return q, steps, ans

    # ---------- GENERATOR ----------
    def generate_problem(self):
        funcs = [
            self.derivative_poly,
            self.integral_poly,
            self.trig_derivative,
            self.mixed_expression,
            self.mod_problem,
            self.sequence_problem
        ]
        return random.choice(funcs)()

    # ---------- ROBUST IMAGE RENDER ----------
    def render(self, latex, path):
        try:
            fig, ax = plt.subplots(figsize=(5, 2.5))

            ax.text(
                0.5, 0.5,
                f"${latex}$",
                fontsize=18,
                ha='center', va='center'
            )

            ax.axis('off')
            plt.savefig(path, bbox_inches='tight', dpi=150)
            plt.close(fig)

            return True

        except Exception:
            print("[ERROR - rendering]", latex)

            # fallback (plain text image)
            try:
                fig, ax = plt.subplots(figsize=(5, 2.5))

                ax.text(
                    0.5, 0.5,
                    latex,
                    fontsize=10,
                    ha='center', va='center'
                )

                ax.axis('off')
                plt.savefig(path, bbox_inches='tight', dpi=150)
                plt.close(fig)

                return True

            except Exception:
                plt.close('all')
                return False

    # ---------- MAIN ----------
    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            q, steps, ans = self.generate_problem()

            img_path = os.path.join(self.image_dir, f"{i}.png")

            # 🔥 ALWAYS generate image (no skipping)
            self.render(q, img_path)

            data.append({
                "id": i,
                "question": q,
                "steps": steps,
                "answer": ans,
                "image": f"images/{i}.png"
            })

        json_path = os.path.join(self.save_dir, "mixed_steps.json")

        with open(json_path, "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Dataset generated successfully!")
        print(f"📁 Saved to: {json_path}")