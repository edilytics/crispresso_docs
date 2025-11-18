# CRISPRessoPooled Amplicons Mode

## Amplicons Mode Input

Given a set of amplicon sequences, in this mode the tool demultiplexes the reads, aligning each read to the amplicon with best alignment, and creates separate compressed FASTQ files, one for each amplicon. Reads that do not align to any amplicon are discarded. After this preprocessing, CRISPResso is run for each FASTQ file, and separated reports are generated, one for each amplicon.

To run the tool in this mode the user must provide:

- Paired-end reads (two files) or single-end reads (single file) in FASTQ format (fastq.gz files are also accepted)

- A [description file](../parameters.md#amplicons-file) containing the amplicon sequences used to enrich regions in the genome and some additional information. In particular, this file, is a tab delimited text file with up to 14 columns (first 2 columns required):

  1. [AMPLICON_NAME](../parameters.md#amplicon-name): an identifier for the amplicon (must be unique).

  2. [AMPLICON_SEQUENCE](../parameters.md#amplicon-sequence): amplicon sequence used in the design of the experiment.

  3. [sgRNA_SEQUENCE](../parameters.md#guide-seq) (OPTIONAL): sgRNA sequence used for this amplicon without the PAM sequence. If not available, enter `NA`.

  4. [EXPECTED_AMPLICON_AFTER_HDR](../parameters.md#expected-hdr-amplicon-sequence) (OPTIONAL): expected amplicon sequence in case of HDR. If more than one, separate by commas and not spaces. If not available, enter `NA`.

  5. [CODING_SEQUENCE](../parameters.md#exon-specification-coding-sequences) (OPTIONAL): Subsequence(s) of the amplicon corresponding to coding sequences. If more than one, separate by commas and not spaces. If not available, enter `NA`.

  6. [PRIME_EDITING_PEGRNA_SPACER_SEQ](../parameters.md#prime-editing-spacer-sequence) (OPTIONAL): pegRNA spacer sgRNA sequence used in prime editing. The spacer should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the given sequence. If not available, enter `NA`.

  7. [PRIME_EDITING_NICKING_GUIDE_SEQ](../parameters.md#prime-editing-nicking-guide-sequence) (OPTIONAL): Nicking sgRNA sequence used in prime editing. The sgRNA should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the sequence. If not available, enter `NA`.

  8. [PRIME_EDITING_PEGRNA_EXTENSION_SEQ](../parameters.md#prime-editing-extension-sequence) (OPTIONAL): Extension sequence used in prime editing. The sequence should be given in the RNA 5'->3' order, such that the sequence starts with the RT template including the edit, followed by the Primer-binding site (PBS). If not available, enter `NA`.

  9. [PRIME_EDITING_PEGRNA_SCAFFOLD_SEQ](../parameters.md#prime-editing-pegrna-scaffold-sequence) (OPTIONAL): If given, reads containing any of this scaffold sequence before extension sequence (provided by [`--prime_editing_pegRNA_extension_seq`](../parameters.md#prime-editing-extension-sequence)) will be classified as 'Scaffold-incorporated'. The sequence should be given in the 5'->3' order such that the RT template directly follows this sequence. A common value ends with 'GGCACCGAGUCGGUGC'. If not available, enter `NA`.

  10. [PRIME_EDITING_PEGRNA_SCAFFOLD_MIN_MATCH_LENGTH](../parameters.md#prime-editing-pegrna-scaffold-min-match-length) (OPTIONAL): Minimum number of bases matching scaffold sequence for the read to be counted as 'Scaffold-incorporated'. If the scaffold sequence matches the reference sequence at the incorporation site, the minimum number of bases to match will be minimally increased (beyond this parameter) to disambiguate between prime-edited and scaffold-incorporated sequences. If not available, enter `NA`.

  11. [PRIME_EDITING_OVERRIDE_PRIME_EDITED_REF_SEQ](../parameters.md#prime-editing-override-prime-edited-reference-sequence) (OPTIONAL):If given, this sequence will be used as the prime-edited reference sequence. This may be useful if the prime-edited reference sequence has large indels or the algorithm cannot otherwise infer the correct reference sequence. If not available, enter `NA`.

  12. [QWC or QUANTIFICATION_WINDOW_COORDINATES](../parameters.md#quantification-window-coordinates) (OPTIONAL): Bp positions in the amplicon sequence specifying the quantification window. Any indels/substitutions outside this window are excluded. Indexes are 0-based, meaning that the first nucleotide is position 0. Ranges are separated by the dash sign like "start-stop", and multiple ranges can be separated by the underscore (_). A value of 0 disables this filter. If not available, enter `NA`.

  13. [W or QUANTIFICATION_WINDOW_SIZE](../parameters.md#quantification-window-size) (OPTIONAL): Defines the size (in bp) of the quantification window extending from the position specified by the [`--cleavage_offset` or `--quantification_window_center`](../parameters.md#quantification-window-center) parameter in relation to the provided guide RNA sequence(s) ([`--sgRNA`](../parameters.md#guide-seq)). Mutations within this number of bp from the quantification window center are used in classifying reads as modified or unmodified. A value of 0 disables this window and indels in the entire amplicon are considered. Default is 1, 1bp on each side of the cleavage position for a total length of 2bp. (default: 1) If not available, enter `NA`.

  14. [WC or QUANTIFICATION_WINDOW_CENTER](../parameters.md#quantification-window-center) (OPTIONAL): Center of quantification window to use within respect to the 3' end of the provided sgRNA sequence. Remember that the sgRNA sequence must be entered without the PAM. For cleaving nucleases, this is the predicted cleavage position. The default is -3 and is suitable for the Cas9 system. For alternate nucleases, other cleavage offsets may be appropriate, for example, if using Cpf1/Cas12a this parameter would be set to 1. For base editors, this could be set to -17. (default: -3) If not available, enter `NA`.

A file in the correct format should look like this:

```
Site1	CACACTGTGGCCCCTGTGCCCAGCCCTGGGCTCTCTGTACATGAAGCAAC CCCTGTGCCCAGCCC	NA	NA
Site2	GTCCTGGTTTTTGGTTTGGGAAATATAGTCATC	NA GTCCTGGTTTTTGGTTTAAAAAAATATAGTCATC	NA
Site3	TTTCTGGTTTTTGGTTTGGGAAATATAGTCATC	NA	NA	GGAAATATA
```

The user can easily create this file with any text editor or with spreadsheet software like Excel (Microsoft), Numbers (Apple) or Sheets (Google Docs) and then save it as tab delimited file.

## Amplicons Mode Output

The output of CRISPRessoPooled Amplicons mode consists of:

1. REPORT_READS_ALIGNED_TO_AMPLICONS.txt: this file contains the same information provided in the input description file, plus some additional columns:

    1. Demultiplexed_fastq.gz_filename: name of the files containing the raw reads for each amplicon.

    2. n_reads: number of reads recovered for each amplicon.

2. A set of fastq.gz files, one for each amplicon.

3. A set of folders, one for each amplicon, containing a full CRISPResso report.

4. SAMPLES_QUANTIFICATION_SUMMARY.txt: this file contains a summary of the quantification and the alignment statistics for each region analyzed (read counts and percentages for the various classes: Unmodified, NHEJ, point mutations, and HDR).

5. CRISPRessoPooled_RUNNING_LOG.txt: execution log and messages for the external utilities called.
