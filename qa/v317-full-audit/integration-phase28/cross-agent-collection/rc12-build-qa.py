#!/usr/bin/env python3
"""Offline RC1.2 QA build orchestrator. Does not deploy or build an AAB."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE_COMMIT = '2a8a3767a2113ee4b35483c781817e3f665e5a01'
BASE_HTML = '40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
BASE_REF = 'cd15ed9371d2beffd7a7f0077c87b099e0590051a244d6e96ac1ba21592d59ea'
FINAL_HTML = 'a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f'
FINAL_REF = 'd3386f1b5a9b4f5a4bfdc6add8174f59eb342e3c45c2c251d24e3613d98ca406'
MANAGED = '5d66431f7245ee5706a2fd40ed39f45e4ae6b9a83a418702c24ae0058011799d'
C5 = '2f3cfa64dae06fee367372b23ef3abf35dd5bb0bb7e8eb605c6540ffcc7d4b5e'
BUILDER = 'f7510fc8791f8340e61e90f5239b0ccf0f5f8be7'
# Original and final Git blob pins. Host pin is already updated by integrate-rc12.cjs.
SOURCES = {
    'yayin/rc1/p0-tests.sh': ('5d869bb9fc489b71e7e19caf04d149f8ab249fa5', '7e91068368de9cb463d30735693f3f149a8cbe60'),
    'sunucu/kolosus/receipt.cjs': ('4d0fc4bcf2a9a96fcde9b0238d578252f7486e2d', 'd9b571b6463a5dbf8f17a8ebe60358aa62091955'),
    'sunucu/kolosus/host.cjs': ('9c22ca239cc7259fa53657d9598d9dfb9ff8954b', '8fecbbd679f627c29c2267ba1763a0eb0002a6c8'),
    'sunucu/rc1/client.cjs': ('749d724355bb53ce4ff7d57bb646296f48ea69a0', '337b7dea9b98adfa7f0e896b0a237f9263b1b49d'),
    'sunucu/duel/referee.cjs': ('5a437f76e099d18cb2aa06ae919b17b929c8b68b', 'c560392423708a9b3eaa55c731339165a7fe6c69'),
    'sunucu/rc1/prepare.sh': ('ec6b0a00fac1007c0c6ff885f4c449a1543c3cc3', '32ffbf91e2defa69dec7a3698caead9e3d0d5331'),
    'sunucu/rc1/qa-bundle.sh': ('c31a92e02000a1e0165c4ff8f896cc780337cf61', 'b31fc1c07ba0316c4ac2b74469fb50da2b583623'),
    'sunucu/rc1/stage-client.cjs': ('c3d1e248fc1446bcd02edc6bb424be39909b7341', '8d10815f69a9d772a49cce32f9e0276a3bd1e2ad'),
    'sunucu/qa/mode-ledger.test.cjs': ('35a6c9173916d66cd722d34f5db11ccfc969f31f', '5a7f774ed76feaa8dee3223412374da6cab706bd'),
    'yayin/rc1/native_rc.cjs': ('d90f383c5989083296761b4dd59d30b04590cd4f', '87b39467be8aa64ff07679677dfebd982e6772f4'),
    'yayin/rc1/build_aab.sh': ('1c23795446d4be01855ab0b72d3032f012e4a9c6', '34ae45265f9e8fdcd189bb47f594eb3da9c85cb4'),
}
KIT = {
    'integrate-rc12.cjs': 'b78e5c8b391bb2bcec514e6c280299c8128a6363',
    'cloud-restore-guard.cjs': 'd646c582d3a046b12ef23f2872469215dd536ac9',
    'audit-lifecycle.cjs': '6723c10d34260b3a0b779efd05fb6fd0b0a5a915',
    'rc12-p0-pipefail.patch': 'c025c0c509b2c4b0f2be1e2fe091a6ec4787d763',
    'rc12-receipt-backlog.patch': '8b896b5fac0a3a1881afe8f457c411d9feb779e3',
    'rc12-rejoin-grace.patch': '05c2a10d071e8e8f509e6f0157930f51abb93f0d',
    'rc12-mode-receipt-retry.patch': 'afb47d80f755ebd8dffefce0c0ac1fc4c0f3bd60',
    'rc12-fixed-pins.patch': '2410f21f1cd3a61b11df111ef0a8aa96a8904d57',
    'rc12-android-build-guard.patch': 'bd92f7d77f1d83be9ecd0182f55b087031641f2c',
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def blob(path):
    b = path.read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()


def run(args, cwd=None):
    return subprocess.run([str(x) for x in args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def check_release(source):
    require(run(['git', '-C', source, 'rev-parse', 'HEAD']).strip() == BASE_COMMIT, 'wrong release checkout')
    require(not run(['git', '-C', source, 'status', '--porcelain', '--untracked-files=all']).strip(), 'release checkout must be clean')
    require(blob(source/'yayin/rc1/build_rc.py') == BUILDER, 'canonical builder blob mismatch')


def check_base(base, require_c5):
    require(sha(base/'index.html') == BASE_HTML, 'base HTML hash mismatch')
    require(sha(base/'referee.html') == BASE_REF, 'base referee hash mismatch')
    stages = sorted(base.glob('*-c5v2.html'))
    require(len(stages) <= 1, 'ambiguous C5 stage')
    if stages:
        require(sha(stages[0]) == C5, 'C5 stage hash mismatch')
        return stages[0]
    require(not require_c5, 'canonical C5 stage missing')
    return None


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--release-source', required=True, type=Path)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--private', type=Path, help='canonical build from private inputs, requires exact clean release checkout')
    g.add_argument('--reuse-verified', type=Path, help='exact existing RC1.2 HTML/referee; canonical build NOT run')
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args(argv)
    source, out = a.release_source.resolve(), a.out.resolve()
    inp = (a.private or a.reuse_verified).resolve()
    require(not out.exists() and not a.out.is_symlink(), 'output must be new')
    require(out.parent.is_dir(), 'output parent must exist')
    require(not out.is_relative_to(source) and not out.is_relative_to(inp), 'output must be outside source and private input')
    for name, pin in KIT.items():
        require(blob(HERE/name) == pin, 'kit blob mismatch: '+name)
    for name, (pin, _) in SOURCES.items():
        require(blob(source/name) == pin, 'original source blob mismatch: '+name)
    canonical = a.private is not None
    if canonical:
        check_release(source)
    else:
        check_base(inp, False)  # Reject corrupted input before invoking subprocesses.
    old_umask = os.umask(0o077)
    try:
        with tempfile.TemporaryDirectory(prefix='.rc12-qa-', dir=out.parent) as t:
            tmp = Path(t)
            if canonical:
                base = tmp/'canonical-base'
                run(['python3', source/'yayin/rc1/build_rc.py', '--private', inp, '--out', base, '--version-code', '324', '--strict', '--keep-stages'], cwd=source)
                # Canonical builder may not enforce all conditions itself; independently check report.
                rep = json.loads((base/'rc1-build-report.json').read_text())
                require(rep.get('final_sha256') == BASE_HTML and rep.get('referee_sha256') == BASE_REF, 'canonical report pin mismatch')
                require(rep.get('perf_p2') is True and not rep.get('skip') and not rep['syntax']['errors'] and not rep['syntax']['modules_skipped'], 'canonical report gate failed')
                require(all(s['status'] == 'applied' for s in rep['steps']), 'canonical step not applied')
                check_release(source)  # No source changes permitted during build.
            else:
                base = inp
            c5 = check_base(base, canonical)
            candidate = tmp/'candidate'
            run(['node', '--max-old-space-size=4096', HERE/'integrate-rc12.cjs', base/'index.html', source, candidate])
            overlay = candidate/'source-overlay'
            # First four source files already created by the previously tested integration runner.
            for name in SOURCES:
                dst = overlay/name
                if not dst.exists():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source/name, dst)
            for name in ['rc12-fixed-pins.patch', 'rc12-android-build-guard.patch']:
                patch = HERE/name
                run(['git','apply','--check',patch], cwd=overlay)
                run(['git','apply',patch], cwd=overlay)
            for name, (_, pin) in SOURCES.items():
                file = overlay/name
                require(blob(file) == pin, 'final source blob mismatch: '+name)
                file.chmod((source/name).stat().st_mode & 0o700)
                run(['bash','-n',file] if file.suffix == '.sh' else ['node','--check',file])
            for name, pin in [('index.html',FINAL_HTML),('referee.html',FINAL_REF),('managed-source.html',MANAGED)]:
                require(sha(candidate/name) == pin, 'final artifact hash mismatch: '+name)
            if c5:
                shutil.copy2(c5, candidate/'01-c5v2.html')
                require(sha(candidate/'01-c5v2.html') == C5, 'copied C5 stage hash mismatch')
            if canonical:
                shutil.copy2(base/'rc1-build-report.json', candidate/'canonical-base-report.json')
                check_release(source)
            # Earlier report describes the pre-fixed-pins overlay. Keep as evidence, not final manifest.
            (candidate/'integration.json').rename(candidate/'six-patch-intermediate-report.json')
            (candidate/'managed-source.html').rename(candidate/'managed-source.bin')  # Not endpoint-isolated; never launch.
            manifest = {
                'status':'QA_ONLY_NOT_RELEASE', 'base_commit':BASE_COMMIT, 'version':'3.60.324',
                'canonical_build_executed':canonical, 'base_input_verified':True, 'c5_stage_verified':bool(c5),
                'artifacts':{n:{'sha256':sha(candidate/n),'bytes':(candidate/n).stat().st_size} for n in ['index.html','referee.html','managed-source.bin']},
                'source_overlay':{n:{'original':v[0],'candidate':v[1]} for n,v in SOURCES.items()},
                'aab':None, 'android_build_guard_verified':True, 'android_built':False, 'full_p0_passed':False, 'release_approved':False,
                'blocked':['canonical build from private inputs' if not canonical else 'canonical server package integration','real four-client and nine-mode tests','PostgreSQL and real Google login','native visual and physical Android performance','new Android AAB and Bundletool validation'],
                'warning':'managed-source.bin is not isolated; do not launch. Never upload QA artifact to Play.'
            }
            (candidate/'qa-build-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
            require(not out.exists(), 'output appeared during build')
            # Private new output directory; do not write to release checkout or original assets.
            candidate.rename(out)
    finally:
        os.umask(old_umask)
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as e:
        raise SystemExit('QA build rejected: '+str(e)) from e
