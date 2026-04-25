import random
import sympy as sp
from utils import random_matrix, safe_invertible_matrix, matrix_to_latex

class LinearAlgebraGenerator:

    def generate(self, idx):
        choice = random.choice([
            self.matrix_addition,
            self.matrix_multiplication,
            self.scalar_multiplication,
            self.determinant,
            self.inverse,
            self.linear_system
        ])
        return choice(idx)

    def matrix_addition(self, idx):
        A = random_matrix()
        B = random_matrix()

        return self.pack(
            idx,
            "addition",
            f"{matrix_to_latex(A)} + {matrix_to_latex(B)}",
            matrix_to_latex(A + B)
        )

    def matrix_multiplication(self, idx):
        A = random_matrix()
        B = random_matrix()

        return self.pack(
            idx,
            "multiplication",
            f"{matrix_to_latex(A)} {matrix_to_latex(B)}",
            matrix_to_latex(A * B)
        )

    def scalar_multiplication(self, idx):
        A = random_matrix()
        k = random.randint(2, 9)

        return self.pack(
            idx,
            "scalar",
            f"{k} {matrix_to_latex(A)}",
            matrix_to_latex(k * A)
        )

    def determinant(self, idx):
        A = random_matrix()

        return self.pack(
            idx,
            "determinant",
            f"\\det({matrix_to_latex(A)})",
            str(A.det())
        )

    def inverse(self, idx):
        A = safe_invertible_matrix()

        return self.pack(
            idx,
            "inverse",
            f"{matrix_to_latex(A)}^{{-1}}",
            matrix_to_latex(A.inv())
        )

    def linear_system(self, idx):
        A = safe_invertible_matrix()
        b = random_matrix(2,1)

        x = A.LUsolve(b)

        return self.pack(
            idx,
            "linear_system",
            f"{matrix_to_latex(A)} x = {matrix_to_latex(b)}",
            matrix_to_latex(x)
        )

    def pack(self, idx, typ, q, a):
        return {
            "id": idx,
            "type": typ,
            "question": q,
            "answer": a
        }