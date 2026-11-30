#!/bin/bash
#SBATCH -p shared
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH -t 48:00:00
#SBATCH --constraint=lustre
#SBATCH -J salmon_all9
#SBATCH -o sra_logs/salmon_all9.%j.out
#SBATCH -e sra_logs/salmon_all9.%j.err

set -e

module purge
module load cpu/0.15.4
module load gcc/9.2.0
module load salmon/0.14.1

# running this from sbatch salmon_all9.sh project folder
ROOT=$SLURM_SUBMIT_DIR
FASTQ_DIR=$ROOT/raw_fastq
SINDEX=$ROOT/salmon_findex
OUTF=$ROOT/salmon_quan
mkdir -p $OUTF

SRRS="SRR2078801 SRR2078803 SRR2078805 SRR2078807 SRR2078809 SRR2078811 SRR2078819 SRR2078821 SRR2078823"

# making sure it exists early if the index is missing
if [ ! -d $SINDEX ]; then
    echo "there was no salmon index file found at $SINDEX"
    exit 1
fi

for SRR in $SRRS; do
    FASTQ=$FASTQ_DIR/$SRR.fastq.gz

    if [ ! -s $FASTQ ]; then
        echo " there is a missing fastq file in the $SRR"
        exit 1
    fi

    echo "Just starting the $SRR on $(date)"

    # single-end reads, so fldMean/fldSD have to be set by hand
    salmon quant -i $SINDEX -l A -r $FASTQ --validateMappings --fldMean 200 --fldSD 80 -p 4 -o $OUTF/$SRR

    echo "Finally finished with the $SRR on $(date)"
done

echo "All 9 samples are finally done"