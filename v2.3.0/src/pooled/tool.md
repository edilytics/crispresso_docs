# CRISPRessoPooled

CRISPRessoPooled is a utility to analyze and quantify targeted sequencing CRISPR/Cas9 experiments involving pooled amplicon sequencing libraries. One common experimental strategy is to pool multiple amplicons (e.g. a single on-target site plus a set of potential off-target sites) into a single deep sequencing reaction[^pooled]. CRISPRessoPooled demultiplexes reads from multiple amplicons and runs the CRISPResso utility with appropriate reads for each amplicon separately.

## Modes

This tool can run in 3 different modes:

- [Amplicons mode](amplicons_mode.md)
- [Genome mode](genome_mode.md)
- [Mixed mode (Amplicons + Genome)](mixed_mode.md)

### [CRISPRessoPooled Parameters](../parameters.md)

### [CRISPRessoPooled Examples](examples.md)

{{#include ./short_usage.md}}

[^pooled]: Briefly, genomic DNA samples for pooled applications can be prepared by first amplifying the target regions for each gene/target of interest with regions of 150-400bp depending on the desired coverage. In a second round of PCR, with minimized cycle numbers, barcode and adaptors are added. With optimization, these two rounds of PCR can be merged into a single reaction. These reactions are then quantified, normalized, pooled, and undergo quality control before being sequenced.
