# CRISPRessoCompare

CRISPRessoCompare is a utility for the comparison of a pair of CRISPResso analyses. CRISPRessoCompare produces a summary of differences between two conditions, for example a CRISPR treated and an untreated control sample (see figure below). Informative plots are generated showing the differences in editing rates and localization within the reference amplicon,

![Example figure for CRISPRessoCompare](1.Editing_comparison.png)

## CRISPRessoCompare Inputs

To run CRISPRessoCompare you must provide:

1. Two output folders generated with CRISPResso using the same reference amplicon and settings but on different datasets.
2. Optionally a name for each condition to use for the plots, and the name of the output folder.

### [CRISPRessoCompare Parameters](../parameters.md)

### [CRISPRessoCompare Examples](examples.md)

{{#include ./short_usage.md}}
