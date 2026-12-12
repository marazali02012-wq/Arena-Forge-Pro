import mmap
from pathlib import Path
import os
import unittest
from unittest.mock import patch
from compose import A,B,BASE,C,D,M, offsets,validate,replace,digest,equal

EXACT=Path(os.environ['PHASE28_HTML'])

class TestCompose(unittest.TestCase):
    def test_exact_virtual_forward_and_reverse(self):
        with EXACT.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
            orig=[(m,0,len(m))]
            merged,report=validate(orig)
            self.assertEqual(report['combined_sha256'],M)
            restored,_=validate(merged,True)
            self.assertTrue(equal(orig,restored))
            self.assertEqual(digest(restored),BASE)
            self.assertEqual(report['combined_bytes']-report['base_bytes'],68)

    def test_chunk_and_piece_boundary(self):
        parts=[(b'xabc',0,4),(b'defx',0,4),(b'xxxx',0,4)]
        with patch('compose.CHUNK',3):
            self.assertEqual(list(offsets(parts,b'abcdef')), [1])
            self.assertEqual(list(offsets(parts,b'x')), [0,7,8,9,10,11])
            self.assertTrue(equal(replace(parts,b'abcdef',b'ABCDEF'),[(b'xABCDEFxxxxx',0,12)]))

    def test_wrong_base_or_wrong_reverse_rejected(self):
        with self.assertRaisesRegex(ValueError,'Wrong Phase 28'):
            validate([(A,0,len(A))])
        with self.assertRaisesRegex(ValueError,'Wrong combined'):
            validate([(D,0,len(D))],True)

    def test_duplicate_and_preapplied_rejected(self):
        for p in [[(A+A,0,len(A+A))],[(A+B,0,len(A+B))],[(D,0,len(D))]]:
            with self.assertRaisesRegex(ValueError,'Expected one'):
                replace(p,A,B)
        self.assertEqual(list(offsets([(C,0,len(C))],D)),[])
