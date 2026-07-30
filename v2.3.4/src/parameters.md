# CRISPResso Suite Parameters


### Fastq R1

#### -r1, --fastq_r1 { #fastq_r1 }

**Help**: First fastq file

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Pooled](./pooled/tool.md)


### Fastq R2

#### -r2, --fastq_r2 { #fastq_r2 }

**Help**: Second fastq file for paired end reads

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Pooled](./pooled/tool.md)


### Amplicon Sequence

#### -a, --amplicon_seq { #amplicon_seq }

**Help**: Amplicon Sequence (can be comma-separated list of multiple sequences)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md)


### Amplicon Name

#### -an, --amplicon_name { #amplicon_name }

**Help**: Amplicon Name (can be comma-separated list of multiple names, corresponding to amplicon sequences given in --amplicon_seq

**Type**: `str`

**Default**: `Reference`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md)


### Amplicon Min Alignment Score

#### -amas, --amplicon_min_alignment_score { #amplicon_min_alignment_score }

**Help**: Amplicon Minimum Alignment Score; score between 0 and 100; sequences must have at least this homology score with the amplicon to be aligned (can be comma-separated list of multiple scores, corresponding to amplicon sequences given in --amplicon_seq)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Default Minimum Alignment Score

#### --default_min_aln_score, --min_identity_score { #default_min_aln_score }

**Help**: Default minimum homology score for a read to align to a reference amplicon

**Type**: `int`

**Default**: `60`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Expand Ambiguous Alignments

#### --expand_ambiguous_alignments { #expand_ambiguous_alignments }

**Help**: If more than one reference amplicon is given, reads that align to multiple reference amplicons will count equally toward each amplicon. Default behavior is to exclude ambiguous alignments.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Assign Ambiguous Alignments To First Reference

#### --assign_ambiguous_alignments_to_first_reference { #assign_ambiguous_alignments_to_first_reference }

**Help**: If more than one reference amplicon is given, ambiguous reads that align with the same score to multiple amplicons will be assigned to the first amplicon. Default behavior is to exclude ambiguous alignments.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Guide Seq

#### -g, --guide_seq, --sgRNA { #guide_seq }

**Help**: sgRNA sequence, if more than one, please separate by commas. Note that the sgRNA needs to be input as the guide RNA sequence (usually 20 nt) immediately adjacent to but not including the PAM sequence (5' of NGG for SpCas9). If the PAM is found on the opposite strand with respect to the Amplicon Sequence, ensure the sgRNA sequence is also found on the opposite strand. The CRISPResso convention is to depict the expected cleavage position using the value of the parameter '--quantification_window_center' nucleotides from the 3' end of the guide. In addition, the use of other nucleases besides SpCas9 is supported. For example, if using the Cpf1 system, enter the sequence (usually 20 nt) immediately 3' of the PAM sequence and explicitly set the '--cleavage_offset' parameter to 1, since the default setting of -3 is suitable only for SpCas9.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Guide Name

#### -gn, --guide_name { #guide_name }

**Help**: sgRNA names, if more than one, please separate by commas.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flexiguide Seq

#### -fg, --flexiguide_seq { #flexiguide_seq }

**Help**: sgRNA sequence (flexible) (can be comma-separated list of multiple flexiguides). The flexiguide sequence will be aligned to the amplicon sequence(s), as long as the guide sequence has homology as set by --flexiguide_homology.

**Type**: `str`

**Default**: `None`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flexiguide Homology

#### -fh, --flexiguide_homology { #flexiguide_homology }

**Help**: flexiguides will yield guides in amplicons with at least this homology to the flexiguide sequence.

**Type**: `int`

**Default**: `80`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flexiguide Name

#### -fgn, --flexiguide_name { #flexiguide_name }

**Help**: flexiguide name

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flexiguide Gap Open Penalty

#### --flexiguide_gap_open_penalty { #flexiguide_gap_open_penalty }

**Help**: 

**Type**: `int`

**Default**: `-20`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flexiguide Gap Extend Penalty

#### --flexiguide_gap_extend_penalty { #flexiguide_gap_extend_penalty }

**Help**: 

**Type**: `int`

**Default**: `-2`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Discard Guide Positions Overhanging Amplicon Edge

#### --discard_guide_positions_overhanging_amplicon_edge { #discard_guide_positions_overhanging_amplicon_edge }

**Help**: If set, for guides that align to multiple positions, guide positions will be discarded if plotting around those regions would included bp that extend beyond the end of the amplicon.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Expected HDR Amplicon Sequence

#### -e, --expected_hdr_amplicon_seq { #expected_hdr_amplicon_seq }

**Help**: Amplicon sequence expected after HDR

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Exon Specification Coding Sequence/s

#### -c, --coding_seq { #coding_seq }

**Help**: Subsequence/s of the amplicon sequence covering one or more coding sequences for frameshift analysis. If more than one (for example, split by intron/s), please separate by commas.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Coding Seq Name

#### --coding_seq_name { #coding_seq_name }

**Help**: Name(s) for the coding sequence(s) provided with --coding_seq. If more than one, separate by commas. If not provided, coding sequences will be identified by their index (0, 1, 2, ...).

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Config File

#### --config_file { #config_file }

**Help**: File path to JSON file with config elements

**Type**: `str`

**Default**: `None`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Minimum Average Read Quality (phred33 Scale)

#### -q, --min_average_read_quality { #min_average_read_quality }

**Help**: Minimum average quality score (phred33) to keep a read

**Type**: `int`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Minimum Single bp Quality (phred33 Scale)

#### -s, --min_single_bp_quality { #min_single_bp_quality }

**Help**: Minimum single bp score (phred33) to keep a read

**Type**: `int`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Minimum bp Quality or N (phred33 Scale)

#### --min_bp_quality_or_N { #min_bp_quality_or_N }

**Help**: Bases with a quality score (phred33) less than this value will be set to 'N'

**Type**: `int`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### File Prefix

#### --file_prefix { #file_prefix }

**Help**: File prefix for output plots and tables

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Sample Name

#### -n, --name { #name }

**Help**: Output name of the report (default: the name is obtained from the filename of the fastq file/s used in input)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Display Name

#### --display_name { #display_name }

**Help**: Display name shown on the report (if unset, --name is used)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Suppress Amplicon Name Truncation

#### --suppress_amplicon_name_truncation { #suppress_amplicon_name_truncation }

**Help**: If set, amplicon names will not be truncated when creating output filename prefixes. If not set, amplicon names longer than 21 characters will be truncated when creating filename prefixes.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Output Folder

#### -o, --output_folder { #output_folder }

**Help**: Output folder to use for the analysis (default: current folder)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Verbosity

#### -v, --verbosity { #verbosity }

**Help**: Verbosity level of output to the console (1-4) 4 is the most verbose

**Type**: `int`

**Default**: `3`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Split Interleaved Input

#### --split_interleaved_input, --split_paired_end { #split_interleaved_input }

**Help**: Splits a single fastq file containing paired end reads into two files before running CRISPResso

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md)


