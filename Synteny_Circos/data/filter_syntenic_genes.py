#!/usr/bin/env python3
## ------------------------------------------------------------
## Partition genes into:
## 1) multi_copy.tsv
## 2) single_copy.tsv
## 3) remaining.tsv
## PRIORITY:
## multi-copy > single-copy > remaining
## Only the first 4 columns are preserved:
## geneID chromosome start end
## The script also reports statistics:
## - number of rows
## - number of unique genes
## ------------------------------------------------------------

from collections import Counter

## -------------------------
## input files
## -------------------------

genes_file = "ana.genes.synorths"  # genes position
single_file = "ana.single_copy.liberal.list"  # list of single-copy syntenic genes
multi_file = "ana.homologs_pairs.tsv"  # position of intragenomic syntenic gene pairs

## -------------------------
## load single-copy genes
## -------------------------

single = set()
with open(single_file) as f:
    for line in f:
        gene = line.strip()
        single.add(gene)

## -------------------------
## load multi-copy genes
## (columns 1 and 5)
## -------------------------

multi = set()
multi_rows = 0
with open(multi_file) as f:
    for line in f:
        cols = line.strip().split("\t")
        if len(cols) < 5:
            continue
        multi.add(cols[0])
        multi.add(cols[4])
        multi_rows += 1

## -------------------------
## input file statistics
## -------------------------

input_genes = set()
input_rows = 0
with open(genes_file) as f:
    for line in f:
        cols = line.strip().split("\t")
        if not cols:
            continue
        gene = cols[0]
        input_genes.add(gene)
        input_rows += 1

## -------------------------
## output statistics
## -------------------------

stats = Counter()
multi_genes = set()
single_genes = set()
remaining_genes = set()

## -------------------------
## gene partitioning
## ------------------------------------------------------------

with open(genes_file) as f, \
     open("multi_copy.tsv", "w") as p, \
     open("single_copy.tsv", "w") as s, \
     open("remaining.tsv", "w") as r:

    for line in f:
        cols = line.strip().split("\t")
        if len(cols) < 4:
            continue

        gene = cols[0]
        out_line = "\t".join(cols[:4]) + "\n"

        # priority: multi-copy > single-copy > remaining
        if gene in multi:
            p.write(out_line)
            stats['multi_rows'] += 1
            multi_genes.add(gene)

        elif gene in single:
            s.write(out_line)
            stats['single_rows'] += 1
            single_genes.add(gene)

        else:
            r.write(out_line)
            stats['remaining_rows'] += 1
            remaining_genes.add(gene)

## -------------------------
## print statistics
## -------------------------

print("\n==============================")
print("INPUT STATISTICS")
print("==============================")

print(f"Genes in input:")
print(f" rows : {input_rows}")
print(f" unique genes : {len(input_genes)}")

print()

print(f"Genes in single-copy list:")
print(f" unique genes : {len(single)}")

print()

print(f"Genes in multi-copy pairs:")
print(f" pairs : {multi_rows}")
print(f" unique genes : {len(multi)}")

print("\n==============================")
print("OUTPUT STATISTICS")
print("==============================")

print("multi_copy.tsv")
print(f" rows : {stats['multi_rows']}")
print(f" unique genes : {len(multi_genes)}")

print()

print("single_copy.tsv")
print(f" rows : {stats['single_rows']}")
print(f" unique genes : {len(single_genes)}")

print()

print("remaining.tsv")
print(f" rows : {stats['remaining_rows']}")
print(f" unique genes : {len(remaining_genes)}")

print()

total_output = (
    len(multi_genes)
    + len(single_genes)
    + len(remaining_genes)
)

print()
print("CHECK")
print()

print(f"Total unique input genes : {len(input_genes)}")
print(f"Total unique output genes: {total_output}")

if total_output == len(input_genes):
    print("OK: all genes were partitioned without loss.")
else:
    print("WARNING: counts do not match!")