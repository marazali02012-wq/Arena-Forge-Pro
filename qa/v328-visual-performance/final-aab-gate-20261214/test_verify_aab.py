from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import unittest
import warnings
from unittest.mock import patch
import zipfile

import verify_aab as gate

PAYLOAD = b"<p>fixture</p>"
XML = b'''<manifest xmlns:android="http://schemas.android.com/apk/res/android"
package="com.arenaforgepro.game" android:versionCode="328" android:versionName="3.60.328">
<uses-sdk android:minSdkVersion="24" android:targetSdkVersion="36"/></manifest>'''

class GateTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.file = Path(td.name) / "sample.aab"
        self.jar = Path(td.name) / "bundletool.jar"

    def make(self, *, omit=None, added=(), html=PAYLOAD):
        with warnings.catch_warnings(), zipfile.ZipFile(self.file, "w") as z:
            warnings.simplefilter("ignore", UserWarning)
            for n in gate.REQUIRED - {omit}:
                z.writestr(n, html if n == gate.HTML else b"entry")
            for n in added:
                z.writestr(n, b"extra")

    def check(self, xml=XML):
        with patch.object(gate, "PIN", sha256(PAYLOAD).hexdigest()), \
             patch.object(gate, "HTML_SIZE", len(PAYLOAD)), \
             patch.object(gate, "bundletool_manifest", return_value=xml):
            return gate.verify(self.file, self.jar, 328, "3.60.328")

    def test_exact_fixture(self):
        self.make()
        self.assertEqual(self.check()["htmlSha256"], sha256(PAYLOAD).hexdigest())

    def test_reject_equal_size_stale_game(self):
        self.make(html=PAYLOAD.replace(b"fixture", b"another"))
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.check()

    def test_reject_wrong_size(self):
        self.make(html=PAYLOAD + b"!")
        with self.assertRaisesRegex(ValueError, "size"):
            self.check()

    def test_reject_duplicate_game(self):
        self.make(added=(gate.HTML,))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.check()

    def test_reject_missing_manifest(self):
        self.make(omit="base/manifest/AndroidManifest.xml")
        with self.assertRaisesRegex(ValueError, "required"):
            self.check()

    def test_reject_signature_markers(self):
        for n in ("META-INF/cert.SF", "meta-inf/cert.rsa", "META-INF/SIG-CUSTOM"):
            with self.subTest(n=n):
                self.make(added=(n,))
                with self.assertRaisesRegex(ValueError, "signature"):
                    self.check()

    def test_reject_bad_crc_in_non_html_entry(self):
        self.make()
        raw = self.file.read_bytes()
        self.file.write_bytes(raw.replace(b"entry", b"XXXXX", 1))
        with self.assertRaisesRegex(ValueError, "CRC"):
            self.check()

    def test_reject_wrong_manifest_fields(self):
        self.make()
        for x, y in ((b".game", b".test"), (b'"328"', b'"327"'), (b"3.60.328", b"3.60.327"),
                     (b'"36"', b'"35"'), (b'"24"', b'"21"')):
            with self.subTest(x=x):
                with self.assertRaises(ValueError):
                    self.check(XML.replace(x, y))

    def test_bundletool_failure_does_not_decode_manifest(self):
        with patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "java")) as run:
            with self.assertRaises(subprocess.CalledProcessError):
                gate.bundletool_manifest(self.file, self.jar)
            self.assertEqual(run.call_count, 1)

    def test_manifest_read_from_same_bundle(self):
        with patch.object(subprocess, "run", side_effect=[
                subprocess.CompletedProcess([], 0), subprocess.CompletedProcess([], 0, stdout=XML)]) as run:
            self.assertEqual(gate.bundletool_manifest(self.file, self.jar), XML)
            for call in run.call_args_list:
                self.assertIn(f"--bundle={self.file}", call.args[0])
            self.assertIn("--module=base", run.call_args_list[1].args[0])

    def test_changed_bundle_during_verification_rejected(self):
        self.make()
        with patch.object(gate, "PIN", sha256(PAYLOAD).hexdigest()), \
             patch.object(gate, "HTML_SIZE", len(PAYLOAD)), \
             patch.object(gate, "bundletool_manifest", return_value=XML), \
             patch.object(gate, "digest_file", side_effect=["before", "after"]):
            with self.assertRaisesRegex(ValueError, "bundle changed"):
                gate.verify(self.file, self.jar, 328, "3.60.328")

if __name__ == "__main__":
    unittest.main()