### Trimming Adapter

#### --trim_sequences { #trim_sequences }

**Help**: Enable the trimming with fastp

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Trimmomatic Command

#### --trimmomatic_command { #trimmomatic_command }

**Help**: DEPRECATED in v2.3.0, use `--fastp_command`

**Type**: `str`

**Default**: `None`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Trimmomatic Options String

#### --trimmomatic_options_string { #trimmomatic_options_string }

**Help**: DEPRECATED in v2.3.0, use `--fastp_options_string`

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Flash Command

#### --flash_command { #flash_command }

**Help**: DEPRECATED in v2.3.0, use `--fastp_command`

**Type**: `str`

**Default**: `None`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Fastp Command

#### --fastp_command { #fastp_command }

**Help**: Command to run fastp

**Type**: `str`

**Default**: `fastp`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### CRISPResso Merge

#### --crispresso_merge { #crispresso_merge }

**Help**: If selected with paired end reads, the reads will be merged using the CRISPResso aligner.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md)


### Fastp Options String

#### --fastp_options_string { #fastp_options_string }

**Help**: Override options for fastp, e.g. `--length_required 70 --umi`

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Min Paired End Reads Overlap

#### --min_paired_end_reads_overlap { #min_paired_end_reads_overlap }

**Help**: Parameter for the fastp read merging step. Minimum required overlap length between two reads to provide a confident overlap

**Type**: `int`

**Default**: `10`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Max Paired End Reads Overlap

#### --max_paired_end_reads_overlap { #max_paired_end_reads_overlap }

**Help**: DEPRECATED in v2.3.0

**Type**: `str`

**Default**: `None`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Samtools Exclude Flags

#### --samtools_exclude_flags { #samtools_exclude_flags }

**Help**: Exclude reads with any of the specified flags set in the SAM/BAM file. Flags can be specified in either base 16 (hex) or base 10. Default is 4 (read unmapped).

**Type**: `str`

**Default**: `4`

