# CRISPRessoPooled

CRISPRessoPooled is a utility to analyze and quantify targeted sequencing CRISPR/Cas9 experiments involving pooled amplicon sequencing libraries. One common experimental strategy is to pool multiple amplicons (e.g. a single on-target site plus a set of potential off-target sites) into a single deep sequencing reaction (briefly, genomic DNA samples for pooled applications can be prepared by first amplifying the target regions for each gene/target of interest with regions of 150-400bp depending on the desired coverage. In a second round of PCR, with minimized cycle numbers, barcode and adaptors are added. With optimization, these two rounds of PCR can be merged into a single reaction. These reactions are then quantified, normalized, pooled, and undergo quality control before being sequenced). CRISPRessoPooled demultiplexes reads from multiple amplicons and runs the CRISPResso utility with appropriate reads for each amplicon separately.

## Modes

This tool can run in 3 different modes:

- [Amplicons mode](amplicons_mode.md)
- [Genome mode](#genome-mode)
- [Mixed mode (Amplicons + Genome)](#mixed-mode-amplicons--genome)

### Genome mode

In this mode the tool aligns each read to the best location in the genome. Then potential amplicons are discovered looking for regions with enough reads (the default setting is to have at least 1000 reads, but the parameter can be adjusted with the option [`--min_reads_to_use_region`](/suite/pooled/parameters.md#min_reads_to_use_region)). If a gene annotation file from UCSC is provided, the tool also reports the overlapping gene/s to the region. In this way it is possible to check if the amplified regions map to expected genomic locations and/or also to pseudogenes or other problematic regions. Finally CRISPResso is run in each region discovered.

To run the tool in this mode the user must provide:

- Paired-end reads (two files) or single-end reads (single file) in FASTQ format (fastq.gz files are also accepted)

- The full path of the reference genome in bowtie2 format (e.g. `/genomes/human_hg19/hg19`). Instructions on how to build a custom index or precomputed index for human and mouse genome assembly can be downloaded from the bowtie2 website: http://bowtie-bio.sourceforge.net/bowtie2/index.shtml.

- Optionally the full path of a gene annotations file from UCSC. The user can download this file from the UCSC Genome Browser (<http://genome.ucsc.edu/cgi-bin/hgTables?command=start>) selecting as table "knownGene", as output format "all fields from selected table" and as file returned "gzip compressed". (e.g. `/genomes/human_hg19/gencode_v19.gz`)

#### Genome Mode Output

The output of CRISPRessoPooled Genome mode consists of:

1. REPORT_READS_ALIGNED_TO_GENOME_ONLY.txt: this file contains the list of all the regions discovered, one per line with the following information:

  a. chr_id: chromosome of the region in the reference genome.

  b. bpstart: start coordinate of the region in the reference genome.

  c. bpend: end coordinate of the region in the reference genome.

  d. fastq_file: location of the fastq.gz file containing the reads mapped to the region.

  e. n_reads: number of reads mapped to the region.

  f. sequence: the sequence, on the reference genome for the region.

1. MAPPED_REGIONS (folder): this folder contains all the fastq.gz files for the discovered regions.

2. A set of folders with the CRISPResso report on the regions with enough reads.

3. SAMPLES_QUANTIFICATION_SUMMARY.txt: this file contains a summary of the quantification and the alignment statistics for each region analyzed (read counts and percentages for the various classes: Unmodified, NHEJ, point mutations, and HDR).

4. CRISPRessoPooled_RUNNING_LOG.txt: execution log and messages for the external utilities called.

This running mode is particularly useful to check for mapping artifacts or contamination in the library. In an optimal experiment, the list of the regions discovered should contain only the regions for which amplicons were designed.

### Mixed Mode (Amplicons + Genome)

In this mode, the tool first aligns reads to the genome and, as in the Genome mode, discovers aligning regions with reads exceeding a tunable threshold. Next it will align the amplicon sequences to the reference genome and will use only the reads that match both the amplicon locations and the discovered genomic locations, excluding spurious reads coming from other regions, or reads not properly trimmed. Finally CRISPResso is run using each of the surviving regions.

To run the tool in this mode the user must provide:

1. Paired-end reads (two files) or single-end reads (single file) in FASTQ format (fastq.gz files are also accepted)

2. A description file containing the amplicon sequences used to enrich regions in the genome and some additional information (as described in the Amplicons mode section).

3. The reference genome in bowtie2 format (as described in Genome mode section).

4. Optionally the gene annotations from UCSC (as described in Genome mode section).

#### Mixed Mode Output

The output of CRISPRessoPooled Mixed Amplicons + Genome mode consists of these files:

1. REPORT_READS_ALIGNED_TO_GENOME_AND_AMPLICONS.txt: this file contains the same information provided in the input description file, plus some additional columns:

  a. Amplicon_Specific_fastq.gz_filename: name of the file containing the raw reads recovered for the amplicon.

  b. n_reads: number of reads recovered for the amplicon.

  c. Gene_overlapping: gene/s overlapping the amplicon region.

  d. chr_id: chromosome of the amplicon in the reference genome.

  e. bpstart: start coordinate of the amplicon in the reference genome.

  f. bpend: end coordinate of the amplicon in the reference genome.

  g. Reference_Sequence: sequence in the reference genome for the region mapped for the amplicon.

2. MAPPED_REGIONS (folder): this folder contains all the fastq.gz files for the discovered regions.

3. A set of folders with the CRISPResso report on the amplicons with enough reads.

4. SAMPLES_QUANTIFICATION_SUMMARY.txt: this file contains a summary of the quantification and the alignment statistics for each region analyzed (read counts and percentages for the various classes: Unmodified, NHEJ, point mutations, and HDR).

5. CRISPRessoPooled_RUNNING_LOG.txt: execution log and messages for the external utilities called.

The Mixed mode combines the benefits of the two previous running modes. In this mode it is possible to recover in an unbiased way all the genomic regions contained in the library, and hence discover contaminations or mapping artifacts. In addition, by knowing the location of the amplicon with respect to the reference genome, reads not properly trimmed or mapped to pseudogenes or other problematic regions will be automatically discarded, providing the cleanest set of reads to quantify the mutations in the target regions with CRISPResso.

If the focus of the analysis is to obtain the best quantification of editing efficiency for a set of amplicons, we suggest running the tool in the Mixed mode. The Genome mode is instead suggested to check problematic libraries, since a report is generated for each region discovered, even if the region is not mappable to any amplicon (however, his may be time consuming). Finally the Amplicon mode is the fastest, although the least reliable in terms of quantification accuracy.

{{#include ./short_usage.md}}
