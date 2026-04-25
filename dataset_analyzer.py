import os
from PIL import Image
import pandas as pd
from tqdm import tqdm
import plotly.express as px
import plotly.graph_objects as go

# =========================
# CONFIG
# =========================
BASE_DIR = "."   # root directory
OUTPUT_DIR = "analysis_output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

VALID_EXT = (".png", ".jpg", ".jpeg")

# =========================
# COLLECT DATA
# =========================
data = []

EXCLUDE_FOLDERS = ["venv", "site-packages", "__pycache__", "mpl-data"]

print("🔍 Scanning dataset folders...\n")

for root, dirs, files in os.walk(BASE_DIR):

    # skip unwanted folders
    if any(x in root for x in EXCLUDE_FOLDERS):
        continue

    if "images" in dirs:
        dataset_name = os.path.basename(root)
        image_dir = os.path.join(root, "images")

        image_files = [f for f in os.listdir(image_dir) if f.lower().endswith(VALID_EXT)]

        print(f"Processing {dataset_name}: {len(image_files)} images")

        for img_file in tqdm(image_files, leave=False):
            img_path = os.path.join(image_dir, img_file)

            try:
                with Image.open(img_path) as img:
                    width, height = img.size
                    fmt = img.format

                    data.append({
                        "dataset": dataset_name,
                        "width": width,
                        "height": height,
                        "format": fmt,
                        "aspect_ratio": width / height if height != 0 else 0
                    })

            except:
                continue

# =========================
# CREATE DATAFRAME
# =========================
df = pd.DataFrame(data)

print(f"\n✅ Total images analyzed: {len(df)}")

# =========================
# SAVE CSV
# =========================
df.to_csv(os.path.join(OUTPUT_DIR, "dataset_analysis.csv"), index=False)

# =========================
# AGGREGATIONS
# =========================
dataset_counts = df["dataset"].value_counts().reset_index()
dataset_counts.columns = ["dataset", "count"]

format_counts = df["format"].value_counts().reset_index()
format_counts.columns = ["format", "count"]

# =========================
# PLOTS (INTERACTIVE + MULTICOLOR)
# =========================

# 1. Dataset Distribution
fig1 = px.bar(
    dataset_counts,
    x="dataset",
    y="count",
    color="dataset",
    title="Images per Dataset"
)
fig1.write_html(os.path.join(OUTPUT_DIR, "dataset_distribution.html"))

# 2. Format Distribution
fig2 = px.pie(
    format_counts,
    names="format",
    values="count",
    title="Image Format Distribution"
)
fig2.write_html(os.path.join(OUTPUT_DIR, "format_distribution.html"))

# 3. Resolution Scatter
fig3 = px.scatter(
    df.sample(min(3000, len(df))),
    x="width",
    y="height",
    color="dataset",
    title="Width vs Height"
)
fig3.write_html(os.path.join(OUTPUT_DIR, "resolution_scatter.html"))

# 4. Width Distribution
fig4 = px.histogram(
    df,
    x="width",
    color="dataset",
    nbins=50,
    title="Width Distribution"
)
fig4.write_html(os.path.join(OUTPUT_DIR, "width_distribution.html"))

# 5. Height Distribution
fig5 = px.histogram(
    df,
    x="height",
    color="dataset",
    nbins=50,
    title="Height Distribution"
)
fig5.write_html(os.path.join(OUTPUT_DIR, "height_distribution.html"))

# 6. Aspect Ratio
fig6 = px.histogram(
    df,
    x="aspect_ratio",
    color="dataset",
    nbins=50,
    title="Aspect Ratio Distribution"
)
fig6.write_html(os.path.join(OUTPUT_DIR, "aspect_ratio.html"))

# 7. Box Plot
fig7 = px.box(
    df,
    x="dataset",
    y="width",
    color="dataset",
    title="Width Spread per Dataset"
)
fig7.write_html(os.path.join(OUTPUT_DIR, "boxplot_width.html"))

# 8. Heatmap (avg width/height)
pivot = df.groupby("dataset")[["width", "height"]].mean()

fig8 = go.Figure(data=go.Heatmap(
    z=pivot.values,
    x=["width", "height"],
    y=pivot.index
))
fig8.update_layout(title="Average Resolution Heatmap")
fig8.write_html(os.path.join(OUTPUT_DIR, "heatmap.html"))

# 9. Sorted datasets
fig9 = px.bar(
    dataset_counts.sort_values("count"),
    x="count",
    y="dataset",
    orientation="h",
    color="dataset",
    title="Datasets Sorted by Size"
)
fig9.write_html(os.path.join(OUTPUT_DIR, "sorted_datasets.html"))

# 10. Correlation
corr = df[["width", "height", "aspect_ratio"]].corr()

fig10 = go.Figure(data=go.Heatmap(
    z=corr.values,
    x=corr.columns,
    y=corr.columns
))
fig10.update_layout(title="Feature Correlation")
fig10.write_html(os.path.join(OUTPUT_DIR, "correlation.html"))

# =========================
# FINAL HTML REPORT
# =========================

html_content = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Dataset Analysis</title>
<style>
body { font-family: Arial; background:#0f172a; color:white; }
h1 { text-align:center; }
iframe { width:100%; height:500px; margin:20px 0; border:none; background:white; }
</style>
</head>
<body>

<h1>📊 Dataset Analysis Dashboard</h1>

<iframe src="dataset_distribution.html"></iframe>
<iframe src="format_distribution.html"></iframe>
<iframe src="resolution_scatter.html"></iframe>
<iframe src="width_distribution.html"></iframe>
<iframe src="height_distribution.html"></iframe>
<iframe src="aspect_ratio.html"></iframe>
<iframe src="boxplot_width.html"></iframe>
<iframe src="heatmap.html"></iframe>
<iframe src="sorted_datasets.html"></iframe>
<iframe src="correlation.html"></iframe>

</body>
</html>
"""

report_path = os.path.join(OUTPUT_DIR, "report.html")

with open(report_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"\n📊 Report generated: {report_path}")