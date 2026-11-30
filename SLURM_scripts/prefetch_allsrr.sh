#!/bin/bash
#SBATCH -p shared
#SBATCH -A YOUR_ALLOCATION
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH -t 06:00:00
#SBATCH --constraint=lustre
#SBATCH -J prefetch_all9
#SBATCH -o sra_logs/prefetch_all9.%j.out
#SBATCH -e sra_logs/prefetch_all9.%j.err

# Downloading all the 9 .sra files with prefetch SRA toolkit
# Before running plz make sure to check this on your end:
# change the YOUR_ALLOCATION above to your own account
# mkdir -p sra_logs  (make the folder beforehand as slurm won't make the folder for you)
# internet is needed to download the files

set -eo pipefail

module purge
module load cpu/0.17.3b
module load sratoolkit/2.10.9/rn4humf

ROOT=$SLURM_SUBMIT_DIR
SRA_ALL=$ROOT/sra_downloads
mkdir -p $SRA_ALL

SRRS="SRR2078801 SRR2078803 SRR2078805 SRR2078807 SRR2078809 SRR2078811 SRR2078819 SRR2078821 SRR2078823"

echo "just started running the 9 srrs on $(hostname) on $(date)"

# stopping the error if the module didn't give us the prefetch
if ! command -v prefetch > /dev/null; then
    echo "the prefetch toolkit is not found, plz check the modules"
    exit 1
fi

for SRR in $SRRS; do
    echo "just started downloading the $SRR on $(date)"
    prefetch $SRR -O $SRA_ALL/$SRR
    echo "Finally done with all the $SRR downloads"
done

echo " everything from the 9 samples are downloaded on $(date)"