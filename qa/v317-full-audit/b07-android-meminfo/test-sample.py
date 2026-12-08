import unittest
from sample import parse_summary
P='com.arenaforgepro.game.v317test'
PREFIX=f'** MEMINFO in pid 41 [{P}] **\nApp Summary\n'
class MeminfoTest(unittest.TestCase):
    def test_modern_distinguishes_pss_rss_and_swap(self):
        x=parse_summary(PREFIX+'Native Heap: 810 4000\nGraphics: 2000 4500\nTOTAL PSS: 14500 TOTAL RSS: 30000 TOTAL SWAP PSS: 250\nObjects\n',41,P)
        self.assertEqual(x,dict(native_heap_pss_kib=810,graphics_pss_kib=2000,pss_kib=14500,rss_kib=30000,swap_pss_kib=250))
    def test_legacy_does_not_invent_rss(self):
        x=parse_summary(PREFIX+'Native Heap: 1200\nTOTAL: 8000 TOTAL SWAP PSS: 0\n',41,P)
        self.assertEqual(x,dict(native_heap_pss_kib=1200,pss_kib=8000,swap_pss_kib=0))
    def test_modern_totals_on_separate_lines(self):
        self.assertEqual(parse_summary(PREFIX+'TOTAL PSS: 8000\nTOTAL RSS: 30000\nTOTAL SWAP PSS: 0\n',41,P)['rss_kib'],30000)
    def test_bad_samples_never_pass_as_zero_memory(self):
        for bad in ['',PREFIX+'TOTAL: 0\n',PREFIX+'TOTAL RSS: 400\n',PREFIX+'TOTAL: 20\nTOTAL: 30\n',
                    PREFIX.replace('pid 41','pid 42')+'TOTAL: 900\n',PREFIX.replace(P,'android.other')+'TOTAL: 900\n',
                    PREFIX+'TOTAL: 900\n'+PREFIX+'TOTAL: 900\n']:
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                parse_summary(bad,41,P)
if __name__=='__main__': unittest.main(verbosity=2)
