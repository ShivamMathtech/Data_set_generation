import os
import json
import shutil

ROOT = r"E:\dataSetGen\linear_algebra_gen"

OUT_DIR = os.path.join(ROOT, "FINAL_DATASET")
IMG_DIR = os.path.join(OUT_DIR, "images")
JSON_OUT = os.path.join(OUT_DIR, "labels.json")

os.makedirs(IMG_DIR, exist_ok=True)

final = []

TEXT_KEYS = ["latex", "expression", "question", "expr", "equation", "text", "label"]


def extract_text(obj):
    if not isinstance(obj, dict):
        return None

    for k, v in obj.items():
        if isinstance(v, str) and any(t in k.lower() for t in TEXT_KEYS):
            return v

    for v in obj.values():
        if isinstance(v, str) and len(v) > 0:
            return v

    return None


def extract_image(obj):
    if not isinstance(obj, dict):
        return None

    for v in obj.values():
        if isinstance(v, str):
            if v.endswith(".png") or v.endswith(".jpg"):
                return v

    return None


def find_image(folder, img_name):
    """
    🔥 SAFE recursive search
    """
    for root, _, files in os.walk(folder):
        if img_name in files:
            return os.path.join(root, img_name)
    return None


def process_json(folder, json_path):
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except:
        return

    if not isinstance(data, list):
        return

    for item in data:
        if not isinstance(item, dict):
            continue

        img = extract_image(item)
        text = extract_text(item)

        if not img or not text:
            continue

        # normalize image name
        img_name = os.path.basename(img)

        # 🔥 SAFE FIND (IMPORTANT FIX)
        img_path = find_image(folder, img_name)

        if not img_path:
            continue

        new_name = f"{os.path.basename(folder)}_{img_name}"
        dst = os.path.join(IMG_DIR, new_name)

        shutil.copy2(img_path, dst)

        final.append({
            "image": f"images/{new_name}",
            "latex": text
        })


# MAIN LOOP
for folder in os.listdir(ROOT):
    folder_path = os.path.join(ROOT, folder)

    if not os.path.isdir(folder_path):
        continue

    if folder in ["FINAL_DATASET", "__pycache__", ".git", "venv"]:
        continue

    print(f"📂 Processing: {folder}")

    for f in os.listdir(folder_path):
        if f.endswith(".json"):
            process_json(folder_path, os.path.join(folder_path, f))


# SAVE FINAL JSON
with open(JSON_OUT, "w", encoding="utf-8") as f:
    json.dump(final, f, indent=2, ensure_ascii=False)

print("\n✅ DONE")
print(f"📁 Images: {IMG_DIR}")
print(f"📊 Total samples: {len(final)}")