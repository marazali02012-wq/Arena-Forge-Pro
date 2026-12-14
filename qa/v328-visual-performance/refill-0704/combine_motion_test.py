import unittest
from combine_motion import edits_for, combine, pieces
def fake(a=b'a',b=b'b',tail=b'tail'):
    return b'top\nfunction afA06Draw(x){\n '+a+b'\n}\nfunction afA13Draw(x){\n '+b+b'\n}\n'+tail
def render(src,seq):return b''.join(pieces(src,seq))
class Gate(unittest.TestCase):
    def test_two_owners(self):
        src=fake()
        x=edits_for(src,fake(a=b'longer'),['afA06Draw'])
        y=edits_for(src,fake(b=b''),['afA13Draw'])
        desired=fake(a=b'longer',b=b'')
        self.assertEqual(render(src,combine(x,y)),desired)
        self.assertEqual(render(src,combine(x,y)),render(src,combine(y,x)))
    def test_outside_effect_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'outside'):edits_for(fake(),fake(a=b'z',tail=b'injected'),['afA06Draw'])
    def test_double_ownership_is_rejected(self):
        x=edits_for(fake(),fake(a=b'z'),['afA06Draw'])
        with self.assertRaisesRegex(ValueError,'conflict'):combine(x,x)
    def test_duplicate_or_same_is_not_candidate(self):
        with self.assertRaisesRegex(ValueError,'anchor'):edits_for(fake()+fake(),fake(a=b'z'),['afA06Draw'])
        with self.assertRaisesRegex(ValueError,'unchanged'):edits_for(fake(),fake(),['afA06Draw'])
if __name__=='__main__':unittest.main()
