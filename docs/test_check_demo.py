from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_demo import findings


class DemoCheck(unittest.TestCase):
    def test_target_required(self):
        with TemporaryDirectory() as folder:
            self.assertEqual(len(list(findings(Path(folder)))), 1)

    def test_metadata_and_secondary_page(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            home = root / "index.html"
            home.write_text('<section id="inside-system">Sample</section>')
            self.assertEqual(list(findings(root)), [])
            (root / "old.html").write_text(
                '<meta content="Built and tested in a real shop">Live Today '
                'https://APP.counterrow.com https://demo.counterrow.com/shop'
            )
            self.assertEqual(len(list(findings(root))), 4)
