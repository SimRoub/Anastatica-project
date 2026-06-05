## Input file for visualisation is gene_with_ack_position.tsv that contain every syntenic gene of Anastatica together with their corresponding genomic block, subgenome and position in ACK corresponding to homologous gene in Arabidopsis thaliana
# It is needed to change name of input files to your corresponding file names

# 1. Split all genes into subgenomes (for purpose of my research the GB KL is analysed seperately)
python Split_by_subgenomes.py

# 2. Count total number of genes in 100 genes bins for every file seperately with result in Circos format
## The results are an input for the line plot
python count_in_bins.py

# 3. Count genes and make summary table of syntenic genes occuring in both subgenomes at the same time (coloumn 4) and occuring in only one subgenome (coloumn 5 (SG1) and 6 (SG2)) based on ack position
## The output circos_shared_bins.tsv can be analysed by purpose of study (I have summed the number of genes occured only in one subgenome in excel)
python count_in_bins_shared_in_SG.py

# 4. To make inner circle Wilcoxon plot, it is needed to to count FC values (Fold change) across the lenghts of individual genomic blocks between subgenomes (for each GB SG1_length/SG2_length)
# Then generate color based on the value between blue (0) and red (2) and manually prepare highlights and text plot according to your result.