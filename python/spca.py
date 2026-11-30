import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
import sys

if len(sys.argv) > 1:
    project_dir = sys.argv[1]
else:
    project_dir = os.environ.get("PROJECT_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

output_dir = os.path.join(project_dir, "python_analysis")

# reading the tpm file and sample groups
tpm = pd.read_csv(os.path.join(output_dir, "salmon_tpm_matrix.csv"), index_col=0)
sgroup = pd.read_csv(os.path.join(output_dir, "sample_groups.csv"))

# Keeping the samples in the correct order
tpm_sam = sgroup["Sample"].tolist()
tpm = tpm[tpm_sam]

# Removing transcripts with very low TPM values
tpm = tpm[(tpm >= 1).sum(axis=1) >= 2]

# Log transforming the TPM values
tpm_log = np.log2(tpm + 1)

# Selecting the 2000 transcripts with the most variation
tpm_var = tpm_log.var(axis=1)
top_2000 = tpm_var.nlargest(2000).index

# PCA needs samples as rows
pca_data = tpm_log.loc[top_2000].T

# Running PCA
pca = PCA(n_components=2)
pca_result = pca.fit_transform(pca_data)

# Saving my PCA results
pca_table = pd.DataFrame(pca_result, columns=["PC1", "PC2"])
pca_table["Sample"] = tpm_sam
pca_table["Group"] = sgroup["Group"]

pca_table.to_csv(os.path.join(output_dir, "pca_results.csv"), index=False)

# Calculating the variation explained by PCA
pca_var = pca.explained_variance_ratio_ * 100

# Making the PCA plot with pastel colors
plt.figure(figsize=(8, 6))

sham = pca_table[pca_table["Group"] == "PBS_Sham"]
phx = pca_table[pca_table["Group"] == "PBS_PHx"]
aso = pca_table[pca_table["Group"] == "ASO1_PHx"]

plt.scatter(sham["PC1"], sham["PC2"],
            color=plt.cm.Pastel1(0), label="PBS/Sham", s=100)

plt.scatter(phx["PC1"], phx["PC2"],
            color=plt.cm.Pastel1(1), label="PBS/PHx", s=100)

plt.scatter(aso["PC1"], aso["PC2"],
            color=plt.cm.Pastel1(2), label="ASO1/PHx", s=100)

# Adding the sample numbers next to each point
for i in range(len(tpm_sam)):
    plt.annotate(tpm_sam[i][-4:],
                 (pca_result[i, 0], pca_result[i, 1]),
                 fontsize=8)

plt.xlabel("PC1 (" + str(round(pca_var[0], 1)) + "%)")
plt.ylabel("PC2 (" + str(round(pca_var[1], 1)) + "%)")
plt.title("PCA of Mouse Liver Regeneration RNA-seq Samples")
plt.legend()
plt.tight_layout()

# Saving my PCA plot
plt.savefig(os.path.join(output_dir, "sample_pca.png"), dpi=300)
plt.close()

print("PCA plot is finally done")
print("PC1 variation:", round(pca_var[0], 2), "%")
print("PC2 variation:", round(pca_var[1], 2), "%")
print("PCA plots is saved in the folder:", output_dir)
