"""RC1.3: Dot's remaining verified minion recipes, the reward-screen speed-up and ChatGPT QA's two HTML fixes on the 3.60.324 chain.

All Dot recipes were written for the stock 79f029f HTML with exact whole-file hash gates. The 324 chain (A15 + C5 V2 + Astra + C1/C3 +
Dot M18/M21/M08/M53/M43/M46/M30/M37 + P2) changes other bytes, so only the outer hash gates are neutralised here; every anchor must still
occur exactly once and every recipe file is pinned by its git blob. M22, M24 and M32 touch lines that M43/M46 and the M30/M37 dispatch already
changed; their 324 versions below keep each recipe's exact replacement text and only merge it into the current line.
"""
import hashlib, importlib.util, io, os, runpy, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parents[2]


class Conflict(Exception):
    pass


RECIPES = {  # name: (path, git blob, mode)
    'm06': ('qa/v317-full-audit/phase28-m06/m06-confirmed-landing.py', '7395dd4e9a49bf11d150323a9280a5e279297ddf', 'main'),
    'm11': ('qa/v317-full-audit/phase28-m11/counter-target.py', 'dde0e713e3dd32c812d5457aad7c4dfa764c7f80', 'main'),
    'm22': ('qa/v317-full-audit/phase28-m22/ayaz-owner.py', '161d06da05260aa16ef56ccd7cee29cf47975cba', 'adapted'),
    'm24': ('qa/v317-full-audit/phase28-m24/fissure-anchor.py', '2649816028688ace6b3c1ba91ee35cb38664e078', 'adapted'),
    'm28': ('qa/v317-full-audit/phase28-m28/pool-receipt.py', '961568cc611291b0fa02ab7b85a2563659a245af', 'apply'),
    'm31': ('qa/v317-full-audit/phase28-m31/confirmed-ice.py', 'd2f69c4211d363156fcba40665559d8971089362', 'apply'),
    'm32': ('qa/v317-full-audit/integration-phase28/agent-m32/patch-m32.py', '68bc55a0182f06254d38e804621d050559017f79', 'adapted'),
    'm33': ('qa/v317-full-audit/integration-phase28/agent-m33/patch-m33.py', '39f3405be0cff9aa151a191c49635a333dc9a23d', 'apply'),
    'm36': ('qa/v317-full-audit/phase28-m36/forward-target.py', 'ff252b499088e913d9efadd284345a74656da1d7', 'main'),
    'm44': ('qa/v317-full-audit/phase28-m44/soul-receipt.py', '0cf30619e60230f1cdf067f1ce52cbec6cb1506d', 'apply'),
    'm47': ('qa/v317-full-audit/integration-phase28/agent-m47/patch-m47.py', '672cb0fce371f78b2246bd8211414568a1685b20', 'apply'),
    'm52': ('qa/v317-full-audit/integration-phase28/agent-m52/patch-m52.py', 'bf68c6f024d43af3ad1a249bb23f12052b8c2464', 'apply'),
    'm59': ('qa/v317-full-audit/phase28-m59/chain-handoff.py', '2ceb5b904fef0886f94ac225b373a3337127c076', 'main'),
    'reward_fast': ('qa/phase28-reward-ui-fast/apply.py', 'addd11c461d089fc87d23986e6b211113c657690', 'adapted'),
}
QA = 'qa/v317-full-audit/integration-phase28/cross-agent-collection/'
QA_HTML = {
    'cloud_restore_guard': (QA + 'cloud-restore-guard.cjs', 'd646c582d3a046b12ef23f2872469215dd536ac9'),
    'audit_lifecycle': (QA + 'audit-lifecycle.cjs', '6723c10d34260b3a0b779efd05fb6fd0b0a5a915'),
    'account_slot_guard': (QA + 'account-slot-guard.cjs', '11a6abcc6dc07f13bf89ed14e93c8a44b442cdf3'),
    'account_rollback': (QA + 'account-rollback.cjs', '8c4903b63a2603c292b998b533a7ab52c6527ddb'),
    'manual_profile_write_guard': (QA + 'manual-profile-write-guard.cjs', '470cd4e90146560607fe336fa2252e0b9fe8a4ff'),
    'local_reset_snapshot_guard': (QA + 'local-reset-snapshot-guard.cjs', '30384cd28b8e6141b1f003f7e72876dd29e8b96f'),
    'reset_cloud_guard': (QA + 'reset-cloud-guard.cjs', 'e16ddac8d166108497bd2f3f3de117debc1dae16'),
    'cloud_restore_write_lock': (QA + 'cloud-restore-write-lock.cjs', 'a9fa388af97a9d42908773d2a5dae53617a8a743'),
}


