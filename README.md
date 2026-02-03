# crispresso_docs
Documentation website for CRISPResso.

## Prerequisites

- `mdbook` - Install via cargo (`cargo install mdbook`) or download from [releases](https://github.com/rust-lang/mdBook/releases)
- Python 3.8+
- Pagefind - Install via pip: `pip install 'pagefind[extended]'`

## Quick Start

```bash
# Install Python dependencies
pip install -r requirements.txt

# Build and serve locally
make serve
```

The documentation will be available at `http://localhost:3000`.

## Adding a New Version

1. Create a new version directory (i.e. v2.4.2)
2. Run `bash ./check_files.sh` to copy tool folder and files and update dropdowns
3. Run `python generate.py` to create usage and parameter files
4. Change directories to your new version with `cd`
5. Run `mdbook init --theme` to create your version book files
6. Return to the parent directory with `cd ..`
7. Run `make serve` to generate the books and serve on `localhost:3000`
8. Make sure everything is copied over correctly and make any necessary version specific changes.

## Search

This documentation uses [Pagefind](https://pagefind.app/) for search functionality:

- **Main site**: Searches across all versions
- **Version pages**: Searches only within that specific version

The search index is automatically built during the build process.