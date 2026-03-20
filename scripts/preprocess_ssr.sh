#!/bin/bash
set -e

# Assume KRAIT outputs:
# ssr.tsv and SSR_PRIMER

cp ssr.tsv results/ssr/SSR

# Remove first column
cut -f2- ssr.tsv > results/ssr/ssr_noCol1.tsv

# Convert to BED
cp results/ssr/ssr_noCol1.tsv results/ssr/SSR.bed

# Keep required columns
cut -f1,2,3,4 results/ssr/SSR.bed > results/ssr/SSR_clean.bed

echo "[INFO] SSR preprocessing done"
