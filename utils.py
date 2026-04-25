import random
import sympy as sp

def random_matrix(rows=2, cols=2, min_val=1, max_val=9):
    return sp.Matrix([
        [random.randint(min_val, max_val) for _ in range(cols)]
        for _ in range(rows)
    ])

def safe_invertible_matrix(size=2):
    while True:
        M = random_matrix(size, size)
        if M.det() != 0:
            return M

# 🔥 FIXED: Matplotlib-friendly LaTeX
def matrix_to_latex(M):
    rows = []
    for row in M.tolist():
        rows.append(" & ".join(map(str, row)))
    body = " \\\\ ".join(rows)
    return f"\\begin{{bmatrix}} {body} \\end{{bmatrix}}"