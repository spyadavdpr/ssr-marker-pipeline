#!/bin/bash
set -e

# INPUT FILES
GENOME_FA="data/genome.fa"
TRANSCRIPTS="data/transcripts.fa"
GFF="data/annotation.gff3"

# OUTPUT DIRS
mkdir -p results/ssr results/primers results/validation

echo "==== Step 1: Preprocessing SSR ===="
bash scripts/preprocess_ssr.sh

echo "==== Step 2: Genomic annotation (coding vs non-coding) ===="
bash scripts/intersect_ssr.sh

echo "==== Step 3: Build SSR database ===="
python scripts/make_ssr_db.py results/ssr/SSR.bed results/ssr/SSR_Final_clean.tsv results/ssr/SSR_DATABASE.csv

echo "==== Step 4: Build primer database ===="
python scripts/build_ssr_primer.py results/ssr/SSR results/primers/SSR_PRIMER results/primers/SSR_primer_db.csv

echo "==== Step 5: Primer validation (BLAST + ePCR) ===="

blastn -task blastn-short \
-query results/primers/tmp.fa \
-db "$GENOME_FA" \
-outfmt "6 qseqid sseqid sstart send sstrand mismatch" \
-out results/validation/blast.tsv

ipcress --mismatch 1 results/primers/epcr_in.txt "$GENOME_FA" > results/validation/epcr_out.txt 2>&1

echo "==== PIPELINE COMPLETED SUCCESSFULLY ===="
