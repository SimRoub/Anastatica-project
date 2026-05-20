import pandas as pd
import math
from pathlib import Path

# --------------------------------------------------
# genomic block lengths
# --------------------------------------------------

block_lengths = {
    "A": 2414,
    "B": 1962,
    "C": 1332,
    "D": 957,
    "E": 2019,
    "F": 3156,
    "G": 783,
    "H": 921,
    "I": 1257,
    "J": 2238,
    "KL": 718,
    "MN": 2637,
    "O": 717,
    "P": 614,
    "Q": 739,
    "R": 2568,
    "S": 901,
    "T": 537,
    "U": 3087,
    "V": 732,
    "W": 1635,
    "X": 878
}

# --------------------------------------------------
# input files
# --------------------------------------------------

input_files = [
    "Subgenome_1.tsv",
    "Subgenome_2.tsv",
    "KL_Alpha.tsv",
    "KL_Beta.tsv"
]

# --------------------------------------------------
# functions
# --------------------------------------------------

def make_circos_bins(df, output_file):

    results = []

    # preserve block order as in the file
    for block in df["GB"].unique():

        # safeguard against errors
        if block not in block_lengths:
            print(f"Unknown block: {block}")
            continue

        block_df = df[df["GB"] == block].copy()

        # block length
        block_len = block_lengths[block]

        # number of bins
        n_bins = math.ceil(block_len / 100)

        for i in range(n_bins):

            start = i * 100 + 1
            end = min((i + 1) * 100, block_len)

            # number of genes in the bin
            count = (
                (block_df["ack_pos"] >= start) &
                (block_df["ack_pos"] <= end)
            ).sum()

            # standard bin
            if (end - start + 1) == 100:
                value = count

            # last truncated bin
            else:
                bin_size = end - start + 1
                value = round((count / bin_size) * 100)

            results.append([block, start, end, value])

    # save output
    out_df = pd.DataFrame(
        results,
        columns=["block", "start", "end", "value"]
    )

    out_df.to_csv(
        output_file,
        sep="\t",
        header=False,
        index=False
    )

# --------------------------------------------------
# execution
# --------------------------------------------------

for file in input_files:

    print(f"Computing: {file}")

    df = pd.read_csv(file, sep=r"\s+")

    output_name = Path(file).stem + "_circos.tsv"

    make_circos_bins(df, output_name)

    print(f"Finish: {output_name}")