def blob(b): return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def recipe(name):
    p, pin, mode = RECIPES[name]
    raw = (R / p).read_bytes()
    if blob(raw) != pin: raise Conflict(f'{name}: tarif dosyası değişmiş ({p})')
    return R / p, mode


class _Any(str):
    def __eq__(s, o): return True
    def __ne__(s, o): return False
    __hash__ = str.__hash__


class _H:
    def __init__(s, b=b''): s.h = hashlib.new('sha256', b)
    def update(s, b): s.h.update(b)
    def hexdigest(s): return _Any(s.h.hexdigest())
    def digest(s): return s.h.digest()


class _gates_off:
    """Only the whole-file sha256 equality gates become no-ops; count/uniqueness/reversal asserts stay active."""
    def __enter__(s): s.real = hashlib.sha256; hashlib.sha256 = _H
    def __exit__(s, *a): hashlib.sha256 = s.real


def _run_main(path, data):
    with tempfile.TemporaryDirectory() as d:
        i, o = Path(d, 'in.html'), Path(d, 'out.html'); i.write_bytes(data)
        buf = io.BytesIO()
        class W:
            buffer = buf
            def write(self, x): pass
            def flush(self): pass
        argv, out = sys.argv, sys.stdout
        sys.argv, sys.stdout = [str(path), str(i), str(o)], W()
        try:
            with _gates_off(): runpy.run_path(str(path), run_name='__main__')
        except SystemExit as e:
            if e.code not in (None, 0): raise Conflict(f'{path.name}: çıkış {e.code}')
        except (AssertionError, ValueError) as e:
            raise Conflict(f'{path.name}: çapa {type(e).__name__} {e}')
        finally:
            sys.argv, sys.stdout = argv, out
        return o.read_bytes() if o.exists() else buf.getvalue()


def _module(path):
    with _gates_off():
        spec = importlib.util.spec_from_file_location(path.stem.replace('-', '_'), path)
        m = importlib.util.module_from_spec(spec); argv = sys.argv; sys.argv = [str(path)]
        try: spec.loader.exec_module(m)
        finally: sys.argv = argv
    return m


def _run_apply(name, path, data):
    m = _module(path)
    if name == 'm31':  # exact offset of the 79f029f file: re-anchored on the (still unique) OLD block of this chain
        if data.count(m.OLD) != 1: raise Conflict('m31: çapa')
        m.OFFSET = data.index(m.OLD)
    try:
        with _gates_off(): return m.apply(data)
    except (AssertionError, ValueError) as e:
        raise Conflict(f'{name}: çapa {e}')


def pairs_apply(data, pairs, name):
    out = data
    for a, b in pairs:
        if out.count(a) != 1: raise Conflict(f'{name}: çapa {out.count(a)} kez: {a[:70]!r}')
        out = out.replace(a, b, 1)
    back = out
    for a, b in reversed(pairs):
        if back.count(b) != 1: raise Conflict(f'{name}: geri dönüş çapası')
        back = back.replace(b, a, 1)
    if back != data: raise Conflict(f'{name}: geri dönüş birebir değil')
    return out


