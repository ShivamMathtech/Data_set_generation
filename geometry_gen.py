import random
import json
import os
import matplotlib.pyplot as plt
import numpy as np


class GeometryGenerator:
    def __init__(self, num_samples=1000, save_dir="geometry"):
        self.num_samples = num_samples
        self.save_dir = save_dir
        self.image_dir = os.path.join(save_dir, "images")

        os.makedirs(self.image_dir, exist_ok=True)

    def rand_int(self, a=1, b=10):
        return random.randint(a, b)

    # ---------------- TRIANGLE DIAGRAM ----------------

    def draw_triangle(self, path):
        x = [0, self.rand_int(), self.rand_int()]
        y = [0, self.rand_int(), self.rand_int()]

        fig, ax = plt.subplots()

        ax.plot(x + [x[0]], y + [y[0]])  # close triangle
        ax.set_title("Triangle")

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)

        plt.savefig(path)
        plt.close(fig)

        return "\\text{Triangle}"

    # ---------------- CIRCLE DIAGRAM ----------------

    def draw_circle(self, path):
        r = self.rand_int(1, 5)

        fig, ax = plt.subplots()
        circle = plt.Circle((0, 0), r, fill=False)

        ax.add_patch(circle)
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)

        ax.set_aspect('equal')
        ax.set_title("Circle")

        plt.savefig(path)
        plt.close(fig)

        return f"\\pi {r}^2"

    # ---------------- COORDINATE POINTS ----------------

    def draw_points(self, path):
        x = [self.rand_int(), self.rand_int()]
        y = [self.rand_int(), self.rand_int()]

        fig, ax = plt.subplots()

        ax.scatter(x, y)
        ax.plot(x, y)

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)

        plt.savefig(path)
        plt.close(fig)

        return "\\text{Distance between points}"

    # ---------------- MIX GENERATOR ----------------

    def generate_sample(self, i):
        img_path = os.path.join(self.image_dir, f"{i}.png")

        choice = random.choice(["triangle", "circle", "points"])

        if choice == "triangle":
            expr = self.draw_triangle(img_path)

        elif choice == "circle":
            expr = self.draw_circle(img_path)

        else:
            expr = self.draw_points(img_path)

        return {
            "id": i,
            "expression": expr,
            "image": f"images/{i}.png",
            "type": choice
        }

    # ---------------- MAIN ----------------

    def generate_dataset(self):
        data = []

        for i in range(self.num_samples):
            sample = self.generate_sample(i)
            data.append(sample)

        with open(os.path.join(self.save_dir, "geometry.json"), "w") as f:
            json.dump(data, f, indent=4)

        print("✅ Geometry dataset with diagrams generated!")