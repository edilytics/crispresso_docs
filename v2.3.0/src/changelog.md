# Changelog

## v2.3.0 - Targeting Minato - 04/10/2024
### ADDED
- Guardrails (checking experimental conditions and raising warnings) by [@Snicker7](https://github.com/Snicker7)

- Enable quantification by sgRNA by [@kclem](https://github.com/kclem) in [#348](https://github.com/pinellolab/CRISPResso2/pull/348)

### FIXED
- Fix samtools piping by [@Colelyman](https://github.com/Colelyman) in [#325](https://github.com/pinellolab/CRISPResso2/pull/325)

- Fix for recent Matplotlib v3.8 by [@mbowcut2](https://github.com/mbowcut2) in [#346](https://github.com/pinellolab/CRISPResso2/pull/346)

- Fix Matplotlib breaking change issue by [@mbowcut2](https://github.com/mbowcut2) in [#352](https://github.com/pinellolab/CRISPResso2/pull/352)

- Fix assigning multiple qwc by [@Snicker7](https://github.com/Snicker7) in [#375](https://github.com/pinellolab/CRISPResso2/pull/375)

- Fix interleaved fastq input in CRISPRessoPooled and suppress CRISPRessoWGS params by [@Colelyman](https://github.com/Colelyman) in [#392](https://github.com/pinellolab/CRISPResso2/pull/392)

- Fix [#367](https://github.com/pinellolab/CRISPResso2/issues/367), reads only align to prime edited amplicon, not to reference by [@mbowcut2](https://github.com/mbowcut2) in [#393](https://github.com/pinellolab/CRISPResso2/pull/393)

- Fix the assignment of multiple quantification window coordinates by [@Snicker7](https://github.com/Snicker7) in [#403](https://github.com/pinellolab/CRISPResso2/pull/403)

- Fix `space` character in README by [@DennyDai](https://github.com/DennyDai) in [#400](https://github.com/pinellolab/CRISPResso2/pull/400)

- Fix Jinja2 undefined variables by [@Colelyman](https://github.com/Colelyman) in [#417](https://github.com/pinellolab/CRISPResso2/pull/417)

### CHANGED
- Flash and Trimmomatic are replaced with Fastp by [@trevormartinj7](https://github.com/trevormartinj7), [@Snicker7](https://github.com/Snicker7), and [@Colelyman](https://github.com/Colelyman)

- Failed runs are displayed with the error by [@trevormartinj7](https://github.com/trevormartinj7)

- Replace link to CRISPResso schematic with raw URL in README by [@Colelyman](https://github.com/Colelyman) in [#329](https://github.com/pinellolab/CRISPResso2/pull/329)

- Prime editing alignment params by [@kclem](https://github.com/kclem) in [#336](https://github.com/pinellolab/CRISPResso2/pull/336)

- Run unit tests via Github Actions and fix matplotlib character issue by [@Snicker7](https://github.com/Snicker7) and [@mbowcut2](https://github.com/mbowcut2) in [#386](https://github.com/pinellolab/CRISPResso2/pull/386)

- Remove future Pandas warnings and sort CRISPRessoCompare tables by [@mbowcut2](https://github.com/mbowcut2) and [@Snicker7](https://github.com/Snicker7) in [#389](https://github.com/pinellolab/CRISPResso2/pull/389)

- Run integration tests on every push by [@Snicker7](https://github.com/Snicker7) in [#394](https://github.com/pinellolab/CRISPResso2/pull/394)

- Move read filtering to after merging in CRISPResso by [@Colelyman](https://github.com/Colelyman) in [#397](https://github.com/pinellolab/CRISPResso2/pull/397)

- Decrease Docker image size and fix PE naming and parameter behavior by [@Colelyman](https://github.com/Colelyman), [@Snicker7](https://github.com/Snicker7) and [@mbowcut2](https://github.com/mbowcut2) in [#404](https://github.com/pinellolab/CRISPResso2/pull/404)


