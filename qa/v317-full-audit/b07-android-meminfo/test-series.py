import unittest
from datetime import datetime,timedelta,timezone
from series import analyze,SCOPE
def make():
    t=datetime(2026,12,8,tzinfo=timezone.utc)
    return [dict(phase='home-cold' if i==0 else 'home-return' if i<11 else 'home-idle',
      match=min(i,10),pid=317,package='com.arenaforgepro.game.v317test',android_sdk='30',device_class='emulator',
      utc=(t+timedelta(seconds=i*65)).isoformat(),scope=SCOPE,pss_kib=12000+i*100 if i<11 else 12500)
      for i in range(12)]
class SeriesTest(unittest.TestCase):
    def test_early_late_and_idle_distinct(self):
        x=analyze(make())
        self.assertEqual(x['metrics']['pss_kib']['late_minus_early'],700)
        self.assertEqual(x['metrics']['pss_kib']['idle_minus_home_10'],-500)
        self.assertIsNone(x['metrics']['rss_kib'])
    def test_restart_is_not_a_clean_decrease(self):
        q=make();q[5]['pid']=318
        with self.assertRaisesRegex(ValueError,'process'):
            analyze(q)
    def test_duplicate_and_wrong_order_rejected(self):
        q=make();q[3],q[2]=q[2],q[3]
        with self.assertRaisesRegex(ValueError,'ordered'):
            analyze(q)
    def test_idle_less_than_minute_is_invalid(self):
        q=make();q[-1]['utc']=(datetime.fromisoformat(q[-2]['utc'])+timedelta(seconds=12)).isoformat()
        with self.assertRaisesRegex(ValueError,'60'):
            analyze(q)
if __name__=='__main__':unittest.main(verbosity=2)
