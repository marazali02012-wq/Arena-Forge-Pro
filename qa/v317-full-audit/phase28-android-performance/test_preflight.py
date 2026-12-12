import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from warnings import catch_warnings, simplefilter
from zipfile import ZipFile
from preflight import inspect


class Preflight(unittest.TestCase):
    def make(self, kind="aab", payload=b"sample", duplicate=False, manifest=True):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / f"sample.{kind}"
        prefix = "base/" if kind == "aab" else ""
        with ZipFile(path, "w") as z:
            z.writestr(prefix + "assets/www/index.html", payload)
            if manifest:
                z.writestr("base/manifest/AndroidManifest.xml" if prefix else "AndroidManifest.xml", b"fixture")
            if duplicate:
                with catch_warnings():
                    simplefilter("ignore", UserWarning)
                    z.writestr(prefix + "assets/www/index.html", b"shadow")
        return path

    def test_two_formats_match(self):
        for kind in ("aab", "apk"):
            r = inspect(self.make(kind), hashlib.sha256(b"sample").hexdigest())
            self.assertTrue(r["exact_html"])
            self.assertEqual(r["cryptographic_signature_validation"], "not-run")

    def test_stale_payload(self):
        self.assertFalse(inspect(self.make(), hashlib.sha256(b"other").hexdigest())["exact_html"])

    def test_duplicate_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "duplicate ZIP"):
            inspect(self.make(duplicate=True), "")

    def test_missing_manifest_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "missing app manifest"):
            inspect(self.make(manifest=False), "")


if __name__ == "__main__":
    unittest.main()
