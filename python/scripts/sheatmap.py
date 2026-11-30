import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import sys

if len(sys.argv) > 1:
    project_dir = sys.argv[1]
else:
    project_dir = os.environ.get("PROJECT_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

output_dir = os.path.join(project_dir, "python_analysis")

# reading the tpm file and sample groups
tpm = pd.read_csv(os.path.join(output_dir, "salmon_tpm_matrix.csv"), index_col=0)
sgroup = pd.read_csv(os.path.join(output_dir, "sample_groups.csv"))

# keep samples in same group order
tpm_sam = sgroup["Sample"].tolist()
tpm = tpm[tpm_sam]

# remove transcripts with really low tpm
tpm = tpm[(tpm >= 1).sum(axis=1) >= 2]

# log2 transform
tpm_log = np.log2(tpm + 1)

# top 50 most variable transcripts
tpm_var = tpm_log.var(axis=1)
top_50 = tpm_var.nlargest(50).index
heat_data = tpm_log.loc[top_50]

# z-score for each transcript
heat_zscore = heat_data.sub(heat_data.mean(axis=1), axis=0)
heat_zscore = heat_zscore.div(heat_data.std(axis=1), axis=0)

# pastel colors for the heatmap
pastel = LinearSegmentedColormap.from_list(
    "pastel", ["#B3D7E8", "grey", "#F4B6C2"]
)

# making heatmap
plt.figure(figsize=(12, 10))

plt.imshow(heat_zscore, cmap=pastel, aspect="auto",
           vmin=-2, vmax=2)

plt.colorbar(label="Expression (z-score)")

# sample names on the x axis, transcripts on the y axis
plt.xticks(range(len(tpm_sam)), tpm_sam,
           rotation=45, ha="right")

plt.yticks(range(len(top_50)), top_50, fontsize=6)

# dashed lines between the three groups
plt.axvline(2.5, color="gray", linestyle="--")
plt.axvline(5.5, color="gray", linestyle="--")
plt.title("Expression of Top 50 Variable Transcripts across Samples")
plt.xlabel("Mouse Liver Regeneration RNA-seq Samples")
plt.ylabel("Variable Transcripts")
plt.tight_layout()

# saving the heatmap
plt.savefig(os.path.join(output_dir, "sample_heatmap.png"), dpi=300)
plt.close()
print("Heatmap plot is finally done")
print("Heatmap plot is saved in the folder:", output_dir)
