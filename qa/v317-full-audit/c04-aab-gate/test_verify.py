from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import unittest
import warnings
from zipfile import ZipFile

from verify import main

ASSET = "base/assets/www/index.html"
EXPECTED = hashlib.sha256(b"<html>V317 fixture</html>").hexdigest()


class ContentGateTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "sample.aab"

    def bundle(self, pairs):
        with ZipFile(self.path, "w") as bundle, warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            for name, body in pairs:
                bundle.writestr(name, body)

    def run_gate(self, expected=EXPECTED):
        with redirect_stdout(StringIO()) as output:
            status = main([str(self.path), expected])
        return status, json.loads(output.getvalue())

    def test_exact_payload(self):
        self.bundle([(ASSET, b"<html>V317 fixture</html>")])
        status, result = self.run_gate()
        self.assertEqual(status, 0)
        self.assertEqual(result["actual_html_sha256"], EXPECTED)

    def test_reject_previous_payload(self):
        self.bundle([(ASSET, b"<html>V316 fixture</html>")])
        self.assertEqual(self.run_gate()[1]["result"], "hash_mismatch")

    def test_reject_duplicate_payload(self):
        self.bundle([(ASSET, b"old"), (ASSET, b"<html>V317 fixture</html>")])
        self.assertEqual(self.run_gate()[1]["result"], "asset_not_unique")

    def test_reject_wrong_path(self):
        self.bundle([("base/assets/index.html", b"<html>V317 fixture</html>")])
        self.assertEqual(self.run_gate()[0], 2)
        self.assertEqual(self.run_gate()[1]["result"], "asset_not_unique")

    def test_reject_unreadable_archive(self):
        self.path.write_bytes(b"not an archive")
        self.assertEqual(self.run_gate()[1]["result"], "unreadable_bundle")

    def test_reject_invalid_expected_sha(self):
        self.assertEqual(self.run_gate("V317")[1]["result"], "invalid_expected_sha256")
