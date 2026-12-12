from pathlib import Path
import unittest
import compose as c

def p(s):return [(s,0,len(s))]
def flat(p):return b''.join(c.parent.chunks(p))

class Guards(unittest.TestCase):
    def test_remote_patch_blobs_are_exact(self):c.check_provenance()
    def test_duplicate_and_absent_anchors_are_rejected(self):
        for src in (b'abcd',b'xx yy xx'):
            with self.assertRaisesRegex(ValueError,'Non-unique anchor'):
                c.locate(p(src),{'x':((b'xx',b'zz'),)})
    def test_overlap_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'Overlapping'):
            c.locate(p(b'abcdef'),{'x':((b'abc',b'123'),),'y':((b'bcd',b'456'),)})
    def test_already_applied_destination_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'Destination already'):
            c.locate(p(b'abc xyz'),{'x':((b'abc',b'xyz'),)})
    def test_reverse_when_original_is_prefix_of_adjusted(self):
        specs={'x':((b'abc',b'abc123'),),'y':((b'xyz',b'y'),)}
        s=p(b'abc __ xyz');spans=c.locate(s,specs)
        # The destination 'y' already exists inside 'xyz'; use exact-scope
        # substitution and require the anchor and byte equality on reversal.
        fixed=c.splice(s,spans);rev=c.locate(fixed,specs,True)
        self.assertEqual(flat(c.ordered(fixed,rev,['y','x'])),flat(s))
        self.assertEqual(flat(c.ordered(s,spans,['y','x'])),flat(fixed))

if __name__=='__main__':unittest.main()
