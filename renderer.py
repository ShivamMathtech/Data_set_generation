import matplotlib.pyplot as plt
import os

# 🔥 IMPORTANT: enable real LaTeX
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
})

def render_latex(expr, path):
    try:
        fig = plt.figure(figsize=(4, 2))
        fig.patch.set_alpha(0)

        # wrap in $$
        latex = f"${expr}$"

        plt.text(0.5, 0.5, latex,
                 horizontalalignment='center',
                 verticalalignment='center',
                 fontsize=20)

        plt.axis('off')

        plt.savefig(path, dpi=150, bbox_inches='tight', pad_inches=0.1)
        plt.close(fig)   # 🔥 VERY IMPORTANT (fix memory leak)

        return True

    except Exception as e:
        print("[ERROR]", expr)
        plt.close('all')  # 🔥 force cleanup
        return False