**Tools**: [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Samtools Exclude Flags Core

#### --samtools_exclude_flags { #samtools_exclude_flags_core }

**Help**: Exclude reads with any of the specified flags set in the SAM/BAM file. Flags can be specified in either base 16 (hex) or base 10. Default is 0 (no reads filtered).

**Type**: `str`

**Default**: `0`

**Tools**: [Core](./core/tool.md)


### Stringent Flash Merging

#### --stringent_flash_merging { #stringent_flash_merging }

**Help**: DEPRECATED in v2.3.0

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Quantification Window Size

#### -w, --quantification_window_size, --window_around_sgrna { #quantification_window_size }

**Help**: Defines the size (in bp) of the quantification window extending from the position specified by the '--cleavage_offset' or '--quantification_window_center' parameter in relation to the provided guide RNA sequence(s) (--sgRNA). Mutations within this number of bp from the quantification window center are used in classifying reads as modified or unmodified. A value of 0 disables this window and indels in the entire amplicon are considered. Default is 1, 1bp on each side of the cleavage position for a total length of 2bp. Multiple quantification window sizes (corresponding to each guide specified by --guide_seq) can be specified with a comma-separated list.

**Type**: `str`

**Default**: `1`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Quantification Window Center

#### -wc, --quantification_window_center, --cleavage_offset { #quantification_window_center }

**Help**: Center of quantification window to use within respect to the 3' end of the provided sgRNA sequence. Remember that the sgRNA sequence must be entered without the PAM. For cleaving nucleases, this is the predicted cleavage position. The default is -3 and is suitable for the Cas9 system. For other nucleases, other cleavage offsets may be appropriate, for example, if using Cpf1 this parameter would be set to 1. For base editors, this could be set to -17 to only include mutations near the 5' end of the sgRNA. Multiple quantification window centers (corresponding to each guide specified by --guide_seq) can be specified with a comma-separated list.

**Type**: `str`

**Default**: `-3`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Exclude bp From Left

#### --exclude_bp_from_left { #exclude_bp_from_left }

**Help**: Exclude bp from the left side of the amplicon sequence for the quantification of the indels

**Type**: `int`

**Default**: `15`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Exclude bp From Right

#### --exclude_bp_from_right { #exclude_bp_from_right }

**Help**: Exclude bp from the right side of the amplicon sequence for the quantification of the indels

**Type**: `int`

**Default**: `15`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Use Legacy Insertion Quantification

#### --use_legacy_insertion_quantification { #use_legacy_insertion_quantification }

**Help**: If set, the legacy insertion quantification method will be used (i.e. with a 1bp quantification window, indels at the cut site and 1bp away from the cut site would be quantified). By default (if this parameter is not set) with a 1bp quantification window, only insertions at the cut site will be quantified.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Ignore Substitutions

#### --ignore_substitutions { #ignore_substitutions }

**Help**: Ignore substitutions events for the quantification and visualization

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Ignore Insertions

#### --ignore_insertions { #ignore_insertions }

**Help**: Ignore insertions events for the quantification and visualization

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Ignore Deletions

#### --ignore_deletions { #ignore_deletions }

**Help**: Ignore deletions events for the quantification and visualization

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Discard Indel Reads

#### --discard_indel_reads { #discard_indel_reads }

**Help**: Discard reads with indels in the quantification window from analysis

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Needleman Wunsch Gap Open

#### --needleman_wunsch_gap_open { #needleman_wunsch_gap_open }

**Help**: Gap open option for Needleman-Wunsch alignment

**Type**: `int`

**Default**: `-20`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Needleman Wunsch Gap Extend

#### --needleman_wunsch_gap_extend { #needleman_wunsch_gap_extend }

**Help**: Gap extend option for Needleman-Wunsch alignment

**Type**: `int`

**Default**: `-2`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Needleman Wunsch Gap Incentive

#### --needleman_wunsch_gap_incentive { #needleman_wunsch_gap_incentive }

**Help**: Gap incentive value for inserting indels at cut sites

**Type**: `int`

**Default**: `1`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Needleman Wunsch Alignment Matrix Location

#### --needleman_wunsch_aln_matrix_loc { #needleman_wunsch_aln_matrix_loc }

**Help**: Location of the matrix specifying substitution scores in the NCBI format (see ftp://ftp.ncbi.nih.gov/blast/matrices/)

**Type**: `str`

**Default**: `EDNAFULL`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Plot Histogram Outliers

#### --plot_histogram_outliers { #plot_histogram_outliers }

**Help**: If set, all values will be shown on histograms. By default (if unset), histogram ranges are limited to plotting data within the 99 percentile.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Plot Window Size

#### --plot_window_size, --offset_around_cut_to_plot { #plot_window_size }

**Help**: Defines the size of the window extending from the quantification window center to plot. Nucleotides within plot_window_size of the quantification_window_center for each guide are plotted.

**Type**: `int`

**Default**: `20`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Min Frequency Alleles Around Cut To Plot

#### --min_frequency_alleles_around_cut_to_plot { #min_frequency_alleles_around_cut_to_plot }

**Help**: Minimum % reads required to report an allele in the alleles table plot.

**Type**: `float`

**Default**: `0.2`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Expand Allele Plots By Quantification

#### --expand_allele_plots_by_quantification { #expand_allele_plots_by_quantification }

**Help**: If set, alleles with different modifications in the quantification window (but not necessarily in the plotting window (e.g. for another sgRNA)) are plotted on separate lines, even though they may have the same apparent sequence. To force the allele plot and the allele table to be the same, set this parameter. If unset, all alleles with the same sequence will be collapsed into one row.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Allele Plot Percentages Only for Assigned Reference

#### --allele_plot_pcts_only_for_assigned_reference { #allele_plot_pcts_only_for_assigned_reference }

**Help**: If set, in the allele plots, the percentages will show the percentage as a percent of reads aligned to the assigned reference. Default behavior is to show percentage as a percent of all reads.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Quantification Window Coordinates

#### -qwc, --quantification_window_coordinates { #quantification_window_coordinates }

**Help**: Bp positions in the amplicon sequence specifying the quantification window. This parameter overrides values of the '--quantification_window_center', '--cleavage_offset', '--window_around_sgrna' or '--window_around_sgrna' values. Any indels/substitutions outside this window are excluded. Indexes are 0-based, meaning that the first nucleotide is position 0. Ranges are separted by the dash sign (e.g. 'start-stop'), and multiple ranges can be separated by the underscore (_) (can be comma-separated list of values, corresponding to amplicon sequences given in --amplicon_seq e.g. 5-10,5-10_20-30 would specify the 6th-11th bp in the first reference and the 6th-11th and 21st-31st bp in the second reference). A value of 0 disables this filter for a particular amplicon (e.g. 0,90-110 This would disable the quantification window for the first amplicon and specify the quantification window of 90-110 for the second).Note that if there are multiple amplicons provided, and only one quantification window coordinate is provided, the same quantification window will be used for all amplicons and be adjusted to account for insertions/deletions.(default: None)

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Annotate Wildtype Allele

#### --annotate_wildtype_allele { #annotate_wildtype_allele }

**Help**: Wildtype alleles in the allele table plots will be marked with this string (e.g. **).

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Keep Intermediate

#### --keep_intermediate { #keep_intermediate }

**Help**: Keep all the intermediate files

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Dump

#### --dump { #dump }

**Help**: Dump numpy arrays and pandas dataframes to file for debugging purposes

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Write Detailed Allele Table

#### --write_detailed_allele_table { #write_detailed_allele_table }

**Help**: If set, a detailed allele table will be written with the following columns:
  - #Reads: the number of reads this allele represents.
  - Aligned_Sequence: the alignment of the read sequence.
  - Reference_Sequence: the alignment of the amplicon sequence.
  - n_inserted: the number of insertions within the quantification window.
  - n_deleted: the number of deletions within the quantification window.
  - n_mutated: the number of substitutions within the quantification window.
  - Reference_Name: the amplicon name to which this allele is assigned.
  - Read_Status: the bin to which this allele is classified.
  - Aligned_Reference_Names: if there are multiple amplicons, this lists the amplicon names. The order corresponds to the alignment scores in Aligned_Reference_Scores.
  - Aligned_Reference_Scores: the alignment score (out of 100) for each amplicon.
  - ref_positions: this represents the indices in the Aligned_Sequence that map back to the original sequence. Negative values represent places that don't map back to the original reference.
  - all_insertion_positions: all of the indices where there is an insertion regardless of the quantification window.
  - all_insertion_left_positions: for all insertions, the left most index (e.g. where each insertion starts).
  - insertion_positions: the insertion positions within the quantification window.
  - insertion_coordinates: the start and end indices of the insertions within the quantificaiton window.
  - insertion_sizes: the size of each insertion within the quantification window.
  - all_deletion_positions: all of the indices where there is a deletion regardless of the quantification window.
  - deletion_positions: the indices where there is a deletion within the quantification window.
  - deletion_coordinates: the start and end indices of the deletions within the quantification window.
  - deletion_sizes: the size of the deletions within the quantification window.
  - all_substitution_positions: all of the indices where there is a substitution.
  - substitution_positions: the indices where there is a substitution within the quantification window.
  - substitution_values: the nucleotide to which it is substituted within the quantification window.
  - %Reads: the percentage of read this allele represents.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Fastq Output

#### --fastq_output { #fastq_output }

**Help**: If set, a fastq file with annotations for each read will be produced.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Bam Output

#### --bam_output { #bam_output }

**Help**: If set, a bam file with alignments for each read will be produced.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Bowtie2 Index

#### -x, --bowtie2_index { #bowtie2_index }

**Help**: Basename of Bowtie2 index for the reference genome

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Zip Output

#### --zip_output { #zip_output }

**Help**: If set, the output will be placed in a zip folder.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Max Rows Alleles Around Cut To Plot

#### --max_rows_alleles_around_cut_to_plot { #max_rows_alleles_around_cut_to_plot }

**Help**: Maximum number of rows to report in the alleles table plot.

**Type**: `int`

**Default**: `50`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Suppress Report

#### --suppress_report { #suppress_report }

**Help**: Suppress output report

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Place Report In Output Folder

#### --place_report_in_output_folder { #place_report_in_output_folder }

**Help**: If true, report will be written inside the CRISPResso output folder. By default, the report will be written one directory up from the report output.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Suppress Plots

#### --suppress_plots { #suppress_plots }

**Help**: Suppress output plots

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Base Editor Output

#### --base_editor_output { #base_editor_output }

**Help**: Outputs plots and tables to aid in analysis of base editor studies.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Conversion Nuc From

#### --conversion_nuc_from { #conversion_nuc_from }

**Help**: For base editor plots, this is the nucleotide targeted by the base editor

**Type**: `str`

**Default**: `C`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Conversion Nuc To

#### --conversion_nuc_to { #conversion_nuc_to }

**Help**: For base editor plots, this is the nucleotide produced by the base editor

**Type**: `str`

**Default**: `T`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing Spacer Sequence

#### --prime_editing_pegRNA_spacer_seq { #prime_editing_pegRNA_spacer_seq }

**Help**: pegRNA spacer sgRNA sequence used in prime editing. The spacer should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the given sequence.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing Extension Sequence

#### --prime_editing_pegRNA_extension_seq { #prime_editing_pegRNA_extension_seq }

**Help**: Extension sequence used in prime editing. The sequence should be given in the RNA 5'->3' order, such that the sequence starts with the RT template including the edit, followed by the Primer-binding site (PBS).

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing pegRNA Extension Quantification Window Size

#### --prime_editing_pegRNA_extension_quantification_window_size { #prime_editing_pegRNA_extension_quantification_window_size }

**Help**: Quantification window size (in bp) at flap site for measuring modifications anchored at the right side of the extension sequence. Similar to the --quantification_window parameter, the total length of the quantification window will be 2x this parameter. Default: 5bp (10bp total window size)

**Type**: `int`

**Default**: `5`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing pegRNA Scaffold Sequence

#### --prime_editing_pegRNA_scaffold_seq { #prime_editing_pegRNA_scaffold_seq }

**Help**: If given, reads containing any of this scaffold sequence before extension sequence (provided by --prime_editing_extension_seq) will be classified as 'Scaffold-incorporated'. The sequence should be given in the 5'->3' order such that the RT template directly follows this sequence. A common value is 'GGCACCGAGUCGGUGC'.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing pegRNA Scaffold Min Match Length

#### --prime_editing_pegRNA_scaffold_min_match_length { #prime_editing_pegRNA_scaffold_min_match_length }

**Help**: Minimum number of bases matching scaffold sequence for the read to be counted as 'Scaffold-incorporated'. If the scaffold sequence matches the reference sequence at the incorporation site, the minimum number of bases to match will be minimally increased (beyond this parameter) to disambiguate between prime-edited and scaffold-incorporated sequences.

**Type**: `int`

**Default**: `1`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing Nicking Guide Sequence

#### --prime_editing_nicking_guide_seq { #prime_editing_nicking_guide_seq }

**Help**: Nicking sgRNA sequence used in prime editing. The sgRNA should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the sequence

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing Override Prime Edited Reference Sequence

#### --prime_editing_override_prime_edited_ref_seq { #prime_editing_override_prime_edited_ref_seq }

**Help**: If given, this sequence will be used as the prime-edited reference sequence. This may be useful if the prime-edited reference sequence has large indels or the algorithm cannot otherwise infer the correct reference sequence.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Prime Editing Override Sequence Checks

#### --prime_editing_override_sequence_checks { #prime_editing_override_sequence_checks }

**Help**: If set, checks to assert that the prime editing guides and extension sequence are in the proper orientation are not performed. This may be useful if the checks are failing inappropriately, but the user is confident that the sequences are correct.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### CRISPResso 1 Mode

#### --crispresso1_mode { #crispresso1_mode }

**Help**: Parameter usage as in CRISPResso 1

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### dsODN

#### --dsODN { #dsODN }

**Help**: Label reads with the dsODN sequence provided

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Auto

#### --auto { #auto }

**Help**: Infer amplicon sequence from most common reads

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Debug

#### --debug { #debug }

**Help**: Show debug messages

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### No Rerun

#### --no_rerun { #no_rerun }

**Help**: Don't rerun CRISPResso2 if a run using the same parameters has already been finished.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Number of Processes

#### -p, --n_processes { #n_processes }

**Help**: Specify the number of processes to use for analysis. Please use with caution since increasing this parameter will significantly increase the memory required to run CRISPResso. Can be set to 'max'.

**Type**: `str`

**Default**: `1`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Bam Input

#### --bam_input { #bam_input }

**Help**: Aligned reads for processing in bam format

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md)


### BAM Chromosome Location

#### --bam_chr_loc { #bam_chr_loc }

**Help**: Chromosome location in bam for reads to process. For example: 'chr1:50-100' or 'chrX'.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md)


