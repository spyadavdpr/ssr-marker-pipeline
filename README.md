# SSR Marker Identification and Primer Design Pipeline

## Overview
This repository provides a complete and reproducible pipeline for identifying Simple Sequence Repeat (SSR) markers and designing primers from genomic or transcriptomic data.

The workflow integrates SSR detection, annotation, primer design, and validation into a single streamlined pipeline.

---

## Workflow

1. SSR identification using KRAIT  
2. Preprocessing and formatting of SSR data  
3. Genomic annotation (coding vs non-coding regions)  
4. SSR database construction  
5. Primer database construction  
6. Primer validation:
   - BLAST (short sequence alignment)
   - ePCR (in silico PCR)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ssr-marker-pipeline.git
cd ssr-marker-pipeline
pip install -r requirements.txt
```

---

##  Usage

Run the complete pipeline:

```bash
bash workflows/run_pipeline.sh
```

---

## Outputs

The pipeline generates the following outputs:

- SSR_DATABASE.csv → Annotated SSR markers  
- SSR_primer_db.csv → Primer information  
- blast.tsv → BLAST validation results  
- epcr_out.txt → ePCR validation results  

---

## Methodology

- SSR markers are identified using KRAIT  
- Genomic regions are classified using BEDTools intersection with GFF annotation  
- Primers are designed and validated using:
  - BLAST (short alignment mode)
  - ePCR (allowing up to 1 mismatch)

---

## Reproducibility

- Modular scripts for each step  
- Clear input/output structure  
- Fully automated workflow  
- No hardcoded paths  

---

## Repository Structure

```
ssr-marker-pipeline/
├── data/
├── results/
├── scripts/
├── workflows/
├── README.md
├── requirements.txt
└── LICENSE
```

---

## License

This project is licensed under the MIT License.

---

## Citation

If you use this pipeline in your research, please cite:

[Your Name et al., Year]  
Title of your paper  
Journal / Preprint  

---

## Acknowledgment

This pipeline builds upon widely used bioinformatics tools including KRAIT, BEDTools, BLAST, and ePCR. We acknowledge their developers for making these tools available to the community.

---

## Note

This repository is designed to be simple, reproducible, and suitable for research and publication purposes.
