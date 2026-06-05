#!/usr/bin/env python3

import sys
from collections import defaultdict

# -------- INPUT FILES --------
links_file = "ana.homologs_pairs.tsv"
genes_file = "ana.genes.synorths"
output_file = "ana.homologs_pairs_no_close.tsv"

MIN_DIST = 300000
MIN_GENES = 50

# -------- LOAD GENE POSITIONS --------
genes_by_chr = defaultdict(list)
gene_index = {}

with open(genes_file) as f:
    for line in f:
        parts = line.strip().split()
        gene, chr_, start, end = parts[0], parts[1], int(parts[2]), int(parts[3])
        genes_by_chr[chr_].append((gene, start))

# sort genes per chromosome
for chr_ in genes_by_chr:
    genes_by_chr[chr_].sort(key=lambda x: x[1])
    for i, (gene, _) in enumerate(genes_by_chr[chr_]):
        gene_index[gene] = (chr_, i)

# -------- FILTER LINKS --------
with open(links_file) as f, open(output_file, "w") as out:
    header = f.readline()
    out.write(header)

    for line in f:
        parts = line.strip().split()
        
        g1, chr1, s1, e1 = parts[0], parts[1], int(parts[2]), int(parts[3])
        g2, chr2, s2, e2 = parts[4], parts[5], int(parts[6]), int(parts[7])

        # midpoint distance
        mid1 = (s1 + e1) / 2
        mid2 = (s2 + e2) / 2
        dist = abs(mid2 - mid1)

        # interchrom → keep if distance condition irrelevant
        if chr1 != chr2:
            if dist >= MIN_DIST:
                out.write(line)
            continue

        # same chromosome → check gene count
        if g1 not in gene_index or g2 not in gene_index:
            continue

        chr_, i1 = gene_index[g1]
        _, i2 = gene_index[g2]

        genes_between = abs(i2 - i1) - 1

        if dist >= MIN_DIST and genes_between >= MIN_GENES:
            out.write(line)