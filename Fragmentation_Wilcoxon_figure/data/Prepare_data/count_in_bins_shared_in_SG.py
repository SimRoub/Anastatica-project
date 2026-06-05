import pandas as pd
import math
from pathlib import Path

# --------------------------------------------------
# block lengths
# --------------------------------------------------

block_lengths = {
    "A": 2414, "B": 1962, "C": 1332, "D": 957,
    "E": 2019, "F": 3156, "G": 783,  "H": 921,
    "I": 1257, "J": 2238, "KL": 718, "MN": 2637,
    "O": 717,  "P": 614,  "Q": 739,  "R": 2568,
    "S": 901,  "T": 537,  "U": 3087, "V": 732,
    "W": 1635, "X": 878
}

# --------------------------------------------------
# safe reader
# --------------------------------------------------

def safe_read(file):
    encodings = ["utf-8", "utf-8-sig", "cp1250", "latin1"]

    for enc in encodings:
        try:
            return pd.read_csv(file, sep=r"\s+", encoding=enc, engine="python")
        except UnicodeDecodeError:
            continue

    return pd.read_csv(
        file,
        sep=r"\s+",
        encoding="latin1",
        engine="python",
        encoding_errors="replace"
    )

# --------------------------------------------------
# binning function
# --------------------------------------------------

def make_shared_bins(df, output_file):

    results = []

    for block in df["GB"].unique():

        if block not in block_lengths:
            print("WARNING unknown block:", block)
            continue

        block_df = df[df["GB"] == block]

        # pivot: position -> subgenomes present
        grouped = block_df.groupby("ack_pos")["subgenome"].apply(set)

        both = {pos for pos, sg in grouped.items() if len(sg) == 2}
        sg1 = {pos for pos, sg in grouped.items() if sg == {"Subgenome_1"}}
        sg2 = {pos for pos, sg in grouped.items() if sg == {"Subgenome_2"}}

        block_len = block_lengths[block]
        n_bins = math.ceil(block_len / 100)

        for i in range(n_bins):

            start = i * 100 + 1
            end = min((i + 1) * 100, block_len)

            both_count = sum(start <= p <= end for p in both)
            sg1_count = sum(start <= p <= end for p in sg1)
            sg2_count = sum(start <= p <= end for p in sg2)

            results.append([
                block,
                start,
                end,
                both_count,
                sg1_count,
                sg2_count
            ])

    out = pd.DataFrame(
        results,
        columns=["block", "start", "end", "both_SG", "SG1_only", "SG2_only"]
    )

    out.to_csv(output_file, sep="\t", index=False, header=False, encoding="utf-8")

# --------------------------------------------------
# run
# --------------------------------------------------

input_file = "gene_with_ack_position.tsv"

df = safe_read(input_file)

out_file = "circos_shared_bins.tsv"

make_shared_bins(df, out_file)

print("Done:", out_file)