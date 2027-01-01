"""部署标识在 PWA 生成完毕后写入，仅允许约定的单行 HTML。"""
import tempfile
import unittest
from pathlib import Path

import pack_site
from studio_publish import MARK, first_only, read_tree


class TestReleaseEntry(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.site = self.root / 'dist'
        self.site.mkdir()
        (self.site / 'index.html').write_bytes(b'<head>\n    <meta charset="UTF-8" />\n</head>')
        (self.site / 'sw.js').write_bytes(b'unchanged')
        self.flag = self.root / 'studio-deploy.html'
        self.mark = MARK + b'\n'

    def test_unchanged_worker_and_exact_entry(self):
        before = read_tree(self.site)
        pack_site.mark_entry(self.site, self.flag)
        self.assertEqual(before, read_tree(self.site))
        self.flag.write_bytes(self.mark)
        pack_site.mark_entry(self.site, self.flag)
        self.assertTrue(first_only(before, read_tree(self.site)))
        with self.assertRaises(ValueError):
            pack_site.mark_entry(self.site, self.flag)

    def test_invalid_marker(self):
        before = read_tree(self.site)
        for content in [b' ', b'    ' + self.mark, self.mark + b' ', self.mark * 2]:
            self.flag.write_bytes(content)
            with self.assertRaises(ValueError):
                pack_site.mark_entry(self.site, self.flag)
        self.flag.unlink()
        self.flag.symlink_to(self.site / 'sw.js')
        with self.assertRaises(ValueError):
            pack_site.mark_entry(self.site, self.flag)
        self.assertEqual(before, read_tree(self.site))
