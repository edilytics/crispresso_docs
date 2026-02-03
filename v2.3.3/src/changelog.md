# Changelog

## v2.3.3 - Activity Fulton - 07/01/2025
### ADDED
- Asymmetrical Allele Plots by [@mbowcut2](https://github.com/mbowcut2) and [@Colelyman](https://github.com/Colelyman) in [#527](https://github.com/pinellolab/CRISPResso2/pull/527)

- Native CRISPResso Paired End Read Merging by [@Colelyman](https://github.com/Colelyman) and [@Snicker7](https://github.com/Snicker7) in [#537](https://github.com/pinellolab/CRISPResso2/pull/537)

- Support for amplicon names with emojis 🎉🤩 and other non-standard characters by [@kclem](https://github.com/kclem) in [`1455609`](https://github.com/pinellolab/CRISPResso2/commit/14556097fe23ef114071a7b3361c5a5c59b2919b)

- Multiplexing for CRISPRessoPooled subruns in [`1455609`](https://github.com/pinellolab/CRISPResso2/commit/14556097fe23ef114071a7b3361c5a5c59b2919b)

### FIXED
- Fix setting of 99%ile in negative direction for deletions plot in [`90ac42a`](https://github.com/pinellolab/CRISPResso2/commit/90ac42a7a74b88e1e249e72b5e87c9c3db21e1c9)

### CHANGED
- Make fig_filename_root default to None, in which case the figure is shown interactively (e.g. in a jupyter notebook) in [`c2a10c4`](https://github.com/pinellolab/CRISPResso2/commit/c2a10c4fd296e49a987176d2af7ce1a7507465c2)

- Don't rerun if --no_rerun is set but --verbosity has changed in [`6562a08`](https://github.com/pinellolab/CRISPResso2/commit/6562a08ac69b1ff7928c9cb3cb325466a4f17f07)

### REMOVED
- Remove warning for zipping nonexistant files in [`3784ea5`](https://github.com/pinellolab/CRISPResso2/commit/3784ea5e4bd35190c83b838f20b0bbd4955fee39)


