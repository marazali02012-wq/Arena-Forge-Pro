#!/usr/bin/env python3
"""Orchestrator regression. Real pinned RC HTML; no full canonical/private build."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

KIT = Path(__file__).resolve().parent
BASE = Path(os.environ['RC12_ORIGINAL']).resolve()
SOURCE = Path(os.environ['RC12_SOURCE_FIXTURE']).resolve()


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


class BuildQA(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='rc12-wrapper-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.out = self.root/'new-output'

    def run_build(self, *, source=SOURCE, inp=BASE, mode='--reuse-verified', kit=KIT):
        return subprocess.run([sys.executable, str(kit/'rc12-build-qa.py'), '--release-source', str(source), mode, str(inp), '--out', str(self.out)], capture_output=True, text=True)

    def reject(self, result, msg):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(msg, result.stderr)
        self.assertFalse(self.out.exists())

    def altered_base(self, name, data):
        d = self.root/'base'
        d.mkdir()
        for f in ['index.html','referee.html']:
            if f == name:
                (d/f).write_bytes(data)
            else:
                (d/f).symlink_to(BASE/f)
        return d

    def test_real_reuse_build(self):
        result = self.run_build()
        self.assertEqual(result.returncode, 0, result.stderr)
        m = json.loads((self.out/'qa-build-manifest.json').read_text())
        self.assertEqual(m['status'],'QA_ONLY_NOT_RELEASE')
        for flag in ['canonical_build_executed','android_built','full_p0_passed','release_approved']:
            self.assertIs(m[flag],False)
        self.assertIs(m['c5_stage_verified'],True)
        self.assertEqual(sha(self.out/'01-c5v2.html'),'2f3cfa64dae06fee367372b23ef3abf35dd5bb0bb7e8eb605c6540ffcc7d4b5e')
        self.assertIsNone(m['aab'])
        self.assertEqual(len(m['source_overlay']),11)
        self.assertIs(m['android_build_guard_verified'],True)
        self.assertEqual(m['source_overlay']['yayin/rc1/build_aab.sh']['candidate'],'34ae45265f9e8fdcd189bb47f594eb3da9c85cb4')
        self.assertEqual(sha(self.out/'index.html'),'a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f')
        self.assertEqual(sha(self.out/'referee.html'),'d3386f1b5a9b4f5a4bfdc6add8174f59eb342e3c45c2c251d24e3613d98ca406')
        for n,v in m['source_overlay'].items():
            p = self.out/'source-overlay'/n
            self.assertEqual(subprocess.check_output(['git','hash-object',p],text=True).strip(),v['candidate'])
            self.assertEqual(subprocess.check_output(['git','hash-object',SOURCE/n],text=True).strip(),v['original'])
        self.assertFalse(list(self.out.rglob('*.aab')))

    def test_no_overwrite(self):
        self.out.mkdir()
        sentinel = self.out/'keep.txt'
        sentinel.write_text('keep')
        r = self.run_build()
        self.assertNotEqual(r.returncode,0)
        self.assertIn('output must be new',r.stderr)
        self.assertEqual(sentinel.read_text(),'keep')
        self.assertEqual(list(self.out.iterdir()),[sentinel])

    def test_wrong_package_rejected(self):
        self.reject(self.run_build(inp=self.altered_base('index.html',b'bad')), 'base HTML hash mismatch')

    def test_wrong_referee_rejected(self):
        self.reject(self.run_build(inp=self.altered_base('referee.html',b'bad')), 'base referee hash mismatch')

    def test_wrong_source_rejected(self):
        d = self.root/'source'
        shutil.copytree(SOURCE,d)
        (d/'sunucu/kolosus/host.cjs').write_text('bad')
        self.reject(self.run_build(source=d),'original source blob mismatch: sunucu/kolosus/host.cjs')

    def test_bad_c5_rejected(self):
        d = self.root/'base'; d.mkdir()
        for n in ['index.html','referee.html']:
            (d/n).symlink_to(BASE/n)
        (d/'01-c5v2.html').write_text('bad')
        self.reject(self.run_build(inp=d),'C5 stage hash mismatch')

    def test_unpinned_release_checkout_rejected(self):
        d = self.root/'source'
        shutil.copytree(SOURCE,d)
        subprocess.run(['git','init','-q',d],check=True)
        subprocess.run(['git','-C',d,'add','.'],check=True)
        subprocess.run(['git','-C',d,'-c','user.name=QA','-c','user.email=qa@example.invalid','commit','-qm','fixture'],check=True)
        self.reject(self.run_build(source=d,mode='--private'),'wrong release checkout')

    def test_tampered_kit_rejected(self):
        d = self.root/'kit'
        shutil.copytree(KIT,d,ignore=shutil.ignore_patterns('__pycache__'))
        (d/'rc12-fixed-pins.patch').write_text('bad')
        self.reject(self.run_build(kit=d),'kit blob mismatch: rc12-fixed-pins.patch')

    def test_wrong_android_source_rejected(self):
        d = self.root/'source'
        shutil.copytree(SOURCE,d)
        (d/'yayin/rc1/build_aab.sh').write_text('bad')
        self.reject(self.run_build(source=d),'original source blob mismatch: yayin/rc1/build_aab.sh')

    def test_tampered_android_patch_rejected(self):
        d = self.root/'kit'
        shutil.copytree(KIT,d,ignore=shutil.ignore_patterns('__pycache__'))
        (d/'rc12-android-build-guard.patch').write_text('bad')
        self.reject(self.run_build(kit=d),'kit blob mismatch: rc12-android-build-guard.patch')

if __name__=='__main__':
    unittest.main(verbosity=2)
