#!/usr/bin/env python3
"""
Pagefind indexing script for CRISPResso documentation.

Creates two types of search indexes:
1. Global index - searches across all versions (for the main site)
2. Version-specific indexes - searches only within each version

Usage:
    python pagefind_index.py [--book-dir BOOK_DIR]
"""

import asyncio
import argparse
import os
import glob
from pathlib import Path

# Check if pagefind is available
try:
    from pagefind.service import PagefindService
except ImportError:
    print("Error: pagefind package not installed.")
    print("Install with: pip install 'pagefind[extended]'")
    exit(1)


async def create_version_index(version_dir: Path, output_bundle_path: str = "pagefind"):
    """
    Create a Pagefind index for a specific version directory.

    Args:
        version_dir: Path to the version directory (e.g., book/latest, book/v2.3.3)
        output_bundle_path: Name of the pagefind bundle directory
    """
    print(f"  Indexing {version_dir.name}...")

    async with PagefindService() as service:
        index, err = await service.create_index()
        if err:
            print(f"    Error creating index: {err}")
            return

        # Add the version directory to the index
        add_result, err = await index.add_directory(
            str(version_dir),
            glob="**/*.html"
        )
        if err:
            print(f"    Error adding directory: {err}")
            return

        print(f"    Added {add_result.get('page_count', 0)} pages")

        # Write the index files to the version directory
        output_path = version_dir / output_bundle_path
        write_result, err = await index.write_files(
            output_path=str(output_path)
        )
        if err:
            print(f"    Error writing files: {err}")
            return

        print(f"    Index written to {output_path}")


async def create_global_index(book_dir: Path, output_bundle_path: str = "pagefind"):
    """
    Create a global Pagefind index for the entire documentation site.
    This allows searching across all versions from the main site.

    Args:
        book_dir: Path to the book output directory
        output_bundle_path: Name of the pagefind bundle directory
    """
    print("  Creating global index...")

    async with PagefindService() as service:
        index, err = await service.create_index()
        if err:
            print(f"    Error creating index: {err}")
            return

        # Add the entire book directory to the global index
        add_result, err = await index.add_directory(
            str(book_dir),
            glob="**/*.html"
        )
        if err:
            print(f"    Error adding directory: {err}")
            return

        print(f"    Added {add_result.get('page_count', 0)} pages")

        # Write the global index to the book root
        output_path = book_dir / output_bundle_path
        write_result, err = await index.write_files(
            output_path=str(output_path)
        )
        if err:
            print(f"    Error writing files: {err}")
            return

        print(f"    Global index written to {output_path}")


async def main():
    parser = argparse.ArgumentParser(
        description="Create Pagefind search indexes for CRISPResso documentation"
    )
    parser.add_argument(
        "--book-dir",
        type=str,
        default="book",
        help="Path to the built book directory (default: book)"
    )
    args = parser.parse_args()

    book_dir = Path(args.book_dir).resolve()

    if not book_dir.exists():
        print(f"Error: Book directory '{book_dir}' does not exist.")
        print("Please run 'make build' or 'bash build_all.sh' first.")
        exit(1)

    print(f"Creating Pagefind indexes in {book_dir}")
    print()

    # Find all version directories (v*/ and latest/)
    version_dirs = []
    for item in book_dir.iterdir():
        if item.is_dir() and (item.name.startswith('v') or item.name == 'latest'):
            version_dirs.append(item)

    # Sort version directories
    version_dirs.sort(key=lambda x: x.name)

    # Create version-specific indexes
    print("Creating version-specific indexes:")
    for version_dir in version_dirs:
        await create_version_index(version_dir)

    print()

    # Create global index for the main site
    print("Creating global index:")
    await create_global_index(book_dir)

    print()
    print("Pagefind indexing complete!")


if __name__ == "__main__":
    asyncio.run(main())
