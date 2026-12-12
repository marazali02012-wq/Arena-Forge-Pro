import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from gate import inspect_html,preflight

A=b'<meta name="afp-build" content="v3.60.316" />'
B=b'<title>Arena Forge Pro v3.60.316</title>'
STOCK=A+b'\n'+B+b'\n<main>verified</main>'
NEW=STOCK.replace(b'3.60.316',b'3.60.777')
H=hashlib.sha256(STOCK).hexdigest()

class TestGate(unittest.TestCase):
    def test_only_two_version_fields_can_change(self):
        r=inspect_html((NEW[:20],NEW[20:]),777,316,H)
        self.assertEqual(r['normalized_verified_html_sha256'],H)
        self.assertTrue(r['metadata_only'])

    def test_stale_or_inconsistent_html_rejected(self):
        for source in (STOCK,STOCK.replace(A,A.replace(b'316',b'777')),NEW.replace(b'verified',b'stale')):
            with self.assertRaises(ValueError):inspect_html([source],777,316,H)

    def test_reused_downgraded_and_unverified_floors_rejected(self):
        for approved,floor in ((316,316),(315,316),(777,309),(777,900)):
            with self.assertRaisesRegex(ValueError,'verified native version floor'):
                inspect_html([NEW],approved,floor,H)

    def test_duplicate_markers_rejected(self):
        with self.assertRaisesRegex(ValueError,'Unique'):
            inspect_html([NEW+A],777,316,H)

    def test_preflight_rejects_stale_properties_before_io(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp);(p/'version.properties').write_text('versionCode=309\n')
            with self.assertRaisesRegex(ValueError,'version.properties'):
                preflight(p,777,316)

    def test_preflight_rejects_changed_wrapper(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp);(p/'version.properties').write_text('versionCode=777\n')
            (p/'app').mkdir();(p/'app/build.gradle').write_text('wrong')
            with self.assertRaisesRegex(ValueError,'wrapper Gradle changed'):
                preflight(p,777,316)
