import unittest
from gap_trace import analyze
def mark(tag='v328gap|6049|100962.6|101195.9|100972|101195.9|101196',pid=7,tid=9,ts=5010000):
    return {'ph':'R','cat':'blink.user_timing','name':tag,'pid':pid,'tid':tid,'ts':ts}
def event(ts,dur,pid=7,tid=9,n='Task'):
    return {'ph':'X','name':n,'ts':ts,'dur':dur,'pid':pid,'tid':tid}
class Test(unittest.TestCase):
    def test_fit_and_clip(self):
        d=analyze({'traceEvents':[mark(),event(4770000,40000),event(4790000,10000),event(5000000,20000),event(4800000,10000,tid=10),event(4850000,20000,pid=8)]})[0]
        self.assertAlmostEqual(d['raf_ms'],233.3)
        self.assertAlmostEqual(d['between_draw_and_callback_ms'],223.9)
        self.assertEqual([e['role'] for e in d['threads']],['renderer-main','renderer-other','other-process'])
        self.assertAlmostEqual(d['threads'][0]['union_ms'],33.9)
        self.assertAlmostEqual(d['threads'][1]['union_ms'],10)
    def test_outside_is_not_evidence(self):
        a=analyze({'traceEvents':[mark(),event(3000000,15)]})[0]
        self.assertEqual(a['threads'],[])
        self.assertEqual(a['status'],'no-timed-event')
    def test_malformed(self):
        for tag in ('v328gap|1|0|1|NaN|1|2','v328gap|1|12|1|0|1|2','v328gap|1|0|60|61|60|62','v328gap|1|0|60|1|62|61'):
            with self.subTest(tag=tag),self.assertRaises(ValueError):analyze({'traceEvents':[mark(tag)]})
    def test_loss_or_empty_refused(self):
        with self.assertRaisesRegex(ValueError,'loss'):analyze({'dataLossOccurred':True,'traceEvents':[mark()]})
        with self.assertRaisesRegex(ValueError,'marker'):analyze({'traceEvents':[]})
if __name__=='__main__':unittest.main()
