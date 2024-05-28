# CRISPResso

CRISPResso is a software pipeline designed to enable rapid and intuitive interpretation of genome editing experiments. A limited web implementation is available at: <http://crispresso2.pinellolab.org/> or <http://crispresso.com>.

Briefly, CRISPResso:

- Aligns sequencing reads to a reference sequence
- Quantifies insertions, mutations and deletions to determine whether a read is modified or unmodified by genome editing
- Summarizes editing results in intuitive plots and datasets

## How can you use CRISPResso?

CRISPResso can be used to analyze genome editing outcomes using cleaving nucleases (e.g. Cas9 or Cpf1) or noncleaving nucleases (e.g. base editors). The following operations can be automatically performed:

- Filtering of low-quality reads
- Adapter trimming
- Alignment of reads to one or multiple reference sequences (in the case of multiple alleles)
- Quantification of HDR and NHEJ outcomes (if the HDR sequence is provided)
- Quantification frameshift/inframe mutations and identification affected splice sites (if an exon sequence is provided)
- Visualization of the indel distribution and position (for cleaving nucleases)
- Visualization of distribution and position of substitutions (for base editors)
- Visualization of alleles and their frequencies

CRISPResso is designed be run on a single amplicon. For experiments involving multiple amplicons in the same fastq, see the instructions for [CRISPRessoPooled](/suite/pooled/tool.md) or [CRISPRessoWGS](/suite/wgs/tool.md).

CRISPResso requires only two parameters: input sequences in the form of fastq files (given by the [`--fastq_r1`](/suite/core/parameters.md#fastq_r1) and [`--fastq_r2`](/suite/core/parameters.md#fastq_r2)) parameters, and the amplicon sequence to align to (given by the [`--amplicon_seq`](/suite/core/parameters.md#amplicon_seq) parameter). 

## Usage:
{{#include ./short_usage.md}}