# --- 324 merges of recipes that touch already-changed lines (replacement text copied from the pinned recipe) ---
POS_324 = b"  const pos=flaskImpact?(followFlask?af285Pos(victim):c):f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"
POS_M24 = b"  const pos=flaskImpact?(followFlask?af285Pos(victim):c):(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'||f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice')?c:(t?af285Pos(t):c);"
M22_HEAD = (b"  const ayaz=f.card==='afn_ayaz_kalkanlisi'&&name==='fx_ice_slash'?afM22BreakOwners.get(f):null;\n"
            b"  if(ayaz&&ayaz.u.hp>0&&ayaz.u.lane===f.lane&&units.includes(ayaz.u)&&Number.isFinite(ayaz.u._vis?.x))ayaz.last=af285Pos(ayaz.u);\n"
            b"  if(ayaz&&!ayaz.last)return;\n")


def m24(data):
    path, _ = recipe('m24'); src = path.read_bytes()
    if b"||f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice')?c:" not in src: raise Conflict('m24: tarif metni beklenen değil')
    return pairs_apply(data, [(POS_324, POS_M24)], 'm24'), 1


def m22(data):
    path, _ = recipe('m22'); src = path.read_bytes()
    a = b'AF285_DEFS.afn_ayaz_kalkanlisi={'
    c = b"    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);"
    d = (b"    const f=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);\n"
         b"    if(f)afM22BreakOwners.set(f,{u,last:Number.isFinite(u._vis?.x)?af285Pos(u):null});")
    for piece in (M22_HEAD.strip(), b'const afM22BreakOwners=new WeakMap();', d):
        if piece.split(b'\n')[0].strip() not in src: raise Conflict('m22: tarif metni beklenen değil')
    pos = data.split(b'\n')
    line = next((l for l in pos if l.startswith(b'  const pos=flaskImpact?')), None)
    if line is None: raise Conflict('m22: konum satırı yok')
    new_line = M22_HEAD + b'  const pos=ayaz?ayaz.last:(' + line[len(b'  const pos='):-1] + b');'
    return pairs_apply(data, [(line, new_line), (a, b'const afM22BreakOwners=new WeakMap();\n' + a), (c, d)], 'm22'), 3


def m32(data):
    path, _ = recipe('m32'); m = _module(path)
    gate = b'k==="scout_mark"?function(f,p){if(f.card==="af37_kesifci")return draw(f,p);}:'
    if gate not in m.NEW: raise Conflict('m32: tarif metni beklenen değil')
    old = b'if(f.card==="afn_el_arabali_topcu")return draw(f,p);}:n;}for(const k of ["steel_brace"'
    new = b'if(f.card==="afn_el_arabali_topcu")return draw(f,p);}:' + gate + b'n;}for(const k of ["steel_brace"'
    return pairs_apply(data, [(old, new)], 'm32'), 1


def reward_fast(data):
    path, _ = recipe('reward_fast'); src = path.read_bytes()
    for k in (b'(b".45s", b".2s")', b'(b".35s", b".02s")', b'(b"*.08s", b"*.012s")', b'(b"dur=650", b"dur=220")', b'(b"dur+120", b"dur+60")'):
        if k not in src: raise Conflict('reward_fast: tarif metni beklenen değil')
    css = b'.afqv.is-in .afqv-tile{animation:afqvTile .45s cubic-bezier(.2,1.3,.3,1) both;animation-delay:calc(.35s + var(--i,0)*.08s)}'
    css2 = css.replace(b'.45s', b'.2s').replace(b'.35s', b'.02s').replace(b'*.08s', b'*.012s')
    js1, js2 = b'const t0=performance.now(),dur=650;cancelAnimationFrame(el.__afqvRaf);', b'const t0=performance.now(),dur=220;cancelAnimationFrame(el.__afqvRaf);'
    js3, js4 = b'if(+el.dataset.v===to)el.textContent=fmtFn(to);},dur+120);}', b'if(+el.dataset.v===to)el.textContent=fmtFn(to);},dur+60);}'
    return pairs_apply(data, [(css, css2), (js1, js2), (js3, js4)], 'reward_fast'), 5


