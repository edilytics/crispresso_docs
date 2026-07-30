import os
import tempfile
import unittest

import generate


class TestVersionSort(unittest.TestCase):
    def test_tuple_key_orders_numerically(self):
        self.assertEqual(generate.version_sort_key('v2.3.2'), (2, 3, 2))
        self.assertEqual(generate.version_sort_key('v2.3.10'), (2, 3, 10))

    def test_v2_3_10_sorts_after_v2_3_2(self):
        # The whole reason this exists: lexical sort puts v2.3.10 before v2.3.2.
        versions = ['v2.3.10', 'v2.3.2', 'v2.3.3', 'v2.3.9']
        self.assertEqual(
            sorted(versions, key=generate.version_sort_key),
            ['v2.3.2', 'v2.3.3', 'v2.3.9', 'v2.3.10'],
        )

    def test_lexical_sort_would_be_wrong(self):
        # Guard: confirm the bug we're fixing actually exists with plain sort.
        self.assertEqual(sorted(['v2.3.10', 'v2.3.2']), ['v2.3.10', 'v2.3.2'])


class TestGetVersions(unittest.TestCase):
    def _setup(self, tmp, names):
        for n in names:
            os.makedirs(os.path.join(tmp, n, 'src'))

    def test_discovers_and_sorts_versions(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup(tmp, ['v2.3.0', 'v2.3.2', 'v2.3.10', 'v2.3.3'])
            self.assertEqual(
                generate.get_versions(tmp),
                ['v2.3.0', 'v2.3.2', 'v2.3.3', 'v2.3.10'],
            )

    def test_filters_non_version_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            # latest (no v), v2.3 (incomplete), v2.3.3-rc (prerelease) must drop out.
            self._setup(tmp, ['latest', 'v2.3', 'v2.3.3-rc', 'v2.3.4', 'vendor'])
            self.assertEqual(generate.get_versions(tmp), ['v2.3.4'])

    def test_empty_when_no_versions(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._setup(tmp, ['latest', 'docs'])
            self.assertEqual(generate.get_versions(tmp), [])


if __name__ == '__main__':
    unittest.main()
