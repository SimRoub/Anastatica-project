#!/usr/bin/env python3

from collections import defaultdict

WINDOW = 100_000  # 100 kb

files = {
    "multi-copy": "Synthenic_multi_copy.tsv",
    "single_copy": "Synthenic_single_copy.tsv",
    "remaining": "Non-synthenic.tsv"
}


def get_bin(start, window=WINDOW):
    return start // window


def process_file(filename):
    bins = defaultdict(lambda: defaultdict(int))
    chrom_bins = defaultdict(set)

    with open(filename) as f:
        for line in f:
            cols = line.strip().split("\t")
            if len(cols) < 4:
                continue

            chrom = cols[1]
            start = int(cols[2])

            b = get_bin(start)

            bins[chrom][b] += 1
            chrom_bins[chrom].add(b)

    return bins, chrom_bins


def write_output(name, bins, chrom_bins):
    out_file = f"{name}_100kb_bins.tsv"

    with open(out_file, "w") as out:

        out.write("chrom\tbin_start\tbin_end\tgene_count\n")

        for chrom in sorted(bins.keys()):
            for b in sorted(chrom_bins[chrom]):
                start = b * WINDOW
                end = start + WINDOW
                count = bins[chrom][b]

                out.write(f"{chrom}\t{start}\t{end}\t{count}\n")

    print(f"✔ Written: {out_file}")


def main():
    for name, file in files.items():
        bins, chrom_bins = process_file(file)
        write_output(name, bins, chrom_bins)


if __name__ == "__main__":
    main()