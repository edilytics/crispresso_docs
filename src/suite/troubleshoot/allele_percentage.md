## Why are the allele percentages in my Allele Plot different than the values in the accompanying Allele Table?

### The Problem

You may have noticed that the allele percentages and counts in your allele plot (`9.Alleles_frequency_table_around_gRNA.pdf`) don't exactly match the values reported in the accompanying data table (`Alleles_frequency_table_around_gRNA.txt`). This is due to some differences in collapsing alleles for visualization, and can sometimes arise when you provide multiple guides or your quantification window is larger than your plotting window size.

### Quick Solution

If you want to have the values on the allele plot match the values in the allele table, you can run CRISPResso with the parameter `--expand_allele_plots_by_quantification`. However, to understand why this isn't the default behavior, and why the numbers in your allele plot don't exactly match the numbers in your allele table, read on.

### Explanation

When alleles are reported in the Alleles_frequency_table_around_gRNA.txt file, alleles are defined by:

1. the aligned read sequence around the gRNA cut site (default 20bp up- and downstream from the cut site),
2. the aligned reference sequence around the cut site,
3. whether the read is edited,
4. the number of inserted bases in the quantification window
5. the number of deleted bases in the quantification window, and
6. the number of substitutions in the quantification window.


When alleles are plotted, alleles collapsed based only on the read sequence and the reference sequence (1 and 2 above). This collapses several alleles that might otherwise have different values for the other properties (3-6 above). For this reason, the numbers in the allele plot are always the same or greater than the values in the allele table (because the allele table has un-collapsed alleles that are summed together in the allele plot). We chose to do this because the allele plot doesn't represent the other properties (3-6 above), so it could be considered misleading or confusing to plot two alleles with the same sequence on two different rows in the plot.

### Verification

You can verify the allele plot counts by collapsing the alleles in the allele table by sequence using the following code. Replace the `Alleles_frequency_table_around_gRNA.txt` file with the path to your allele table.

```
# Read in the allele frequency table
import pandas as pd
df = pd.read_csv('Alleles_frequency_table_around_gRNA.txt',sep="\t")

# Examine the allele frequencies
df.head()

# Now, collapse by the Aligned_Sequence and Reference Sequence
df_to_plot = df.groupby(['Aligned_Sequence', 'Reference_Sequence']).sum().reset_index()
df_to_plot.sort_values(by=['#Reads', 'Aligned_Sequence', 'Reference_Sequence'], inplace=True, ascending=[False, True, True])

# These allele counts should exactly match the values on the plot.
df_to_plot.head()
```

