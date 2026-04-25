import random
import json
import os
import matplotlib.pyplot as plt
import matplotlib

# 🔥 Fix LaTeX rendering issues
matplotlib.rcParams['mathtext.fontset'] = 'cm'


class DiscreteMathGenerator:
    def __init__(self, num_samples=1000, save_dir="discrete_math"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    # ---------- SYMBOL POOLS ----------

    def rand_logic_symbol(self):
        return random.choice(['p', 'q', 'r'])

    def rand_set_symbol(self):
        return random.choice(['A', 'B', 'C'])

    def rand_int(self, a=1, b=10):
        return random.randint(a, b)

    # ---------- LOGIC ----------

    def logical_and(self):
        p, q = self.rand_logic_symbol(), self.rand_logic_symbol()
        return f"{p} \\land {q}"

    def logical_or(self):
        p, q = self.rand_logic_symbol(), self.rand_logic_symbol()
        return f"{p} \\lor {q}"

    def implication(self):
        p, q = self.rand_logic_symbol(), self.rand_logic_symbol()
        return f"{p} \\rightarrow {q}"

    def negation(self):
        p = self.rand_logic_symbol()
        return f"\\neg {p}"

    def biconditional(self):
        p, q = self.rand_logic_symbol(), self.rand_logic_symbol()
        return f"{p} \\leftrightarrow {q}"

    # ---------- SET THEORY ----------

    def union(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"{A} \\cup {B}"

    def intersection(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"{A} \\cap {B}"

    def subset(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"{A} \\subseteq {B}"

    def set_difference(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"{A} \\setminus {B}"

    def power_set(self):
        A = self.rand_set_symbol()
        return f"\\mathcal{{P}}({A})"

    def cardinality(self):
        A = self.rand_set_symbol()
        return f"|{A}|"

    # ---------- COMBINATORICS ----------

    def factorial(self):
        n = self.rand_int(3, 10)
        return f"{n}!"

    def combination(self):
        n = self.rand_int(5, 10)
        r = self.rand_int(1, n - 1)
        return f"\\binom{{{n}}}{{{r}}}"

    def permutation(self):
        n = self.rand_int(5, 10)
        r = self.rand_int(1, n - 1)
        return f"P({n},{r})"

    # ---------- GRAPH THEORY ----------

    def graph(self):
        return "G = (V, E)"

    def degree(self):
        v = random.choice(['v_1', 'v_2', 'v_3'])
        return f"\\deg({v})"

    def path(self):
        return "v_1 \\rightarrow v_2 \\rightarrow v_3"

    def complete_graph(self):
        n = self.rand_int(3, 6)
        return f"K_{{{n}}}"

    def adjacency_matrix(self):
        return "A(G)"

    # ---------- RELATIONS ----------

    def relation(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"R \\subseteq {A} \\times {B}"

    def equivalence(self):
        return "a \\sim b"

    def reflexive(self):
        return "(a,a) \\in R"

    def symmetric(self):
        return "(a,b) \\in R \\Rightarrow (b,a) \\in R"

    def transitive(self):
        return "(a,b),(b,c) \\in R \\Rightarrow (a,c) \\in R"

    # ---------- FUNCTIONS ----------

    def function(self):
        A, B = self.rand_set_symbol(), self.rand_set_symbol()
        return f"f : {A} \\to {B}"

    def injective(self):
        return "f(x_1) = f(x_2) \\Rightarrow x_1 = x_2"

    def surjective(self):
        return "\\forall y \\in B, \\exists x \\in A : f(x) = y"

    def bijective(self):
        return "f \\text{ is bijective}"

    # ---------- RECURRENCE ----------

    def recurrence(self):
        return "a_n = a_{n-1} + a_{n-2}"

    def fibonacci(self):
        return "F_n = F_{n-1} + F_{n-2}"

    # ---------- GENERATOR ----------

    def generate_expression(self):
        funcs = [
            self.logical_and, self.logical_or, self.implication,
            self.negation, self.biconditional,
            self.union, self.intersection, self.subset,
            self.set_difference, self.power_set, self.cardinality,
            self.factorial, self.combination, self.permutation,
            self.graph, self.degree, self.path, self.complete_graph,
            self.adjacency_matrix,
            self.relation, self.equivalence, self.reflexive,
            self.symmetric, self.transitive,
            self.function, self.injective, self.surjective,
            self.bijective,
            self.recurrence, self.fibonacci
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
            plt.close(fig)  # 🔥 CRITICAL FIX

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

            success = self.render_image(expr, img_path)

            if not success:
                continue

            data.append({
                "id": i,
                "expression": expr,
                "image": f"images/{i}.png"
            })

        with open(os.path.join(self.save_dir, "discrete_math.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Discrete Mathematics dataset generated successfully!")