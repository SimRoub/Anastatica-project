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
# robust file reader
# --------------------------------------------------

def safe_read(file):
    encodings = ["utf-8", "utf-8-sig", "cp1250", "latin1"]

    for enc in encodings:
        try:
            return pd.read_csv(
                file,
                sep=r"\s+",
                encoding=enc,
                engine="python"
            )
        except UnicodeDecodeError:
            continue

    # fallback
    return pd.read_csv(
        file,
        sep=r"\s+",
        encoding="latin1",
        engine="python",
        encoding_errors="replace"
    )

# --------------------------------------------------
# circos binning
# --------------------------------------------------

def make_circos_bins(df, output_file):

    # safety check
    required_cols = {"GB", "ack_pos"}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"Missing columns: {required_cols - set(df.columns)}")

    results = []

    for block in df["GB"].unique():

        if block not in block_lengths:
            print(f"WARNING: unknown block {block}")
            continue

        block_df = df[df["GB"] == block]

        block_len = block_lengths[block]
        n_bins = math.ceil(block_len / 100)

        for i in range(n_bins):

            start = i * 100 + 1
            end = min((i + 1) * 100, block_len)

            count = ((block_df["ack_pos"] >= start) &
                     (block_df["ack_pos"] <= end)).sum()

            if (end - start + 1) == 100:
                value = count
            else:
                value = round((count / (end - start + 1)) * 100)

            results.append([block, start, end, value])

    out = pd.DataFrame(results, columns=["block", "start", "end", "value"])

    out.to_csv(output_file, sep="\t", index=False, header=False, encoding="utf-8")

# --------------------------------------------------
# main
# --------------------------------------------------

input_files = [
    "Subgenome_1.tsv",
    "Subgenome_2.tsv",
    "KL_Alpha.tsv",
    "KL_Beta.tsv"
]

for file in input_files:

    print("Processing:", file)

    df = safe_read(file)

    print("Columns detected:", df.columns.tolist())

    output_name = Path(file).stem + "_circos.tsv"

    make_circos_bins(df, output_name)

    print("Done:", output_name)