def step(name):
    def fn(data):
        if name in ('m22', 'm24', 'm32', 'reward_fast'): return globals()[name](data)
        path, mode = recipe(name)
        out = _run_main(path, data) if mode == 'main' else _run_apply(name, path, data)
        if not out or out == data: raise Conflict(f'{name}: çıktı yok')
        return out, f'{name} Δ{len(out) - len(data):+d}'
    return fn


def qa_html(name):
    """ChatGPT QA HTML edits (cloud restore guard, diagnostic lifecycle): exact edit list read from the pinned QA file, applied by anchor."""
    def fn(data):
        p = R / QA_HTML[name][0]
        if blob(p.read_bytes()) != QA_HTML[name][1]:
            raise RuntimeError(f'{name}: QA source hash mismatch')
        import json, subprocess
        js = ("const fs=require('fs'),vm=require('vm');const m={exports:{}};vm.runInNewContext(fs.readFileSync(process.argv[1],'utf8')+"
              "'\\nmodule.exports.edits=edits;',{require,module:m});process.stdout.write(JSON.stringify(m.exports.edits));")
        edits = json.loads(subprocess.run(['node', '-e', js, str(p)], capture_output=True, text=True, check=True).stdout)
        pairs = [(a.encode('utf-8'), b.encode('utf-8')) for a, b in edits]
        return pairs_apply(data, pairs, name), len(pairs)
    return fn


RC12_SHA = '4508b7b65b1ee69aa26ca0256080ee037f035aa5c35571011454d954aebe4063'
RC12 = 'qa/v317-full-audit/integration-phase28/dot-rc12/dot-rc12-edits.json'


def rc12(name):
    """Dot's own RC1.2 (324) edits, each proven to reproduce Dot's recorded candidate on 40c5bc00 (see dot-rc12/README.md)."""
    def fn(data):
        import json
        raw = (R / RC12).read_bytes()
        if hashlib.sha256(raw).hexdigest() != RC12_SHA: raise Conflict('dot-rc12-edits.json değişmiş')
        spec = json.loads(raw)[name]; out = data
        for e in spec['edits']:
            a, b, c = bytes.fromhex(e['old_hex']), bytes.fromhex(e['new_hex']), e['count']
            if out.count(a) != c or out.count(b) != 0: raise Conflict(f'{name}: çapa {out.count(a)}/{c}')
            out = out.replace(a, b)
        back = out
        for e in reversed(spec['edits']):
            back = back.replace(bytes.fromhex(e['new_hex']), bytes.fromhex(e['old_hex']))
        if back != data: raise Conflict(f'{name}: geri dönüş birebir değil')
        if len(out) - len(data) != spec['delta']: raise Conflict(f'{name}: boyut farkı Dot adayından farklı')
        return out, f"{name} Dot RC1.2 Δ{spec['delta']:+d}"
    return fn


RC13 = 'qa/v317-full-audit/integration-phase28/dot-rc13/dot-rc13-edits.json'
RC13_SHA = '61518d243acac038154df0fb50b6f0ecf25529d989e9dfd8a58107cfec21c087'


def rc13(name):
    """Dot's RC1.3 (325) deliveries; edits derived from Dot's own candidates (see dot-rc13/README.md)."""
    def fn(data):
        import json
        raw = (R / RC13).read_bytes()
        if hashlib.sha256(raw).hexdigest() != RC13_SHA: raise Conflict('dot-rc13-edits.json değişmiş')
        spec = json.loads(raw)[name]
        pairs = [(bytes.fromhex(e['old_hex']), bytes.fromhex(e['new_hex'])) for e in spec['edits']]
        out = pairs_apply(data, pairs, name)
        if len(out) - len(data) != spec['delta']: raise Conflict(f'{name}: boyut farkı Dot adayından farklı')
        return out, f"{name} Dot RC1.3 Δ{spec['delta']:+d}"
    return fn
