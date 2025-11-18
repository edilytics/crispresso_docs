# CRISPRessoWGS

CRISPRessoWGS is a utility for the analysis of genome editing experiment from whole genome sequencing (WGS) data. CRISPRessoWGS allows exploring any region of the genome to quantify targeted editing or potentially off-target effects. The intended use case for CRISPRessoWGS is the analysis of targeted regions, and WGS reads from those regions will be realigned using CRISPResso's alignment aligorithm for more accurate genome editing quantification. To scan the entire genome for mutations [VarScan](http://dkoboldt.github.io/varscan/) or [MuTect](https://github.com/broadinstitute/mutect) are more suitable, and identified regions can be analyzed and visualized using CRISPRessoWGS.

## CRISPRessoWGS Inputs

To run CRISPRessoWGS you must provide:

A genome aligned BAM file. To align reads from a WGS experiment to the genome there are many options available, we suggest using either [Bowtie2](http://bowtie-bio.sourceforge.net/bowtie2/) or [BWA](http://bio-bwa.sourceforge.net/).

A FASTA file containing the reference sequence used to align the reads and create the BAM file (the reference files for the most common organism can be download from UCSC: <http://hgdownload.soe.ucsc.edu/downloads.md>. Download and uncompress only the file ending with `.fa.gz`, for example for the last version of the human genome download and uncompress the file `hg38.fa.gz`)

[Descriptions file (`--region_file`)](../parameters.md#region-file) containing the coordinates of the regions to analyze and some additional information. In particular, this file is a tab delimited text file with up to 7 columns (4 required):

- `chr_id`: chromosome of the region in the reference genome.

- `bpstart`: start coordinate of the region in the reference genome.

- `bpend`: end coordinate of the region in the reference genome.

- `REGION_NAME`: an identifier for the region (must be unique).

- `sgRNA_SEQUENCE` (OPTIONAL): sgRNA sequence used for this genomic segment without the PAM sequence. If not available, enter NA.

- `EXPECTED_SEGMENT_AFTER_HDR` (OPTIONAL): expected genomic segment sequence in case of HDR. If more than one, separate by commas and not spaces. If not available, enter NA.

- `CODING_SEQUENCE` (OPTIONAL): Subsequence(s) of the genomic segment corresponding to coding sequences. If more than one, separate by commas and not spaces. If not available, enter NA.

### [CRISPRessoWGS Parameters](../parameters.md)

### [CRISPRessoWGS Examples](examples.md)

{{#include ./short_usage.md}}
