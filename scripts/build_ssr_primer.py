#!/usr/bin/env python3

import sys
import csv
import re

# -------------------------------
# USAGE CHECK
# -------------------------------
if len(sys.argv) != 4:
    print("Usage: python build_ssr_primer.py <SSR_FILE> <PRIMER_FILE> <OUT_CSV>")
    sys.exit(1)

ssr_file = sys.argv[1]
primer_file = sys.argv[2]
out_csv = sys.argv[3]

# -------------------------------
# LOAD SSR DATA
# -------------------------------
ssr_data = {}

with open(ssr_file) as f:
    for line in f:
        if not line.strip():
            continue

        p = line.strip().split()

        # Expected minimum columns from KRAIT SSR output
        if len(p) < 9:
            continue

        ssr_key = p[0]

        ssr_data[ssr_key] = {
            "sequence": p[1],
            "start": int(p[2]),
            "end": int(p[3]),
            "standard": p[4],
            "motif": p[5],
            "type": p[6],
            "repeat": p[7],
            "length": p[8]
        }

print(f"[INFO] Loaded {len(ssr_data)} SSR entries")

# -------------------------------
# EXTRACT SSR KEY FROM PRIMER ID
# Example: ssr-1-106918 → 106918
# -------------------------------
def get_ssr_key(ssr_id):
    match = re.search(r"ssr-\d+-(\d+)", ssr_id)
    if not match:
        return None
    return match.group(1)

# -------------------------------
# BUILD DATABASE
# -------------------------------
with open(out_csv, "w", newline="") as out:
    writer = csv.writer(out)

    writer.writerow([
        "id","ssr_key","sequence","standard","motif",
        "type","repeat","start","end","length",
        "entry","product_size",
        "forward_primer","tm1","gc1","stability1",
        "reverse_primer","tm2","gc2","stability2"
    ])

    row_id = 1

    with open(primer_file) as f:
        for line in f:
            if not line.strip():
                continue

            p = line.strip().split()

            # Ensure proper format
            if len(p) < 16:
                continue

            ssr_key = get_ssr_key(p[1])
            if ssr_key is None:
                continue

            if ssr_key not in ssr_data:
                continue

            s = ssr_data[ssr_key]

            writer.writerow([
                row_id,
                ssr_key,
                s["sequence"],
                s["standard"],
                s["motif"],
                s["type"],
                s["repeat"],
                s["start"],
                s["end"],
                s["length"],
                p[2],   # entry
                p[3],   # product size
                p[7],   # forward primer
                p[4],   # tm1
                p[5],   # gc1
                p[6],   # stability1
                p[11],  # reverse primer
                p[8],   # tm2
                p[9],   # gc2
                p[10]   # stability2
            ])

            row_id += 1

print(f"[SUCCESS] Primer database created: {out_csv}")
