#!/bin/bash
set -e

GFF="data/annotation.gff3"

# Extract gene coordinates
awk -F'\t' '$3=="gene"{print $1"\t"$4"\t"$5}' $GFF > results/ssr/GFF.bed

# Intersect
bedtools intersect \
-a results/ssr/SSR_clean.bed \
-b results/ssr/GFF.bed \
-loj \
| awk 'BEGIN{OFS="\t"} {
    if ($8 != ".")
        print $1,$2,$3,$4,$8,"Coding";
    else
        print $1,$2,$3,$4,".","Non-coding";
}' > results/ssr/SSR_Final.tsv

# Remove duplicates
sort -u results/ssr/SSR_Final.tsv > results/ssr/SSR_Final_clean.tsv

echo "[INFO] SSR annotation complete"
