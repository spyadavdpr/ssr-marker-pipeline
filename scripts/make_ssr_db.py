#!/usr/bin/env python3

import csv
import sys

if len(sys.argv) != 4:
    print("Usage: python make_ssr_db.py <SSR.bed> <SSR_Final.tsv> <output.csv>")
    sys.exit()

ssr_file = sys.argv[1]
final_file = sys.argv[2]
out_file = sys.argv[3]

region_map = {}

with open(final_file) as f:
    for line in f:
        parts = line.strip().split("\t")
        if len(parts) < 6:
            continue

        key = (parts[0], parts[1], parts[2])
        region_map[key] = parts[5]

with open(out_file, "w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow([
        "id","chr","start","end","motif",
        "type","repeat","length","region"
    ])

    idx = 1

    with open(ssr_file) as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 8:
                continue

            key = (parts[0], parts[1], parts[2])

            writer.writerow([
                idx,
                parts[0],
                parts[1],
                parts[2],
                parts[3],
                parts[5],
                parts[6],
                parts[7],
                region_map.get(key, "Non-coding")
            ])

            idx += 1

print("[SUCCESS] SSR DB created")
