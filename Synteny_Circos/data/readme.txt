### Input files
## ana.genes.synorths (input for synorths containing position of all Anastatica genes)
## ana.single_copy.liberal.list (list of all single-copy synthenic genes discovered in Anastatica)
## ana.homologs_pairs.tsv (file containing position of intragenomic homologous gene pairs)
## All the scripts are set for the names of my files. Change the the names of the input files in individual scripts according to your needs. 

# 1. Filter genes into multi-copy, single-copy and non-syntenic genes 
python filter_syntenic_genes.py 

# 2. Count number of genes in wanted window size (default 100Kb)
python count_in_windows.py

# 3. File ana.homologs_pairs.tsv already contain all information needed for creation of the link: extraction only of coloumn 2, 3, 4, 6, 7, 8 is neeeded for convertion into Circos format.
# Filter links that are too close and could be possible gene duplications for clearer figure (<300 Kb or < interupted by <50 genes)
python filter_links.py
# Create circos format of links
awk 'NR>1 {print $2, $3, $4, $6, $7, $8}' OFS=" " ana.homologs_pairs_no_close.tsv > circos.links 
## Here I provide script for the colorization of the links based on highlights file if the links connect GB with same colour (same ACK)
python colore_links_circos.py
