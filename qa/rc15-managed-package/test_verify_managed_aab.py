import importlib.util, io, unittest, warnings, zipfile
from pathlib import Path
spec = importlib.util.spec_from_file_location('gate', Path(__file__).with_name('verify-managed-aab.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
HTML = b'<meta name="afp-build" content="v3.60.327" /><title>Arena Forge Pro v3.60.327</title> nativeDuel:1,rejoinMatchId:matchId window.afpManagedMode=function()'
MANIFEST = b'<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.arenaforgepro.game" android:versionCode="327" android:versionName="3.60.327" android:compileSdkVersion="36"><uses-sdk android:minSdkVersion="24" android:targetSdkVersion="36" /></manifest>'
def bundle(html=HTML, extra=None):
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w') as z:
        z.writestr('base/assets/www/index.html',html)
        if extra:
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',UserWarning)
                z.writestr(extra,b'x')
    return b.getvalue()
class Gate(unittest.TestCase):
    def check(self,raw=None,html=HTML,code=327):
        raw=bundle(html) if raw is None else raw
        g.verify_payload(raw,g.sha(raw),g.sha(html),code)
    def test_valid_fixture(self): self.check(); g.verify_manifest(MANIFEST,327)
    def test_stock_refused(self):
        with self.assertRaisesRegex(ValueError,'stock 327'): g.verify_payload(bundle(),g.STOCK_AAB,g.sha(HTML),327)
    def test_partial_hash_refused(self):
        with self.assertRaisesRegex(ValueError,'full approved'): g.verify_payload(bundle(),'15a48cb4',g.sha(HTML),327)
    def test_aab_hash(self):
        with self.assertRaisesRegex(ValueError,'AAB hash'): g.verify_payload(bundle(),'a'*64,g.sha(HTML),327)
    def test_html_hash(self):
        with self.assertRaisesRegex(ValueError,'embedded HTML'): g.verify_payload(bundle(),g.sha(bundle()),'a'*64,327)
    def test_missing_managed_marker(self):
        with self.assertRaisesRegex(ValueError,'marker missing'): self.check(html=HTML.replace(b'nativeDuel:1,rejoinMatchId:matchId',b''))
    def test_wrong_version(self):
        with self.assertRaisesRegex(ValueError,'marker missing'): self.check(code=328)
    def test_signature(self):
        with self.assertRaisesRegex(ValueError,'unsigned'): self.check(raw=bundle(extra='META-INF/KEY.RSA'))
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'duplicate'): self.check(raw=bundle(extra='base/assets/www/index.html'))
    def test_wrong_package(self):
        with self.assertRaisesRegex(ValueError,'wrong package'): g.verify_manifest(MANIFEST.replace(b'com.arenaforgepro.game',b'com.other'),327)
    def test_wrong_sdk(self):
        with self.assertRaisesRegex(ValueError,'SDK'): g.verify_manifest(MANIFEST.replace(b'targetSdkVersion="36"',b'targetSdkVersion="35"'),327)
if __name__=='__main__': unittest.main()
