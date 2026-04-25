import os

# Dataset size
NUM_SAMPLES = 10

# Matrix sizes
MIN_SIZE = 2
MAX_SIZE = 4

# Value range
MIN_VAL = 1
MAX_VAL = 9

# Output
OUTPUT_DIR = "output"
JSON_FILE = os.path.join(OUTPUT_DIR, "dataset.json")

# Image rendering (optional)
SAVE_IMAGES = True
IMAGE_DIR = os.path.join(OUTPUT_DIR, "images")