### Batch Settings

#### -bs, --batch_settings { #batch_settings }

**Help**: Settings file for batch. Must be tab-separated text file. The header row contains CRISPResso parameters (e.g., fastq_r1, fastq_r2, amplicon_seq, and other optional parameters). Each following row sets parameters for an additional batch.

**Type**: `str`



**Tools**: [Batch](./batch/tool.md)


### Skip Failed

#### --skip_failed { #skip_failed }

**Help**: Continue with batch analysis even if one sample fails

**Type**: `bool`

**Default**: `False`

**Tools**: [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Min Reads For Inclusion

#### --min_reads_for_inclusion { #min_reads_for_inclusion }

**Help**: Minimum number of reads for a batch to be included in the batch summary

**Type**: `int`



**Tools**: [Batch](./batch/tool.md)


### Batch Output Folder

#### -bo, --batch_output_folder { #batch_output_folder }

**Help**: Directory where batch analysis output will be stored

**Type**: `str`



**Tools**: [Batch](./batch/tool.md)


### Suppress Batch Summary Plots

#### --suppress_batch_summary_plots { #suppress_batch_summary_plots }

**Help**: Suppress batch summary plots - e.g. if many samples are run at once, the summary plots of all sub-runs may be too large. This parameter suppresses the production of these plots.

**Type**: `bool`

**Default**: `False`

**Tools**: [Batch](./batch/tool.md)


### CRISPResso Command

#### --crispresso_command { #crispresso_command }

**Help**: CRISPResso command to call

**Type**: `str`

**Default**: `CRISPResso`

**Tools**: [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Meta](./meta/tool.md)


### Amplicons File

#### -f, --amplicons_file { #amplicons_file }

**Help**: Amplicons description file. This file is a tab-delimited text file with up to 14 columns (2 required):
  - amplicon_name:  an identifier for the amplicon (must be unique).
  - amplicon_seq:  amplicon sequence used in the experiment.
  - guide_seq (OPTIONAL):  sgRNA sequence used for this amplicon without the PAM sequence. Multiple guides can be given separated by commas and not spaces.
  - expected_hdr_amplicon_seq (OPTIONAL): expected amplicon sequence in case of HDR.
  - coding_seq (OPTIONAL): Subsequence(s) of the amplicon corresponding to coding sequences. If more than one separate them by commas and not spaces.
  - coding_seq_name (OPTIONAL): Name(s) for the coding sequence(s). If more than one, separate by commas. If not provided, coding sequences will be identified by their index (0, 1, 2, ...).
  - prime_editing_pegRNA_spacer_seq (OPTIONAL): pegRNA spacer sgRNA sequence used in prime editing. The spacer should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the given sequence.
  - prime_editing_nicking_guide_seq (OPTIONAL): Nicking sgRNA sequence used in prime editing. The sgRNA should not include the PAM sequence. The sequence should be given in the RNA 5'->3' order, so for Cas9, the PAM would be on the right side of the sequence.
  - prime_editing_pegRNA_extension_seq (OPTIONAL): Extension sequence used in prime editing. The sequence should be given in the RNA 5'->3' order, such that the sequence starts with the RT template including the edit, followed by the Primer-binding site (PBS).
  - prime_editing_pegRNA_scaffold_seq (OPTIONAL): If given, reads containing any of this scaffold sequence before extension sequence (provided by --prime_editing_extension_seq) will be classified as 'Scaffold-incorporated'. The sequence should be given in the 5'->3' order such that the RT template directly follows this sequence. A common value ends with 'GGCACCGAGUCGGUGC'.
  - prime_editing_pegRNA_scaffold_min_match_length (OPTIONAL): Minimum number of bases matching scaffold sequence for the read to be counted as 'Scaffold-incorporated'. If the scaffold sequence matches the reference sequence at the incorporation site, the minimum number of bases to match will be minimally increased (beyond this parameter) to disambiguate between prime-edited and scaffold-incorporated sequences.
  - prime_editing_override_prime_edited_ref_seq (OPTIONAL): If given, this sequence will be used as the prime-edited reference sequence. This may be useful if the prime-edited reference sequence has large indels or the algorithm cannot otherwise infer the correct reference sequence.
  - quantification_window_coordinates (OPTIONAL): Bp positions in the amplicon sequence specifying the quantification window. This parameter overrides values of the '--quantification_window_center', '-- cleavage_offset', '--window_around_sgrna' or '-- window_around_sgrna' values. Any indels/substitutions outside this window are excluded. Indexes are 0-based, meaning that the first nucleotide is position 0. Ranges are separated by the dash sign like 'start-stop', and multiple ranges can be separated by the underscore (_). A value of 0 disables this filter. (can be comma-separated list of values, corresponding to amplicon sequences given in --amplicon_seq e.g. 5-10,5-10_20-30 would specify the 5th-10th bp in the first reference and the 5th-10th and 20th-30th bp in the second reference) (default: None)
  - quantification_window_size (OPTIONAL): Defines the size (in bp) of the quantification window extending from the position specified by the '--cleavage_offset' or '--quantification_window_center' parameter in relation to the provided guide RNA sequence(s) (--sgRNA). Mutations within this number of bp from the quantification window center are used in classifying reads as modified or unmodified. A value of 0 disables this window and indels in the entire amplicon are considered. Default is 1, 1bp on each side of the cleavage position for a total length of 2bp.
  - quantification_window_center (OPTIONAL): Center of quantification window to use within respect to the 3' end of the provided sgRNA sequence. Remember that the sgRNA sequence must be entered without the PAM. For cleaving nucleases, this is the predicted cleavage position. The default is -3 and is suitable for the Cas9 system. For other nucleases, other cleavage offsets may be appropriate, for example, if using Cpf1 this parameter would be set to 1. For base editors, this could be set to -17.

**Type**: `str`



**Tools**: [Pooled](./pooled/tool.md)


### Gene Annotations

#### --gene_annotations { #gene_annotations }

**Help**: Gene Annotation Table from UCSC Genome Browser Tables (http://genome.ucsc.edu/cgi-bin/hgTables?command=start), please select as table 'knownGene', as output format 'all fields from selected table' and as file returned 'gzip compressed'

**Type**: `str`



**Tools**: [WGS](./wgs/tool.md), [Pooled](./pooled/tool.md)


### Bowtie2 Options String

#### --bowtie2_options_string { #bowtie2_options_string }

**Help**: Override options for the Bowtie2 alignment command. By default, this is ' --end-to-end -N 0 --np 0 -mp 3,2 --score-min L,-5,-3(1-H)' where H is the default homology score.

**Type**: `str`



**Tools**: [Pooled](./pooled/tool.md)


### Use Legacy Bowtie2 Options String

#### --use_legacy_bowtie2_options_string { #use_legacy_bowtie2_options_string }

**Help**: Use legacy (more stringent) Bowtie2 alignment parameters: ' -k 1 --end-to-end -N 0 --np 0 '.

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Minimum Reads to Use Region

#### --min_reads_to_use_region { #min_reads_to_use_region_pooled }

**Help**: Minimum number of reads that align to a region to perform the CRISPResso analysis

**Type**: `float`

**Default**: `1000`

**Tools**: [Pooled](./pooled/tool.md)


### Skip Reporting Problematic Regions

#### --skip_reporting_problematic_regions { #skip_reporting_problematic_regions }

**Help**: Skip reporting of problematic regions. By default, when both amplicons (-f) and genome (-x) are provided, problematic reads that align to the genome but to positions other than where the amplicons align are reported as problematic

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Compile Postrun References

#### --compile_postrun_references { #compile_postrun_references }

**Help**: If set, a file will be produced which compiles the reference sequences of frequent amplicons.

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Compile Postrun Reference Allele Cutoff

#### --compile_postrun_reference_allele_cutoff { #compile_postrun_reference_allele_cutoff }

**Help**: Only alleles with at least this percentage frequency in the population will be reported in the postrun analysis. This parameter is given as a percent, so 30 is 30%.

**Type**: `float`

**Default**: `30`

**Tools**: [Pooled](./pooled/tool.md)


### Alternate Alleles

#### --alternate_alleles { #alternate_alleles }

**Help**: Path to tab-separated file with alternate allele sequences for pooled experiments. This file has the columns 'region_name','reference_seqs', and 'reference_names' and gives the reference sequences of alternate alleles that will be passed to CRISPResso for each individual region for allelic analysis. Multiple reference alleles and reference names for a given region name are separated by commas (no spaces).

**Type**: `str`



**Tools**: [Pooled](./pooled/tool.md)


### Limit Open Files For Demux

#### --limit_open_files_for_demux { #limit_open_files_for_demux }

**Help**: If set, only one file will be opened during demultiplexing of read alignment locations. This will be slightly slower as the reads must be sorted, but may be necessary if the number of amplicons is greater than the number of files that can be opened due to OS constraints.

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Aligned Pooled Bam

#### --aligned_pooled_bam { #aligned_pooled_bam }

**Help**: Path to aligned input for CRISPRessoPooled processing. If this parameter is specified, the alignments in the given bam will be used to demultiplex reads. If this parameter is not set (default), input reads provided by --fastq_r1 (and optionally --fastq_r2) will be aligned to the reference genome using bowtie2. If the input bam is given, the corresponding reference fasta must also be given to extract reference genomic sequences via the parameter --bowtie2_index. Note that if the aligned reads are paired-end sequenced, they should already be merged into 1 read (e.g. via Flash) before alignment.

**Type**: `str`



**Tools**: [Pooled](./pooled/tool.md)


### Demultiplex Only At Amplicons

#### --demultiplex_only_at_amplicons { #demultiplex_only_at_amplicons }

**Help**: DEPRECATED in v2.3.2, see `demultiplex_genome_wide`

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Demultiplex Genome Wide

#### --demultiplex_genome_wide { #demultiplex_genome_wide }

**Help**: If set, and an amplicon file (--amplicons_file) and reference sequence (--bowtie2_index) are provided, the entire genome will be demultiplexed and reads with the exact same start and stop coordinates as an amplicon will be assigned to that amplicon. If this flag is not set, reads overlapping alignment positions of amplicons will be demultiplexed and assigned to that amplicon.

**Type**: `bool`

**Default**: `False`

**Tools**: [Pooled](./pooled/tool.md)


### Bam File

#### -b, --bam_file { #bam_file }

**Help**: WGS aligned bam file

**Type**: `str`

**Default**: `bam filename`

**Tools**: [WGS](./wgs/tool.md)


### Region File

#### -f, --region_file { #region_file }

**Help**: Regions description file. A BED format file containing the regions to analyze, one per line. The REQUIRED columns are:
  - chr_id (chromosome name)
  - bpstart (start position)
  - bpend (end position)

The optional columns are:
  - name (an unique indentifier for the region)
  - guide_seq
  - expected_hdr_amplicon_seq
  - coding_seq
  - coding_seq_name
See CRISPResso --help for more details on these last 4 parameters

**Type**: `str`



**Tools**: [WGS](./wgs/tool.md)


### Reference File

#### -r, --reference_file { #reference_file }

**Help**: A FASTA format reference file (for example hg19.fa for the human genome)

**Type**: `str`



**Tools**: [WGS](./wgs/tool.md)


### Minimum Reads to Use Region

#### --min_reads_to_use_region { #min_reads_to_use_region_wgs }

**Help**: Minimum number of reads that align to a region to perform the CRISPResso analysis for WGS

**Type**: `float`

**Default**: `10`

**Tools**: [WGS](./wgs/tool.md)


### Crispresso Output Folder 1

#### crispresso_output_folder_1 (Positional Argument) { #crispresso_output_folder_1 }

**Help**: First output folder with CRISPResso analysis

**Type**: `str`



**Tools**: [Compare](./compare/tool.md)


### Crispresso Output Folder 2

#### crispresso_output_folder_2 (Positional Argument) { #crispresso_output_folder_2 }

**Help**: Second output folder with CRISPResso analysis

**Type**: `str`



**Tools**: [Compare](./compare/tool.md)


### Sample 1 Name

#### -n1, --sample_1_name { #sample_1_name }

**Help**: Sample 1 name





**Tools**: [Compare](./compare/tool.md)


### Sample 2 Name

#### -n2, --sample_2_name { #sample_2_name }

**Help**: Sample 2 name





**Tools**: [Compare](./compare/tool.md)


### Reported Qvalue Cutoff

#### --reported_qvalue_cutoff { #reported_qvalue_cutoff }

**Help**: Q-value cutoff for significance in tests for differential editing. Each base position is tested (for insertions, deletions, substitutions, and all modifications) using Fisher's exact test, followed by Bonferroni correction. The number of bases with significance below this threshold in the quantification window are counted and reported in the output summary.

**Type**: `float`

**Default**: `0.05`

**Tools**: [Compare](./compare/tool.md)


### Disable Guardrails

#### --disable_guardrails { #disable_guardrails }

**Help**: Disable guardrail warnings

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Use Matplotlib

#### --use_matplotlib { #use_matplotlib }

**Help**: Use matplotlib for plotting instead of plotly/d3 when CRISPRessoPro is installed

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Halt On Plot Fail

#### --halt_on_plot_fail { #halt_on_plot_fail }

**Help**: Halt execution if a plot fails to generate

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md), [Compare](./compare/tool.md)


### Vcf Output

#### --vcf_output { #vcf_output }

**Help**: Generate a VCF file that contains the edits that occur within the quantification window(s). This parameter requires `--amplicon_coordinates` to be provided. Note: this implicitly enables `--write_detailed_allele_table`.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Amplicon Coordinates

#### --amplicon_coordinates { #amplicon_coordinates }

**Help**: Comma separated chromosome name and positions of the leftmost base of the amplicon sequence(s) in the reference genome. This is used to generate the VCF file. Ex: 'chr19:14039,chr18:430', where chr19 will be in the CHROM VCF column and 14039 is the position of the leftmost basepair of the first amplicon and chr18 will be in the CHROM VCF column and 430 is the position of the leftmost basepair of the second amplicon. When multiple coordinates are provided, the order corresponds to the order of the amplicons.

**Type**: `str`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Base Editor Consider Changes Outside Qw

#### --base_editor_consider_changes_outside_qw { #base_editor_consider_changes_outside_qw }

**Help**: Consider changes outside of the quantification window for the base editor substitution co-occurences plot. If this flag is not set, only reads with changes in the quantification window are considered for analysis in the plot.

**Type**: `bool`

**Default**: `False`

**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)


### Base Editor Target Ref Skip Allele Count

#### --base_editor_target_ref_skip_allele_count { #base_editor_target_ref_skip_allele_count }

**Help**: Number of alleles in the allele table to skip before assigning target reference sequence in the base editor substitution co-occurences plot. This is useful when the most-frequent allele is not the target allele.

**Type**: `int`



**Tools**: [Core](./core/tool.md), [Batch](./batch/tool.md), [Pooled](./pooled/tool.md), [WGS](./wgs/tool.md)

