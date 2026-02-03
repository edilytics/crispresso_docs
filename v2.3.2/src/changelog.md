# Changelog

## v2.3.2 - Junction Salt - 01/16/2025
### ADDED
- New parameters, `--flexiguide_gap_open_penalty` and `--flexiguide_gap_extend_penalty`, to customize flexiguide alignment in [#491](https://github.com/pinellolab/CRISPResso2/pull/491)

- New parameter `--halt_on_plot_fail` so that errors and exceptions in plots don't fail silently in [#494](https://github.com/pinellolab/CRISPResso2/pull/494)

- New parameter `--samtools_exclude_flag` to customize the filtering of reads in [#503](https://github.com/pinellolab/CRISPResso2/pull/503)

- New documentation website at <docs.crispresso.com>.

- Asymmetrical cut point by [@kclem](https://github.com/kclem) in [#457](https://github.com/pinellolab/CRISPResso2/pull/457)

- d3 plot enhancements by [@trevormartinj7](https://github.com/trevormartinj7) in [#459](https://github.com/pinellolab/CRISPResso2/pull/459)

- Add flexiguide alignment parameters by [@Colelyman](https://github.com/Colelyman) in [#491](https://github.com/pinellolab/CRISPResso2/pull/491)

- Add pyproject.toml and support numpy v2 by [@Snicker7](https://github.com/Snicker7) in [#496](https://github.com/pinellolab/CRISPResso2/pull/496)

- Add customizable samtools exclude flag by [@Colelyman](https://github.com/Colelyman) in [#503](https://github.com/pinellolab/CRISPResso2/pull/503)

- Add support for octal and comma separated samtools exclude flags ([#113](https://github.com/pinellolab/CRISPResso2/pull/113)) by [@kclem](https://github.com/kclem) in [#507](https://github.com/pinellolab/CRISPResso2/pull/507)

### FIXED
- Fix typo and move flexiguide to debug ([#77](https://github.com/pinellolab/CRISPResso2/issues/77)) by [@Colelyman](https://github.com/Colelyman) in [#438](https://github.com/pinellolab/CRISPResso2/pull/438)

- Matplotlib Compatibility Fix by [@mbowcut2](https://github.com/mbowcut2) and [@Snicker7](https://github.com/Snicker7) in [#464](https://github.com/pinellolab/CRISPResso2/pull/464)

- Fix CRISPRessoAggregate bug and other improvements ([#95](https://github.com/pinellolab/CRISPResso2/issues/95)) by [@Colelyman](https://github.com/Colelyman) in [#470](https://github.com/pinellolab/CRISPResso2/pull/470)

- Fix missing substitution in name of WGS, Compare and Meta reports by [@Colelyman](https://github.com/Colelyman) in [#498](https://github.com/pinellolab/CRISPResso2/pull/498)

- Fix `get_n_fastq` function by [@trevormartinj7](https://github.com/trevormartinj7) in [#508](https://github.com/pinellolab/CRISPResso2/pull/508)

### CHANGED
- Improvement of processing speed by
    - parallelization of alignments in [#480](https://github.com/pinellolab/CRISPResso2/pull/480)

    - memory usage reduction in [#478](https://github.com/pinellolab/CRISPResso2/pull/478) and [#509](https://github.com/pinellolab/CRISPResso2/pull/509)

- Progress percentages are displayed in the CLI output.

- Prefix the release Docker tag with a `v` by [@Colelyman](https://github.com/Colelyman) in [#434](https://github.com/pinellolab/CRISPResso2/pull/434)

- Pin versions of numpy and matplotlib in CI environment by [@Snicker7](https://github.com/Snicker7) in [#452](https://github.com/pinellolab/CRISPResso2/pull/452)

- Implement new pooled mixed-mode default behavior by [@mbowcut2](https://github.com/mbowcut2) in [#454](https://github.com/pinellolab/CRISPResso2/pull/454)

- Update README by [@Snicker7](https://github.com/Snicker7), [@mbowcut2](https://github.com/mbowcut2), [@trevormartinj7](https://github.com/trevormartinj7), [@Colelyman](https://github.com/Colelyman) and [@kclem](https://github.com/kclem) in [#456](https://github.com/pinellolab/CRISPResso2/pull/456)

- Cache conda packages in GIthub Actions by [@Colelyman](https://github.com/Colelyman) in [#466](https://github.com/pinellolab/CRISPResso2/pull/466)

- Replace zcat by [@Colelyman](https://github.com/Colelyman) in [#468](https://github.com/pinellolab/CRISPResso2/pull/468)

- Cache read merging step in CRISPRessoPooled on no_rerun by [@kclem](https://github.com/kclem) in [#467](https://github.com/pinellolab/CRISPResso2/pull/467)

- Display percentages in the CLI output by [@Colelyman](https://github.com/Colelyman) in [#473](https://github.com/pinellolab/CRISPResso2/pull/473)

- No processor pool when running in single thread by [@Snicker7](https://github.com/Snicker7) in [#474](https://github.com/pinellolab/CRISPResso2/pull/474)

- Round percentage complete in CLI and add initial 0% complete by [@Colelyman](https://github.com/Colelyman) in [#477](https://github.com/pinellolab/CRISPResso2/pull/477)

- Reduce memory usage for allele plots by [@Colelyman](https://github.com/Colelyman) in [#478](https://github.com/pinellolab/CRISPResso2/pull/478)

- Sync reports by [@Colelyman](https://github.com/Colelyman) in [#479](https://github.com/pinellolab/CRISPResso2/pull/479)

- Read Alignment Parallelization (#98) by [@trevormartinj7](https://github.com/trevormartinj7) in [#480](https://github.com/pinellolab/CRISPResso2/pull/480)

- Add `all_deletion_coordinates` to be returned by `find_indels_substitutions_legacy` function by [@Colelyman](https://github.com/Colelyman) in [#486](https://github.com/pinellolab/CRISPResso2/pull/486)

- Mckay/halt on plot fail by [@mbowcut2](https://github.com/mbowcut2) in [#494](https://github.com/pinellolab/CRISPResso2/pull/494)

- Update jinja_partials and bring Reports into sync by [@Colelyman](https://github.com/Colelyman) in [#500](https://github.com/pinellolab/CRISPResso2/pull/500)

- Update CRISPRessoPooledCORE.py by [@kclem](https://github.com/kclem) in [#502](https://github.com/pinellolab/CRISPResso2/pull/502)

- Pooled multi region map fix by [@kclem](https://github.com/kclem) in [#505](https://github.com/pinellolab/CRISPResso2/pull/505)

- Slots implementation by [@mbowcut2](https://github.com/mbowcut2) in [#509](https://github.com/pinellolab/CRISPResso2/pull/509)

- Suppress printing by [@kclem](https://github.com/kclem) in [#511](https://github.com/pinellolab/CRISPResso2/pull/511)

- Update detailed alleles table help option by [@Colelyman](https://github.com/Colelyman) in [#513](https://github.com/pinellolab/CRISPResso2/pull/513)


