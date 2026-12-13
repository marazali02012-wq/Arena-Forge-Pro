import hashlib, io, os, subprocess, tarfile, tempfile, unittest
from pathlib import Path
import importlib.util
s=importlib.util.spec_from_file_location('gate',Path(__file__).with_name('verify-backup.py'))
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
class Test(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name); self.stage=self.root/'stage'; self.stage.mkdir()
    def tar(self, manifest=None, extra=None, link=False):
        p=self.root/'test.tar'; data=b'synthetic only'; h=hashlib.sha256(data).hexdigest()
        if manifest is None: manifest=f'{h}  ./fixture.json\n'.encode()
        with tarfile.open(p,'w') as t:
            for name,raw in [('fixture.json',data),('MANIFEST.sha256',manifest)]+([extra] if extra else []):
                m=tarfile.TarInfo(name);m.size=len(raw);t.addfile(m,io.BytesIO(raw))
            if link:
                m=tarfile.TarInfo('evil');m.type=tarfile.SYMTYPE;m.linkname='/tmp/evil';t.addfile(m)
        return p
    def test_valid(self): self.assertEqual(g.unpack_verified(self.tar(),self.stage),1); self.assertEqual((self.stage/'fixture.json').read_bytes(),b'synthetic only')
    def test_extra(self):
        with self.assertRaisesRegex(ValueError,'membership'): g.unpack_verified(self.tar(extra=('unlisted.json',b'x')),self.stage)
    def test_wrong_hash(self):
        with self.assertRaisesRegex(ValueError,'plaintext hash'): g.unpack_verified(self.tar(manifest=b'0'*64+b'  fixture.json\n'),self.stage)
    def test_traversal(self):
        with self.assertRaisesRegex(ValueError,'unsafe'): g.unpack_verified(self.tar(extra=('../escape',b'x')),self.stage)
    def test_link(self):
        with self.assertRaisesRegex(ValueError,'links'): g.unpack_verified(self.tar(link=True),self.stage)
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'duplicate'): g.unpack_verified(self.tar(extra=('./fixture.json',b'x')),self.stage)
    def test_ciphertext_hash(self):
        d=self.root/'out'
        with self.assertRaisesRegex(ValueError,'ciphertext hash'): g.verify(self.tar(),d,'0'*64)
        self.assertFalse(d.exists())
    def test_existing(self):
        with self.assertRaisesRegex(ValueError,'output exists'): g.verify(self.tar(),self.stage,'0'*64)
    def test_decrypt_failure_leaves_no_output(self):
        p=self.tar();d=self.root/'out'
        with self.assertRaises(subprocess.CalledProcessError): g.verify(p,d,g.digest(p))
        self.assertFalse(d.exists());self.assertFalse(list(self.root.glob('.afp-verify-*')))
if __name__=='__main__':unittest.main()
