# This script combines the TPM values from Salmon (quant.sf files)
# for all 9 samples into one matrix, and saves a sample-to-group table.
import os
import sys
import pandas as pd

if len(sys.argv) > 1:
    project_dir = sys.argv[1]
else:
    project_dir = os.environ.get("PROJECT_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Where the Salmon results are stored
salmon_dir = os.path.join(project_dir, "salmon_quan")

# Where I want to save the results from this script
output_dir = os.path.join(project_dir, "python_analysis")

# Make the output folder if it doesn't exist yet
os.makedirs(output_dir, exist_ok=True)

# ---------- All the Samples ----------
# My 9 samples and which group each one belongs to
samples = {
    "SRR2078801": "PBS_Sham",
    "SRR2078803": "PBS_Sham",
    "SRR2078805": "PBS_Sham",
    "SRR2078807": "PBS_PHx",
    "SRR2078809": "PBS_PHx",
    "SRR2078811": "PBS_PHx",
    "SRR2078819": "ASO1_PHx",
    "SRR2078821": "ASO1_PHx",
    "SRR2078823": "ASO1_PHx",
}

print("already started the samples")

# ---------- Reading the Salmon files ----------
tpm_columns = []

for sample in samples:
    # Each sample has its own folder with a quant.sf file inside
    file_path = os.path.join(salmon_dir, sample, "quant.sf")

    # quant.sf is tab-separated file so using the transcript names ("Name") as the row labels
    data = pd.read_csv(file_path, sep="\t", index_col="Name")

    # Keeping only the TPM column
    tpm = data["TPM"]
    # Rename the column to the sample ID so we can tell samples apart later
    tpm.name = sample
    # Adding this sample's TPM values to the list
    tpm_columns.append(tpm)

    print("Done with reading the samples", sample, "and the transcripts are:" ,len(tpm))

# ---------- Building the TPM matrix ----------
# Putting all the samples side by side for easier(rows = transcripts, columns = samples)
# join="inner" will only keep the transcripts that are present in every sample
tpm_matrix = pd.concat(tpm_columns, axis=1, join="inner")

# Saving the matrix as a CSV file
matrix_file = os.path.join(output_dir, "salmon_tpm_matrix.csv")
tpm_matrix.to_csv(matrix_file)

# Making a small table with one row per sample with its group
# (useful for plots and comparisons later as i did in my project PCa, heatmap and correlation)
group_table = pd.DataFrame({
    "Sample": list(samples.keys()),
    "Group": list(samples.values()),
})

# Save the group table as a CSV file
samgroup_file = os.path.join(output_dir, "sample_groups.csv")
group_table.to_csv(samgroup_file, index=False)

# ---------- Summary ----------
print("finally Finished with the matrix")
print("----------------------------------------")
print("Samples combined are:", tpm_matrix.shape[1])
print("Files saved is saved as the following:")
print("TPM matrix file is in:", matrix_file)
print("Sample group file is in:", samgroup_file)
