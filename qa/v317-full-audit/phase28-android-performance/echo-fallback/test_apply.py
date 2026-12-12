import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from apply import EXPECTED, OLD, NEW, apply, revert

SHA=lambda b: hashlib.sha256(b).hexdigest()
BASE=Path(os.environ['PHASE28_HTML'])

class SourceTests(unittest.TestCase):
    def test_exact_and_reverse(self):
        stock=BASE.read_bytes()
        self.assertEqual(SHA(stock),EXPECTED)
        candidate=apply(stock)
        self.assertEqual(candidate.count(NEW),1)
        self.assertEqual(candidate.count(OLD),0)
        changes=len(candidate)-len(stock)
        self.assertEqual(changes,len(NEW)-len(OLD))
        self.assertEqual(revert(candidate),stock)
        self.assertEqual(candidate.count(b'#af203Intro{position:fixed;inset:0;'),1)

    def test_wrong_source_rejected(self):
        with self.assertRaisesRegex(ValueError,'Phase 28 SHA'):
            apply(b'test'+OLD)

    def test_reverse_rejects_other_change(self):
        candidate=apply(BASE.read_bytes())
        with self.assertRaisesRegex(ValueError,'Phase 28 SHA'):
            revert(candidate+b'\n')

    def test_reverse_rejects_missing_unique_marker(self):
        with self.assertRaisesRegex(ValueError,'exactly one'):
            revert(NEW+NEW)
