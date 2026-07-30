import os
import tempfile
import unittest

from scripts.add_version import (
    add_version,
    determine_predecessor,
    scaffold_book_toml,
    version_sort_key,
    BOT_ERROR_FILE,
)


PREDECESSOR_BOOK_TOML = """[book]
authors = ["Snicker7"]
language = "en"
src = "src"
title = "CRISPResso v2.3.4"

[output.html]
theme = "theme"

[output.html.search]
enable = false
"""


def _must_not_call(*_a, **_kw):
    raise AssertionError("should not be called (idempotency short-circuit)")


class TestPredecessorAndSort(unittest.TestCase):
    def test_sort_key(self):
        self.assertEqual(version_sort_key('v2.3.10'), (2, 3, 10))

    def test_predecessor_is_immediate_lower(self):
        versions = ['v2.3.0', 'v2.3.2', 'v2.3.3', 'v2.3.4']
        self.assertEqual(determine_predecessor('v2.3.5', versions), 'v2.3.4')
        self.assertEqual(determine_predecessor('v2.3.3', versions), 'v2.3.2')

    def test_predecessor_none_when_oldest(self):
        self.assertIsNone(determine_predecessor('v2.3.0', ['v2.3.0', 'v2.3.1']))


class TestScaffoldBookToml(unittest.TestCase):
    def test_title_substituted_from_predecessor(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, 'v2.3.4'))
            with open(os.path.join(tmp, 'v2.3.4', 'book.toml'), 'w') as fh:
                fh.write(PREDECESSOR_BOOK_TOML)
            os.makedirs(os.path.join(tmp, 'v2.3.5', 'src'))

            scaffold_book_toml(tmp, 'v2.3.5', 'v2.3.4')

            with open(os.path.join(tmp, 'v2.3.5', 'book.toml')) as fh:
                content = fh.read()

            self.assertIn('title = "CRISPResso v2.3.5"', content)
            self.assertNotIn('v2.3.4', content)  # old version fully replaced
            # Non-title content is preserved.
            self.assertIn('authors = ["Snicker7"]', content)
            self.assertIn('[output.html]', content)

    def test_fallback_template_when_no_predecessor(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, 'v2.3.0', 'src'))
            scaffold_book_toml(tmp, 'v2.3.0', None)
            with open(os.path.join(tmp, 'v2.3.0', 'book.toml')) as fh:
                content = fh.read()
            self.assertIn('title = "CRISPResso v2.3.0"', content)


class TestAddVersion(unittest.TestCase):
    def test_idempotent_when_dir_exists(self):
        # If the version dir already exists, no pipeline step should run.
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, 'v2.3.5', 'src'))
            rc = add_version('v2.3.5', tmp, _check_files=_must_not_call, _generate=_must_not_call)
            self.assertEqual(rc, 0)
            self.assertFalse(os.path.exists(os.path.join(tmp, BOT_ERROR_FILE)))

    def test_invalid_tag_writes_bot_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            rc = add_version('not-a-tag', tmp)
            self.assertEqual(rc, 1)
            with open(os.path.join(tmp, BOT_ERROR_FILE)) as fh:
                self.assertIn('Invalid tag', fh.read())

    def test_generate_failure_writes_bot_error(self):
        def boom(_root):
            raise RuntimeError('args.json 404')

        def noop(_root):
            pass

        with tempfile.TemporaryDirectory() as tmp:
            # A predecessor so existing_versions() is non-empty.
            os.makedirs(os.path.join(tmp, 'v2.3.4', 'src'))
            rc = add_version('v2.3.5', tmp, _check_files=noop, _generate=boom)
            self.assertEqual(rc, 1)
            self.assertTrue(os.path.exists(os.path.join(tmp, BOT_ERROR_FILE)))
            with open(os.path.join(tmp, BOT_ERROR_FILE)) as fh:
                self.assertIn('args.json 404', fh.read())

    def test_success_path_scaffolds_and_clears_error(self):
        calls = {'check_files': False, 'generate': False}

        def fake_check_files(root):
            calls['check_files'] = True
            # check_files.sh would create the new version's src/SUMMARY.md etc.

        def fake_generate(root):
            calls['generate'] = True

        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, 'v2.3.4'))
            with open(os.path.join(tmp, 'v2.3.4', 'book.toml'), 'w') as fh:
                fh.write(PREDECESSOR_BOOK_TOML)
            # Stale error marker from a prior failed run should be cleared.
            with open(os.path.join(tmp, BOT_ERROR_FILE), 'w') as fh:
                fh.write('old failure')

            # NOTE: do NOT pre-create v2.3.5/ here -- that would trip the
            # idempotency short-circuit. add_version() creates the dir itself.
            rc = add_version('v2.3.5', tmp, _check_files=fake_check_files, _generate=fake_generate)

            self.assertEqual(rc, 0)
            self.assertTrue(calls['check_files'])
            self.assertTrue(calls['generate'])
            self.assertFalse(os.path.exists(os.path.join(tmp, BOT_ERROR_FILE)))
            with open(os.path.join(tmp, 'v2.3.5', 'book.toml')) as fh:
                self.assertIn('title = "CRISPResso v2.3.5"', fh.read())


if __name__ == '__main__':
    unittest.main()
