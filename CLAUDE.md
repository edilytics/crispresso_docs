# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Multi-version documentation site for CRISPResso, a genome editing analysis software suite. Built with mdbook and Pagefind for search.

## Build Commands

```bash
# Build and serve locally (requires mamba/conda environment "docs")
conda activate docs
make serve              # Builds all versions + serves on http://localhost:3000

# Build only (no serve)
make build              # or: ./build_all.sh

# Generate parameter docs from CRISPResso2 repo
python generate.py      # Fetches args.json and creates parameters.md for each version
```

## Architecture

### Directory Structure

- `src/` - Meta-book (landing page, about, installation)
- `v2.3.X/` - Version-specific documentation, each with its own `book.toml` and `src/`
- `latest/` - Auto-copied from most recent version during build
- `book/` - Build output (all versions combined)
- `index.hbs` - Custom mdbook theme template with Pagefind integration
- `theme/` - Base theme assets

### Build Process (build_all.sh)

1. Copy latest version content to `latest/`
2. Build each version's mdbook with version-specific theme
3. Run Pagefind on each version for local search
4. Build meta-book (landing page)
5. Copy all version outputs into `book/`
6. Configure global Pagefind: exclude `latest/` (duplicate), add version to titles, sort newer first
7. Run global Pagefind index

### Search Behavior

- **Version-specific search** (`/v2.3.3/`): Shows page titles only (e.g., "Parameters")
- **Global search** (main site): Shows "Page (version)" format, sorted newest first
- Excludes: `print.html`, `index.html`, and entire `latest/` directory from global index

### Adding a New Version

1. Create directory `vX.X.X/`
2. Run `bash ./check_files.sh` - copies tool files from previous version, updates dropdowns
3. Run `python generate.py` - generates parameter docs from CRISPResso2 repo
4. `cd vX.X.X && mdbook init --theme`
5. Update `generate.py` to include new version in the list
6. Run `make serve` to verify

## Key Files

- `generate.py` - Downloads args.json from CRISPResso2 GitHub, generates `parameters.md` and `short_usage.md` for each tool
- `check_files.sh` - Copies missing files from previous versions, updates version dropdowns in `version.md` and `index.hbs`
- `index.hbs` - Custom theme with Pagefind UI, version selector dropdown, keyboard shortcuts

## Dependencies

- mdbook (Rust)
- Python 3.8+ with `pagefind[extended]` package
- Mamba/conda environment named "docs" with pagefind installed
