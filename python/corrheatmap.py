import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys

if len(sys.argv) > 1:
    project_dir = sys.argv[1]
else:
    project_dir = os.environ.get("PROJECT_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

output_dir = os.path.join(project_dir, "python_analysis")

# loading the TPM table and the sample list
tpm = pd.read_csv(os.path.join(output_dir, "salmon_tpm_matrix.csv"), index_col=0)
sgroup = pd.read_csv(os.path.join(output_dir, "sample_groups.csv"))

# putting the columns in the same order as the sample file
tpm_sam = sgroup["Sample"].tolist()
tpm = tpm[tpm_sam]

# dropping transcripts that are barely expressed
# (keep a transcript only if it has TPM >= 1 in at least 2 samples)
tpm = tpm[(tpm >= 1).sum(axis=1) >= 2]

# log2 transform (the +1 avoids taking the log of zero)
log_tpm = np.log2(tpm + 1)

# checking how similar the samples are to each other
corr = log_tpm.corr()

# saving the correlation table in a designated folder
corr.to_csv(os.path.join(output_dir, "sample_correlation.csv"))

# using short labels (like last 4 number) so the plot isn't crowded
labels = []
for s in tpm_sam:
    labels.append(s[-4:])

totsam = len(tpm_sam)

# making the heatmap plot
plt.figure(figsize=(8, 7))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")

plt.xticks(range(totsam), labels, rotation=45)
plt.yticks(range(totsam), labels)

# writing the correlation number inside each box on the heatmap plot
for i in range(totsam):
    for j in range(totsam):
        val = round(corr.iloc[i, j], 2)
        plt.text(j, i, val, ha="center", va="center", fontsize=8)

plt.title("Mouse Liver Regeneration RNA-seq Sample Correlation Heatmap")
plt.xlabel(" nine samples")
plt.ylabel("nine samples")
plt.tight_layout()
# saving the heatmap file we generated
plt.savefig(os.path.join(output_dir, "sample_correlation.png"), dpi=300)
plt.close()

print("Sample_correlation heatmap is finally done")
print("Heatmap is saved in the folder:", output_dir)
