#!/bin/bash
#SBATCH -p shared
#SBATCH -A YOUR_ALLOCATION
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH -t 02:00:00
#SBATCH --constraint=lustre
#SBATCH -J salmon_index
#SBATCH -o sra_logs/salmon_index.%j.out
#SBATCH -e sra_logs/salmon_index.%j.err

# Building the salmon index form the GENCODE vM39 mouse
# Before running plz make sure to check this on your end:
# change the YOUR_ALLOCATION above to your own account
# mkdir -p sra_logs  (make the folder beforehand as slurm won't make the folder for you)
# go to your project folder with cd, and use: sbatch salmon_index.sh to submit the job
# internet is needed to download the reference mouse

set -e

module purge
module load cpu/0.15.4
module load gcc/9.2.0
module load salmon/0.14.1

ROOT=$SLURM_SUBMIT_DIR
SREF=$ROOT/mouse_reference
SINDEX=$ROOT/salmon_findex
mkdir -p $SREF

URL=https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M39
FA=gencode.vM39.transcripts.fa.gz
GTF=gencode.vM39.chr_patch_hapl_scaff.annotation.gtf.gz

# downloading the transcripts and annotation
# -c will let it resume if there was a problem and have to rerun
wget -c -P $SREF $URL/$FA
wget -c -P $SREF $URL/$GTF

# making sure both are fine and ready to proceed
gzip -t $SREF/$FA
gzip -t $SREF/$GTF
echo "Finally the reference was downloaded on $(date)"

salmon index -t $SREF/$FA -i $SINDEX --gencode -k 31 -p 4

echo "Salmon_index is finally finished on $(date)"