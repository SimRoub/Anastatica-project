##### Activating necessary packages
library(tidyverse)
library(ggplot2)

##### Logaritmic gene density

### Load data
gene.density.1MB <- read_tsv(
  "gene_counts_1MB.bed",
  col_names = c("chr", "start", "end", "genes")
)

### Create heatmaps separately for every chromosome - repeat for every chromosome (example with chromosome 1)
# Convert gene density into log
gene.density.1MB$log <- log1p(gene.density.1MB$genes)

# Filter only chromosome 1
gene.density.chrom.01 <- gene.density.1MB %>%
  filter(chr == "Chr01")

# Create limits for heatmap
lims <- quantile(gene.density.1MB$log, c(0.01, 0.95))

# Create heatmap file
Chr01_log <- ggplot(gene.density.chrom.01,
                    aes(x = start / 1e6,
                        y = 1,
                        width = (end - start) / 1e6,
                        height = 1,
                        fill = log)) +
  
  geom_tile() +
  
  scale_fill_viridis_c(
    name = "log(Genes / Mb)",
    limits = lims,          
    oob = scales::squish     
  ) +
  
  scale_y_continuous(limits = c(0.5, 1.5), expand = c(0, 0)) +
  
  theme_bw() +
  theme(
    axis.text.y  = element_blank(),
    axis.ticks.y = element_blank()
  ) +
  
  labs(x = "Position (Mb)", y = NULL)

# Save final heatmap picture
ggsave("Chr01_gene.density_log_1Mb.svg", Chr01_log, width = 8, height = 2)


##### Wilcoxon test for length between genomic blocks
# Load data
library(readxl)
Sub_distribution_GB <- read_excel("GB_length_input.xlsx")

# Prepare fold change (FC) number
Sub_distribution_GB$FC <- Sub_distribution_GB$Sub1/Sub_distribution_GB$Sub2
Sub_distribution_GB_no_KL <- Sub_distribution_GB[-11,] # In my analysis I had to remove Gb Kl 

# Run the test
wilcox.test(Sub_distribution_GB_no_KL$FC, mu = 1, alternative = "two.sided")

