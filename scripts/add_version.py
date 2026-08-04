#!/usr/bin/env python3
"""Add a new docs version for a CRISPResso2 release tag.

Pipeline: scaffold from the previous version -> check_files.sh (dropdowns,
sidebar, tool files) -> template-copy book.toml -> generate.py (parameters,
short_usage, changelog).

Idempotent: if the version directory already exists this is a no-op (exit 0).

Failure handling (premise 6): on any error the partial state is left in place
and a ``BOT_ERROR.txt`` marker is written at the repo root, then the process
exits non-zero. The PR-preview workflow treats that marker as a deterministic
red-CI signal, so "failing CI" reliably means a human must look upstream.

The network/subprocess steps are isolated in small functions so the pure logic
(version math, book.toml templating, idempotency, failure marker) is testable
without touching the network.
"""
import os
import re
import sys
import subprocess
import traceback

# Repo root = parent of the scripts/ directory.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_TAG_RE = re.compile(r'^v\d+\.\d+\.\d+$')
BOT_ERROR_FILE = 'BOT_ERROR.txt'


def version_sort_key(tag):
    """Numeric sort key for 'vX.Y.Z' tags (v2.3.10 > v2.3.2)."""
    return tuple(int(p) for p in tag.lstrip('v').split('.'))


def existing_versions(root):
    """Documented version dirs under ``root``, semver-sorted ascending."""
    import glob
    tags = [os.path.basename(d.rstrip('/')) for d in glob.glob(os.path.join(root, 'v*/'))]
    return sorted([t for t in tags if _TAG_RE.match(t)], key=version_sort_key)


def determine_predecessor(tag, versions):
    """Highest existing version strictly less than ``tag``, or None."""
    preds = [v for v in versions if version_sort_key(v) < version_sort_key(tag)]
    return preds[-1] if preds else None


def scaffold_book_toml(root, tag, predecessor):
    """Create ``<root>/<tag>/book.toml`` from the predecessor, substituting the
    version into the title line. Falls back to a minimal template if there is
    no predecessor or it lacks a book.toml."""
    target = os.path.join(root, tag, 'book.toml')
    if predecessor:
        src = os.path.join(root, predecessor, 'book.toml')
        if os.path.exists(src):
            with open(src) as fh:
                content = fh.read()
            content = re.sub(
                r'title = "CRISPResso[^"]*"',
                f'title = "CRISPResso {tag}"',
                content,
            )
            with open(target, 'w') as fh:
                fh.write(content)
            return
    # Minimal fallback.
    with open(target, 'w') as fh:
        fh.write(
            f'[book]\nauthors = ["docs-bot"]\nlanguage = "en"\nsrc = "src"\n'
            f'title = "CRISPResso {tag}"\n\n[output.html]\ntheme = "theme"\n\n'
            f'[output.html.search]\nenable = false\n'
        )


def run_check_files(root):
    """Run check_files.sh to populate the new version + refresh dropdowns/sidebar."""
    subprocess.run(['bash', 'check_files.sh'], cwd=root, check=True)


def run_generate(root):
    """Run generate.py to (re)generate parameters/short_usage/changelog."""
    subprocess.run([sys.executable, 'generate.py'], cwd=root, check=True)


def write_bot_error(root, message):
    with open(os.path.join(root, BOT_ERROR_FILE), 'w') as fh:
        fh.write(message)


def clear_bot_error(root):
    path = os.path.join(root, BOT_ERROR_FILE)
    if os.path.exists(path):
        os.remove(path)


def add_version(tag, root=ROOT, _check_files=run_check_files, _generate=run_generate):
    """Add docs for ``tag`` under ``root``.

    Returns 0 on success or idempotent no-op, 1 on failure (with BOT_ERROR.txt
    written). The ``_check_files`` / ``_generate`` hooks exist for testing.
    """
    if not _TAG_RE.match(tag):
        write_bot_error(root, f"Invalid tag {tag!r}: expected vX.Y.Z")
        return 1

    version_dir = os.path.join(root, tag)
    if os.path.isdir(version_dir):
        # Already documented -> nothing to do (idempotent).
        return 0

    try:
        predecessor = determine_predecessor(tag, existing_versions(root))
        os.makedirs(os.path.join(version_dir, 'src'), exist_ok=True)

        # 1. Populate tool files + refresh dropdowns/sidebar/SUMMARY for all versions.
        _check_files(root)

        # 2. book.toml is not handled by check_files.sh -> template-copy it.
        scaffold_book_toml(root, tag, predecessor)

        # 3. Generate parameters / short_usage / changelog (hits upstream network).
        _generate(root)

        clear_bot_error(root)
        return 0
    except Exception as exc:  # noqa: BLE001 - any failure => red-CI signal
        write_bot_error(root, f"add_version failed for {tag}:\n\n{traceback.format_exc()}")
        print(f"::error::add_version failed for {tag}: {exc}", file=sys.stderr)
        return 1


def main(argv):
    if len(argv) != 2:
        print(f"usage: {argv[0]} <vX.Y.Z>", file=sys.stderr)
        return 2
    return add_version(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv))
