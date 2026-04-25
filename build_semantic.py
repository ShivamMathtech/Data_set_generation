import os
import json
import shutil
from tqdm import tqdm

# =========================
# CONFIG
# =========================
BASE_DIR = "."
OUTPUT_DIR = "semantic_dataset"

IMG_OUT = os.path.join(OUTPUT_DIR, "images")
JSON_OUT = os.path.join(OUTPUT_DIR, "labels.json")

os.makedirs(IMG_OUT, exist_ok=True)

VALID_EXT = [".png", ".jpg", ".jpeg"]
EXCLUDE = ["venv", "site-packages", "__pycache__", "mpl-data", OUTPUT_DIR]

global_index = 0
final_data = []

print("🚀 Building Semantic Dataset (FULL FIX MODE)...\n")


# =========================
# FIND IMAGE FILE
# =========================
def resolve_image_path(img_dir, img_name):
    """
    Fix image filename issues:
    - missing extension
    - wrong extension
    """

    # exact match
    full_path = os.path.join(img_dir, img_name)
    if os.path.exists(full_path):
        return full_path

    # try adding extensions
    for ext in VALID_EXT:
        full_path = os.path.join(img_dir, img_name + ext)
        if os.path.exists(full_path):
            return full_path

    # try replacing extension
    base = os.path.splitext(img_name)[0]
    for ext in VALID_EXT:
        full_path = os.path.join(img_dir, base + ext)
        if os.path.exists(full_path):
            return full_path

    return None


# =========================
# PARSE JSON (ROBUST)
# =========================
def parse_json(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    mapping = []

    def extract(item):
        img = None
        label = None

        if not isinstance(item, dict):
            return None, None

        # image
        img = item.get("image") or item.get("file_name") or item.get("img")

        # direct label
        if "label" in item:
            label = item["label"]

        elif "latex" in item:
            label = item["latex"]

        elif "text" in item:
            label = item["text"]

        # conversations format (MOST IMPORTANT)
        elif "conversations" in item:
            for convo in item["conversations"]:
                if convo.get("from") == "gpt":
                    label = convo.get("value")
                    break

        return img, label

    # -------- HANDLE STRUCTURES -------- #

    if isinstance(data, list):
        for item in data:
            img, label = extract(item)
            if img and label:
                mapping.append((img, label))

    elif isinstance(data, dict):

        # nested list keys
        for key in ["data", "items", "annotations"]:
            if key in data and isinstance(data[key], list):
                for item in data[key]:
                    img, label = extract(item)
                    if img and label:
                        mapping.append((img, label))
                return mapping

        # single object
        img, label = extract(data)
        if img and label:
            mapping.append((img, label))

    return mapping


# =========================
# MAIN LOOP
# =========================
for root, dirs, files in os.walk(BASE_DIR):

    if any(x in root for x in EXCLUDE):
        continue

    if "images" in dirs:

        dataset_name = os.path.basename(root)
        img_dir = os.path.join(root, "images")

        # find json
        json_file = None
        for f in files:
            if f.endswith(".json"):
                json_file = f
                break

        if json_file is None:
            print(f"⚠️ Skipping {dataset_name} (no JSON)")
            continue

        json_path = os.path.join(root, json_file)

        print(f"\n📂 Processing: {dataset_name}")
        print(f"   Using: {json_file}")

        mapping = parse_json(json_path)

        if len(mapping) == 0:
            print(f"⚠️ Skipping {dataset_name} (no valid pairs found)")
            continue

        for img_name, label in tqdm(mapping, desc=dataset_name):

            img_path = resolve_image_path(img_dir, img_name)

            if img_path is None:
                continue

            new_name = f"{global_index}.png"
            new_img_path = os.path.join(IMG_OUT, new_name)

            shutil.copy2(img_path, new_img_path)

            final_data.append({
                "image": new_name,
                "latex": str(label).strip(),
                "source": dataset_name
            })

            global_index += 1


# =========================
# SAVE JSON
# =========================
with open(JSON_OUT, "w", encoding="utf-8") as f:
    json.dump(final_data, f, indent=2, ensure_ascii=False)


# =========================
# FINAL OUTPUT
# =========================
print("\n✅ DONE!")
print(f"📸 Total Images: {global_index}")
print(f"🧠 JSON Saved: {JSON_OUT}")
print(f"📁 Dataset Ready: {OUTPUT_DIR}")