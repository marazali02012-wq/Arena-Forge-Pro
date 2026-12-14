"""Run on private latest and previous HTML. No Android bundle is fabricated."""
from pathlib import Path
import sys, unittest, hashlib
from unittest.mock import patch
import verify_aab as g
import prepare_android as p
raw=Path(sys.argv[1]).read_bytes(); staged=Path(sys.argv[2]).read_bytes(); previous=Path(sys.argv[3]).read_bytes()
class RealSource(unittest.TestCase):
 def test_actual_source(self):
  s,m=p.stage(raw,328);self.assertEqual(s,staged);self.assertEqual(m['staged_html_sha256'],hashlib.sha256(s).hexdigest());self.assertFalse(m['native_commit_verified']);self.assertFalse(m['play_version_verified']);self.assertFalse(m['aab_built'])
 def test_changed_byte(self):
  with self.assertRaises(ValueError):g.verify_html(staged[:-1]+b'X',328,'3.60.328')
 def test_wrong_version(self):
  with self.assertRaises(ValueError):g.verify_html(staged,329,'3.60.329')
 def test_old_version(self):
  with self.assertRaises(ValueError):g.verify_html(raw,328,'3.60.328')
 def test_wrong_base(self):
  with self.assertRaises(ValueError):p.stage(previous,328)
 def test_sales_on(self):
  q=raw.replace(b'const GROWTH_SALES=false;',b'const GROWTH_SALES=true;',1)
  with patch.object(g,'PIN',hashlib.sha256(q).hexdigest()),patch.object(g,'HTML_SIZE',len(q)):
   with self.assertRaisesRegex(ValueError,'sales must be disabled'):p.stage(q,328)
 def test_version_too_low(self):
  with self.assertRaises(ValueError):p.stage(raw,327)
 def test_version_too_high(self):
  with self.assertRaises(ValueError):p.stage(raw,2100000001)
 def test_alternate_version(self):
  q,m=p.stage(raw,329);self.assertEqual(g.verify_html(q,329,'3.60.329')[0],m['staged_html_sha256'])
 def test_manifest_guards(self):
  xml=b'<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.arenaforgepro.game" android:versionCode="328" android:versionName="3.60.328"><uses-sdk android:minSdkVersion="24" android:targetSdkVersion="36"/><application/></manifest>'
  g.verify_manifest(xml,328,'3.60.328')
  for a,b in [(b'.game',b'.game.test'),(b'"328"',b'"309"'),(b'"36"',b'"35"'),(b'<application/>',b'<application android:debuggable="true"/>')]:
   with self.subTest(a=a),self.assertRaises(ValueError):g.verify_manifest(xml.replace(a,b),328,'3.60.328')
if __name__=='__main__':unittest.main(argv=[sys.argv[0]],verbosity=2)
