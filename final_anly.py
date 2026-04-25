import os
import json
import matplotlib.pyplot as plt
from collections import Counter, defaultdict
import seaborn as sns

# =========================
# CONFIG
# =========================
DATASET_PATH = r"E:\dataSetGen\linear_algebra_gen\FINAL_DATASET"
LABEL_FILE = os.path.join(DATASET_PATH, "labels.json")
IMAGE_FOLDER = os.path.join(DATASET_PATH, "images")

OUTPUT_DIR = os.path.join(DATASET_PATH, "analysis_output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# LOAD JSON
# =========================
with open(LABEL_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total samples loaded: {len(data)}")

# =========================
# STORAGE
# =========================
valid_samples = []
missing_images = 0
latex_lengths = []
category_counter = Counter()

# =========================
# PARSE DATA
# =========================
for item in data:
    img = item.get("image") or item.get("image_path") or item.get("img")
    latex = item.get("latex") or item.get("expression") or item.get("question") or item.get("label")

    if not img or not latex:
        continue

    img_path = os.path.join(IMAGE_FOLDER, os.path.basename(img))

    if not os.path.exists(img_path):
        missing_images += 1
        continue

    valid_samples.append((img_path, latex))
    latex_lengths.append(len(latex))

    # simple categorization
    if "\\int" in latex or "integral" in latex.lower():
        category_counter["calculus"] += 1
    elif "\\sum" in latex:
        category_counter["series"] += 1
    elif "\\frac" in latex:
        category_counter["fraction/expression"] += 1
    elif "?" in latex:
        category_counter["question"] += 1
    else:
        category_counter["general"] += 1

print(f"Valid samples: {len(valid_samples)}")
print(f"Missing images: {missing_images}")

# =========================
# 1. CATEGORY DISTRIBUTION
# =========================
plt.figure()
plt.bar(category_counter.keys(), category_counter.values(), color=["red","blue","green","orange","purple"])
plt.title("Category Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "category_distribution.png"))

# =========================
# 2. LATEX LENGTH DISTRIBUTION
# =========================
plt.figure()
plt.hist(latex_lengths, bins=50, color="skyblue", edgecolor="black")
plt.title("LaTeX Length Distribution")
plt.xlabel("Length")
plt.ylabel("Frequency")
plt.savefig(os.path.join(OUTPUT_DIR, "latex_length_distribution.png"))

# =========================
# 3. TOP TOKENS ANALYSIS
# =========================
tokens = Counter()

for _, latex in valid_samples:
    for t in latex.replace("\\", " ").split():
        tokens[t] += 1

top_tokens = tokens.most_common(20)
labels, values = zip(*top_tokens)

plt.figure()
plt.bar(labels, values, color="teal")
plt.title("Top LaTeX Tokens")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_tokens.png"))

# =========================
# 4. SAMPLE VISUAL CHECK JSON
# =========================
sample_json = []
for img, latex in valid_samples[:1000]:
    sample_json.append({
        "image": img,
        "label": latex
    })

with open(os.path.join(OUTPUT_DIR, "sample_preview.json"), "w", encoding="utf-8") as f:
    json.dump(sample_json, f, indent=2)

# =========================
# SUMMARY
# =========================
summary = {
    "total_valid": len(valid_samples),
    "missing_images": missing_images,
    "categories": dict(category_counter)
}

with open(os.path.join(OUTPUT_DIR, "summary.json"), "w") as f:
    json.dump(summary, f, indent=2)

print("\n✅ ANALYSIS COMPLETE")
print(f"📁 Output saved in: {OUTPUT_DIR}")