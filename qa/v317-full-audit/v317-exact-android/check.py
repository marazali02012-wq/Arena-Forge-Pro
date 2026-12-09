import hashlib,unittest,tempfile,warnings,zipfile
from pathlib import Path
import importlib.util
spec=importlib.util.spec_from_file_location('package_verify',Path(__file__).with_name('verify-apk.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_exact_and_reject_wrong_missing_or_ambiguous(self):
  sha=hashlib.sha256(b'confirmed game').hexdigest()
  with tempfile.TemporaryDirectory() as d:
   for count,content,error in ((1,b'confirmed game',None),(1,b'stale game','mismatch'),(0,b'','exactly one'),(2,b'confirmed game','exactly one')):
    f=Path(d,'fixture.apk')
    with warnings.catch_warnings(),zipfile.ZipFile(f,'w') as z:
     warnings.simplefilter('ignore',UserWarning)
     z.writestr('AndroidManifest.xml','native');z.writestr('classes.dex','native')
     for i in range(count):z.writestr('assets/www/index.html',content)
    if error:
     with self.assertRaisesRegex(ValueError,error):m.inspect(f,sha)
    else:self.assertEqual(m.inspect(f,sha)['htmlSHA256'],sha)
if __name__=='__main__':unittest.main()
