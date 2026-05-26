This repository contain scripts and basic utilisation help to create Figures and statistical analyses published in Scientific Data Journal.
The repository is divided into three sections: Gene_density_and_Wilcoxon_test (R scripts for Wilcoxon test and density heatmap (Fig 2a), Synteny_Circos (Circos script for figure 2b) and Fragmentation_Wilcoxon_figure (circos script for figure 2c).

(1) Gene_density_and_Wilcoxon_test
  - contains R script with internal help in .R and .txt format
  - contains input datasets gene density dataset (number of genes in 1 Mb windows) and sequence length of genomic blocks
  = output of this script is log-scaled heatmap for individual chromosome and statistical value for difference of sequence length of individual genomic blocks between subgenomes

(2) Synteny_Circos
  - contains configuration file in which all links to other used file needed for circos are included. Briefly, in the main directory are also files needed for karyotype, chromosomal genomic blocks colors (Highlights) and text (Blocks), and also links file for connections of multiple copy genes.
  - Figure subfolder - contains result of the circos figure generation
  - etc subfolder - contains all settings that are not specified in main configuration file (brewer palletes, colors, ticks, ideogram and houskeeping) and plot cofiguration file for three heatmaps positioned between ideograms and links in the figure
  - data subfolder - contains all input data and scripts needed for generation of files used for three heatmap traacks as well as colored links file and readme file with instruction

(3)  Fragmentation_Wilcoxon_figure
 - follows the same organisation of previous circos directory with exception of lack of links file and Blocks/Highlights file, which are not needed due to simplicity of the single-color ideograms and are instead coded in karyotype file
 - the other difference is the separation of plots file into individual files based on type of the plot in the etc subfolder (do not change the z values inside any plot file cause it might result in turning part of the histogram to black and whice scale)
 -  subfolder data - contains all files visualised in the figure by plot configuration files in etc (preparation of these file are in nested subdirectoy Prapare_data)
    - subfolder Prepare_data - contains all scripts and input file needed to generate files for visualisation in data subfolder together with readme file with instruction
