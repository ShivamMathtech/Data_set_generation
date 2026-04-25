# =========================================
# 📦 COMPLETE OCR + GRAPH EVALUATION SYSTEM
# =========================================

import json
import numpy as np
import matplotlib.pyplot as plt
from difflib import SequenceMatcher
from nltk.translate.bleu_score import sentence_bleu
import os

# =========================================
# 🔹 CONFIG
# =========================================
DATASET_PATH = "test_dataset.json"   # your dataset
OUTPUT_DIR = "results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================================
# 🔹 METRICS
# =========================================

def exact_match(pred, gt):
    return int(pred.strip() == gt.strip())

def cer(pred, gt):
    return 1 - SequenceMatcher(None, pred, gt).ratio()

def wer(pred, gt):
    return 1 - SequenceMatcher(None, pred.split(), gt.split()).ratio()

def bleu(pred, gt):
    try:
        return sentence_bleu([gt.split()], pred.split())
    except:
        return 0

def normalize(text):
    return text.replace(" ", "").replace("\\,", "").replace("\\!", "")

# =========================================
# 🔹 LOAD DATA
# =========================================

def load_data(path):
    with open(path, "r") as f:
        return json.load(f)

# =========================================
# 🔹 MAIN EVALUATION
# =========================================

def evaluate(data):
    ema_list, cer_list, wer_list, bleu_list = [], [], [], []

    for sample in data:
        gt = normalize(sample["ground_truth"])
        pred = normalize(sample["prediction"])

        ema_list.append(exact_match(pred, gt))
        cer_list.append(cer(pred, gt))
        wer_list.append(wer(pred, gt))
        bleu_list.append(bleu(pred, gt))

    results = {
        "Exact Match Accuracy": np.mean(ema_list),
        "CER": np.mean(cer_list),
        "WER": np.mean(wer_list),
        "BLEU": np.mean(bleu_list)
    }

    return results, ema_list, cer_list, wer_list, bleu_list

# =========================================
# 🔹 PLOT FUNCTIONS
# =========================================

def plot_bar(results):
    plt.figure()
    plt.bar(results.keys(), results.values())
    plt.title("OCR Evaluation Metrics")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/metrics_bar.png")
    plt.close()

def plot_distribution(values, name):
    plt.figure()
    plt.hist(values, bins=30)
    plt.title(f"{name} Distribution")
    plt.xlabel(name)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/{name}_distribution.png")
    plt.close()

def plot_line(values, name):
    plt.figure()
    plt.plot(values)
    plt.title(f"{name} Trend")
    plt.xlabel("Sample Index")
    plt.ylabel(name)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/{name}_trend.png")
    plt.close()

# =========================================
# 🔹 GRAPH FUNCTION TEST (OPTIONAL)
# =========================================

def function_mse(f_pred, f_gt, x_range=(-10, 10), steps=500):
    x = np.linspace(x_range[0], x_range[1], steps)
    return np.mean((f_pred(x) - f_gt(x)) ** 2)

def test_graph_module():
    def gt(x): return x**2
    def pred(x): return x**2 + 0.1

    mse = function_mse(pred, gt)

    plt.figure()
    x = np.linspace(-10, 10, 200)
    plt.plot(x, gt(x), label="Ground Truth")
    plt.plot(x, pred(x), linestyle='dashed', label="Prediction")
    plt.legend()
    plt.title(f"Graph Comparison (MSE={mse:.4f})")
    plt.savefig(f"{OUTPUT_DIR}/graph_comparison.png")
    plt.close()

# =========================================
# 🔹 SAVE REPORT
# =========================================

def save_report(results):
    report_path = f"{OUTPUT_DIR}/report.txt"
    with open(report_path, "w") as f:
        f.write("===== OCR EVALUATION REPORT =====\n\n")
        for k, v in results.items():
            f.write(f"{k}: {v:.4f}\n")

# =========================================
# 🔹 MAIN
# =========================================

def main():
    print("📥 Loading dataset...")
    data = load_data(DATASET_PATH)

    print("⚙️ Running evaluation...")
    results, ema, cer_vals, wer_vals, bleu_vals = evaluate(data)

    print("\n📊 RESULTS:")
    for k, v in results.items():
        print(f"{k}: {v:.4f}")

    print("📈 Generating graphs...")

    # Bar graph
    plot_bar(results)

    # Distributions
    plot_distribution(cer_vals, "CER")
    plot_distribution(wer_vals, "WER")
    plot_distribution(bleu_vals, "BLEU")

    # Trends
    plot_line(cer_vals, "CER")
    plot_line(wer_vals, "WER")
    plot_line(bleu_vals, "BLEU")

    # Graph module test
    test_graph_module()

    # Save report
    save_report(results)

    print(f"\n✅ All outputs saved in: {OUTPUT_DIR}/")

# =========================================

if __name__ == "__main__":
    main()