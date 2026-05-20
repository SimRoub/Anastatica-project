import pandas as pd

## load data

df = pd.read_csv("gene_with_ack_position.tsv", sep="\t")

## -------------------------
## standard blocks (without KL)
## -------------------------

non_kl = df[df["GB"] != "KL"]

sg1 = non_kl[non_kl["subgenome"] == "Subgenome_1"]
sg2 = non_kl[non_kl["subgenome"] == "Subgenome_2"]

sg1.to_csv("Subgenome_1.tsv", sep="\t", index=False)
sg2.to_csv("Subgenome_2.tsv", sep="\t", index=False)

## -------------------------
## KL blocks separately
## -------------------------

kl = df[df["GB"] == "KL"].copy()

kl_alpha = kl[kl["subgenome"] == "Subgenome_1"].copy()
kl_beta = kl[kl["subgenome"] == "Subgenome_2"].copy()

## rename values

kl_alpha["subgenome"] = "Alpha"
kl_beta["subgenome"] = "Beta"

## save outputs

kl_alpha.to_csv("KL_Alpha.tsv", sep="\t", index=False)
kl_beta.to_csv("KL_Beta.tsv", sep="\t", index=False)