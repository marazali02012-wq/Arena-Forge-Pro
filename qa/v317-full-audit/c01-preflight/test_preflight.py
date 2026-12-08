import hashlib,os,shutil,tempfile,unittest
from pathlib import Path
from preflight import inspect
SOURCE=Path(os.environ['AFP_PREFLIGHT_SOURCE']) if 'AFP_PREFLIGHT_SOURCE' in os.environ else Path(__file__).resolve().parents[3]
class Preflight(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.root=Path(self.tmp.name)
  for f in ('app/build.gradle','version.properties','gradle/wrapper/gradle-wrapper.properties','app/src/main/AndroidManifest.xml'):
   p=self.root/f;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(SOURCE/f,p)
  self.asset=self.root/'app/src/main/assets/www/index.html'
  self.asset.parent.mkdir(parents=True,exist_ok=True)
  self.raw=b'Controlled test fixture, not the release game.'
  self.sha=hashlib.sha256(self.raw).hexdigest()
 def check(self,expected=317,high=316):return inspect(self.root,expected,high,self.sha)
 def test_baseline_blocked(self):
  r=self.check();self.assertEqual(r['version_code'],309);self.assertFalse(r['source_ready'])
  self.assertFalse(r['checks']['exact_game_asset']);self.assertTrue(r['checks']['target_api'])
 def test_only_candidate_source_pass(self):
  (self.root/'version.properties').write_text('versionCode=317\n')
  self.asset.write_bytes(self.raw);r=self.check()
  self.assertTrue(r['source_ready']);self.assertFalse(r['console_version_confirmed'])
 def test_reused_or_wrong_version(self):
  self.asset.write_bytes(self.raw);(self.root/'version.properties').write_text('versionCode=317\n')
  self.assertFalse(self.check(high=317)['source_ready'])
  self.assertFalse(self.check(expected=318)['source_ready'])
 def test_wrong_html(self):
  (self.root/'version.properties').write_text('versionCode=317\n');self.asset.write_bytes(b'old content')
  self.assertFalse(self.check()['checks']['exact_game_asset'])
 def test_old_target(self):
  (self.root/'version.properties').write_text('versionCode=317\n');self.asset.write_bytes(self.raw)
  f=self.root/'app/build.gradle';f.write_text(f.read_text().replace('targetSdk 36','targetSdk 35'))
  self.assertFalse(self.check()['checks']['target_api'])
if __name__=='__main__':unittest.main()
