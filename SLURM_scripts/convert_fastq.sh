#!/bin/bash
#SBATCH -p shared
#SBATCH -A YOUR_ALLOCATION
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH -t 08:00:00
#SBATCH --constraint=lustre
#SBATCH -J fastq_all9
#SBATCH -o sra_logs/fastq_all9.%j.out
#SBATCH -e sra_logs/fastq_all9.%j.err

# Converts the 9 .sra files to gzipped fastq.
# Before running plz make sure to check this on your end:
# change the YOUR_ALLOCATION above to your own account
# mkdir -p sra_logs  (make the folder beforehand as slurm won't make the folder for you)
# the .sra files must already be downloaded to
# sra_downloads/<SRR>/<SRR>.sra ( because the prefetch will put them here)
# go to your project folder with cd, and use: sbatch fastq_all9.sh to submit the job

set -e

module load cpu/0.17.3b
module load sratoolkit/2.10.9/rn4humf

ROOT=$SLURM_SUBMIT_DIR
OUTP=$ROOT/raw_fastq
TEMP=${SLURM_TMPDIR:-$ROOT/tmp}/job_$SLURM_JOB_ID
mkdir -p $OUTP $TEMP

SRRS="SRR2078801 SRR2078803 SRR2078805 SRR2078807 SRR2078809 SRR2078811 SRR2078819 SRR2078821 SRR2078823"

for SRR in $SRRS; do
    SRA=$ROOT/sra_downloads/$SRR/$SRR.sra
    FASTQ=$OUTP/$SRR.fastq

    # checking to see iif the gzip is already done
    if [ -s $FASTQ.gz ]; then
        gzip -t $FASTQ.gz
        echo "$SRR already converted and ready to be used"
        continue
    fi

    if [ ! -s $SRA ]; then
        echo "there is no sra file for $SRR at $SRA to use"
        exit 1
    fi

    echo "just started to convert the file $SRR on $(date)"
    fasterq-dump $SRA -e 4 -O $OUTP -t $TEMP

    if [ ! -s $FASTQ ]; then
        echo "if there is an error: fasterq-dump didn't make $FASTQ yet"
        exit 1
    fi

    # making gzip to save space and easy access
    gzip $FASTQ
    gzip -t $FASTQ.gz
    ls -lh $FASTQ.gz
done

echo "all 9 samples are finally done on $(date)"