import os
import json
import cv2
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from difflib import SequenceMatcher
from collections import Counter, defaultdict
import pytesseract
from sentence_transformers import SentenceTransformer
from sklearn.manifold import TSNE

# =========================
# CONFIG
# =========================
DATASET_PATH = r"E:\\dataSetGen\\linear_algebra_gen\\FINAL_DATASET"
IMG_DIR = os.path.join(DATASET_PATH, "images")
LABEL_FILE = os.path.join(DATASET_PATH, "labels.json")

OUTPUT_DIR = os.path.join(DATASET_PATH, "RESEARCH_ANALYSIS")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# LOAD DATA
# =========================
with open(LABEL_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total samples: {len(data)}")

# =========================
# METRICS STORAGE
# =========================
results = []
latex_list = []
image_quality = []
complexity_list = []
ocr_scores = []
categories = Counter()

# =========================
# FUNCTIONS
# =========================

def latex_complexity(latex):
    score = 0
    score += latex.count("\\frac") * 3
    score += latex.count("\\int") * 5
    score += latex.count("\\sum") * 5
    score += latex.count("\\lim") * 4
    score += len(latex) / 50
    return score

def blur_score(image_path):
    img = cv2.imread(image_path, 0)
    if img is None:
        return 0
    return cv2.Laplacian(img, cv2.CV_64F).var()

def ocr_text(image_path):
    try:
        return pytesseract.image_to_string(image_path)
    except:
        return ""

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

# =========================
# PROCESS DATASET
# =========================
for item in data:

    img = item.get("image") or item.get("image_path") or item.get("img")
    latex = item.get("latex") or item.get("expression") or item.get("question")

    if not img or not latex:
        continue

    img_path = os.path.join(IMG_DIR, os.path.basename(img))

    if not os.path.exists(img_path):
        continue

    # -------------------------
    # METRICS
    # -------------------------
    blur = blur_score(img_path)
    complexity = latex_complexity(latex)
    ocr = ocr_text(img_path)
    sim = similarity(latex, ocr)

    # category detection
    if "\\int" in latex:
        cat = "calculus"
    elif "\\sum" in latex:
        cat = "series"
    elif "?" in latex:
        cat = "question"
    else:
        cat = "general"

    categories[cat] += 1

    # store
    results.append({
        "image": img_path,
        "latex": latex,
        "blur": blur,
        "complexity": complexity,
        "ocr_similarity": sim,
        "category": cat
    })

    image_quality.append(blur)
    complexity_list.append(complexity)
    ocr_scores.append(sim)
    latex_list.append(latex)

print("Processing complete")

# =========================
# SAVE JSON REPORT
# =========================
with open(os.path.join(OUTPUT_DIR, "dataset_report.json"), "w") as f:
    json.dump(results, f, indent=2)

# =========================
# 1. CATEGORY DISTRIBUTION
# =========================
plt.figure()
plt.bar(categories.keys(), categories.values(), color=["red","blue","green","purple"])
plt.title("Dataset Category Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "category_distribution.png"))

# =========================
# 2. IMAGE QUALITY DISTRIBUTION
# =========================
plt.figure()
sns.histplot(image_quality, bins=50, color="blue")
plt.title("Image Sharpness Distribution")
plt.savefig(os.path.join(OUTPUT_DIR, "image_quality.png"))

# =========================
# 3. LATEX COMPLEXITY
# =========================
plt.figure()
sns.histplot(complexity_list, bins=50, color="green")
plt.title("LaTeX Complexity Distribution")
plt.savefig(os.path.join(OUTPUT_DIR, "latex_complexity.png"))

# =========================
# 4. OCR ALIGNMENT SCORE
# =========================
plt.figure()
sns.histplot(ocr_scores, bins=50, color="orange")
plt.title("OCR vs LaTeX Similarity")
plt.savefig(os.path.join(OUTPUT_DIR, "ocr_alignment.png"))

# =========================
# 5. SCATTER PLOT (PRESTIGE GRAPH)
# =========================
plt.figure()
plt.scatter(complexity_list, image_quality, c=ocr_scores, cmap="viridis")
plt.colorbar(label="OCR Similarity")
plt.xlabel("LaTeX Complexity")
plt.ylabel("Image Quality")
plt.title("Dataset Quality Space")
plt.savefig(os.path.join(OUTPUT_DIR, "quality_scatter.png"))

# =========================
# 6. EMBEDDING VISUALIZATION (t-SNE)
# =========================
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(latex_list[:2000])  # limit for speed

tsne = TSNE(n_components=2, perplexity=30)
emb_2d = tsne.fit_transform(embeddings)

plt.figure()
plt.scatter(emb_2d[:,0], emb_2d[:,1], c=complexity_list[:2000], cmap="coolwarm")
plt.title("LaTeX Embedding Space (t-SNE)")
plt.savefig(os.path.join(OUTPUT_DIR, "embedding_tsne.png"))

# =========================
# FINAL SUMMARY METRICS
# =========================
summary = {
    "total_samples": len(results),
    "avg_image_quality": float(np.mean(image_quality)),
    "avg_complexity": float(np.mean(complexity_list)),
    "avg_ocr_similarity": float(np.mean(ocr_scores)),
    "category_distribution": dict(categories)
}

with open(os.path.join(OUTPUT_DIR, "summary.json"), "w") as f:
    json.dump(summary, f, indent=2)

print("\n✅ RESEARCH ANALYSIS COMPLETE")
print("📁 Saved at:", OUTPUT_DIR)