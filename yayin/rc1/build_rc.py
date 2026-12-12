#!/usr/bin/env python3
"""Arena Forge Pro Faz 28 RC1 — tek komutla özel yayın adayı kurucusu.

Girdi yalnız özel Drive dosyalarıdır; bu depo herkese açık olduğu için HTML, atlas ve AAB buraya yazılmaz.
  python3 yayin/rc1/build_rc.py --private ÖZEL_GİRDİ_DİZİNİ --out ÖZEL_ÇIKTI_DİZİNİ [--version-code 322]

ÖZEL_GİRDİ_DİZİNİ (dosya adları serbest; her girdi SHA-256 ile bulunur, ZIP içleri de taranır; 10 MB altı
ham bölünmüş parçalar `ad.zip.part01`, `ad.zip.part02`… otomatik birleştirilir; hazır A15 HTML 6ec31c85… varsa zincir oradan başlar):
  * Arena_Faz28_Dokuz_P0_Part_01/02/03.zip  (veya hazır nine.html 79f029f5…)
  * A13_NineP0_Gorsel_QA.zip                 (A13_Atlas.webp ed52abf0…, manifest.json c3f2e7b9…)
  * A14_Mezar_Tasi_Korunan_Aday.zip          (v2/A14_V2_Atlas.png 9520effe…)
  * A15_V2_Yer_Sarsintisi_QA.zip             (A15 canlı atlas 057c1edc…)

Zincir (her adım giriş/çıkış SHA-256, bayt farkı, düzenleme sayısı ve tam geri dönüş ile raporlanır):
  nine → A13 → A14 → A15 → C5 V2 → Astra P0 istemci → Claude C1+C3 → Dot makbuz yamaları → Astra çevrim içi
  (hakem/istemci aynı motor) → Android sürüm damgası.
A13/A14/A15/C5 V2 kendi birebir taban kapılarıyla çalışır. Astra ve Dot adımları farklı tabanlara pinli olduğundan
yalnız dış taban kapısı atlanır; her çapa/segment kendi içerik doğrulamasıyla (benzersizlik, segment SHA-256'sı,
geri dönüş) uygulanır. Uymayan yama UYGULANMAZ ve rapora "conflict" yazılır (--strict ile kurulum durur).
"""
import argparse, ast, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, zipfile
sys.dont_write_bytecode = True  # Dot/QA betiklerini içe aktarırken depoya __pycache__ yazma
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IP = ROOT / 'qa/v317-full-audit/integration-phase28'
QA = ROOT / 'qa'
NINE = '79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
PIN = {  # bilinen birebir zincir çıktıları (QA/ChatGPT kayıtları)
    'a13': 'bcbaa3a7fb803391a3496b0d7b23d30dcb4526285bfbd466efb79c5a41318ea5',
    'a14': '1340f5724130f0ef2b16fbc560511d09b66d23b9c21997e6f0fa5f45771de04d',
    'a15': '6ec31c85fd72f0c58fc0f39496b8579ef410ca75b0a7e36771b471fcfd0b1ac1',
    'c5v2': '2f3cfa64dae06fee367372b23ef3abf35dd5bb0bb7e8eb605c6540ffcc7d4b5e',
}
BLOBS = {
    'a13_atlas': 'ed52abf088a31b5ad4af873169c5276937e2099157bf06637bd4a61f368f0bf3',
    'a13_manifest': 'c3f2e7b9f687a5693db15e81e5f9264dfefc3cbe6788f62708e60045b2f5e613',
    'a14_atlas': '9520effe9f5c14b0fe590594e91f6d6cb06e3f31f875e5e482831bce8b9d372d',
    'a15_atlas': '057c1edcc16010e6de91f37125ee3528321c2366355757de51d2ef1979bfaf72',
}

def sha(b): return hashlib.sha256(b).hexdigest()

class Conflict(Exception): pass

# ---------------------------------------------------------------- private inputs
class Private:
    def __init__(self, root, work):
        self.root, self.work, self.index = Path(root), Path(work), {}
        groups = {}
        for p in sorted(self.root.rglob('*')):
            if not p.is_file(): continue
            m = re.match(r'(.+)\.part(\d+)$', p.name)
            if m: groups.setdefault(p.with_name(m.group(1)), []).append((int(m.group(2)), p)); continue
            self._add(p)
        for target, parts in groups.items():  # <10 MB Drive parts: name.zip.part01, name.zip.part02 … (raw byte split)
            joined = self.work / ('joined-' + target.name)
            with joined.open('wb') as f:
                for _, p in sorted(parts): f.write(p.read_bytes())
            self._add(joined)
    def _add(self, p):
        if p.suffix.lower() == '.zip':
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if n.endswith('/'): continue
                    if z.getinfo(n).file_size > 160_000_000: continue
                    self.index.setdefault(sha(z.read(n)), ('zip', p, n))
        if p.stat().st_size < 160_000_000:
            self.index.setdefault(sha(p.read_bytes()), ('file', p, None))
    def get(self, digest, name):
        hit = self.index.get(digest)
        if not hit: raise SystemExit(f'eksik özel girdi: {name} ({digest[:12]}…)')
        kind, p, n = hit
        out = self.work / f'{name}{Path(n or p.name).suffix}'
        if kind == 'zip':
            with zipfile.ZipFile(p) as z: out.write_bytes(z.read(n))
        else: shutil.copyfile(p, out)
        assert sha(out.read_bytes()) == digest
        return out

def join_nine(priv):
    if NINE in priv.index: return priv.get(NINE, 'nine').read_bytes()
    man = json.loads((Path(__file__).with_name('nine-manifest.json')).read_text())
    raw = b''
    for part in man['parts']:
        hit = priv.index.get(part['raw_sha256'])
        if not hit: raise SystemExit(f"eksik dokuz-yama parçası: {part['zip']} ({part['member']})")
        kind, p, n = hit
        data = zipfile.ZipFile(p).read(n) if kind == 'zip' else p.read_bytes()
        assert len(data) == part['raw_bytes'] and sha(data) == part['raw_sha256']
        raw += data
    assert sha(raw) == NINE == man['html_sha256'] and len(raw) == man['html_bytes']
    return raw

# ---------------------------------------------------------------- generic helpers
def run_builder(script_dir, script, args, extra_files=()):
    """Run an exact-base builder in a throwaway copy of its directory (they write reports next to themselves)."""
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / script_dir.name
        shutil.copytree(script_dir, d)
        for src, name in extra_files: shutil.copyfile(src, d / name)
        r = subprocess.run([sys.executable, str(d / script), *map(str, args)], cwd=d, capture_output=True, text=True)
        if r.returncode: raise SystemExit(f'{script_dir.name}/{script} başarısız:\n{r.stderr[-2000:]}')
        return r.stdout.strip()[-600:]

def load(path):
    spec = importlib.util.spec_from_file_location('m_' + sha(str(path).encode())[:8], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def pairs_apply(data, pairs, label):
    out = data
    for old, new in pairs:
        if out.count(old) != 1: raise Conflict(f'{label}: çapa {out.count(old)} kez')
        if new != old and out.count(new) != 0 and old not in new: raise Conflict(f'{label}: hedef metin zaten var')
        out = out.replace(old, new, 1)
    back = out
    for old, new in reversed(pairs): back = back.replace(new, old, 1)
    if back != data: raise Conflict(f'{label}: geri dönüş birebir değil')
    return out, len(pairs)

def code_regions(data, min_run=2048):
    """Byte ranges outside long base64/data runs (where executable JS lives)."""
    regions, last = [], 0
    for m in re.finditer(rb'[A-Za-z0-9+/=]{%d,}' % min_run, data):
        if m.start() > last: regions.append((last, m.start()))
        last = m.end()
    regions.append((last, len(data)))
    return regions

def scan_window(data, size, digest, regions, line_starts_only=False):
    want = bytes.fromhex(digest); hits = []
    mv = memoryview(data); H = hashlib.sha256
    if line_starts_only:
        j = 0
        while j < len(data):
            if j + size <= len(data) and H(mv[j:j+size]).digest() == want: hits.append(j)
            n = data.find(b'\n', j)
            if n < 0: break
            j = n + 1
        return hits
    for a, b in regions:
        for j in range(a, max(a, b - size + 1)):
            if H(mv[j:j+size]).digest() == want: hits.append(j)
    return hits

# ---------------------------------------------------------------- Dot adapters (content-located, pins skipped)
def dot_pairs_from_ast(path, names):
    tree = ast.parse(path.read_text()); vals = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            vals[node.targets[0].id] = ast.literal_eval(node.value)
    return vals

def dot_m21(data):
    v = dot_pairs_from_ast(QA / 'v317-full-audit/phase28-combat/m21-shield-grant-fx.py', {'pairs'})
    return pairs_apply(data, v['pairs'], 'M21')

def dot_m18(data):
    v = dot_pairs_from_ast(QA / 'v317-full-audit/phase28-m18-contact/m18_contact_receipt.py', {'a', 'b'})
    return pairs_apply(data, [(v['a'], v['b'])], 'M18')

def dot_m12(data):
    m = load(QA / 'phase28-m11-m20-visual/m12-contact-presentation.py')
    return pairs_apply(data, [(a, b) for _, a, b in m.EDITS], 'M12')

def dot_sites(data, path, label):
    """M43/M46 insertion-only segments located at line starts by (length, SHA-256); result segments must equal Dot's pins."""
    m = load(path)
    try: pos = m.locate(data, [(n, on, oh) for n, on, oh, *_ in m.SITES])
    except ValueError as e: raise Conflict(f'{label}: {e}')
    changes = []
    for name, on, oh, nn, nh, edits in m.SITES:
        s = pos[name]; seg = m.insertion_edits(data[s:s+on], edits, False)
        if (len(seg), sha(seg)) != (nn, nh): raise Conflict(f'{label}: {name} segment pini tutmadı')
        changes.append((s, s + on, seg))
    return splice(data, changes), len(changes)

def dot_m30(data):
    d = QA / 'v317-full-audit/phase28-m21-m30/m30-v2-hash-only'
    m = load(d / 'apply.py'); rules = json.loads((d / 'recipe.json').read_text())['changes']
    try: offs = m.locate(data, rules, 'before')
    except ValueError as e: raise Conflict(f'M30: {e}')
    changes = []
    for p, r in zip(offs, rules):
        seg = m.apply_span(data[p:p + r['before']['size']], r, 'before'); changes.append((p, p + r['before']['size'], seg))
    return splice(data, changes), len(changes)

def dot_m08(data):
    m = load(QA / 'v317-full-audit/p28-m01-m10-visual/m08-authored-hit-receipt.py')
    try: o, size = m.locate(data, False)
    except ValueError as e: raise Conflict(f'M08: {e}')
    old = data[o:o+size]; new = m.transform(old, False)
    if sha(data[o-m.LEAD:o] + old + data[o+size:o-m.LEAD+m.BODY_LEN]) != m.BODY_SHA: raise Conflict('M08: içeren tanım farklı')
    return data[:o] + new + data[o+size:], 1

def dot_m53(data, regions):
    m = load(QA / 'v317-full-audit/minions/m53-receipt-patch.py'); R = m.RECIPE; n = R['context_bytes']
    changes = []
    for e in R['edits']:
        cand = [j for j in scan_window(data, n, e['after_context_sha256'], regions, line_starts_only=True)
                if j >= n and sha(data[j-n:j]) == e['before_context_sha256']]
        if len(cand) != 1:
            cand = [j for j in scan_window(data, n, e['after_context_sha256'], regions) if j >= n and sha(data[j-n:j]) == e['before_context_sha256']]
        if len(cand) != 1: raise Conflict(f"M53: bağlam {len(cand)} kez (ofset {e['offset']})")
        changes.append((cand[0], cand[0], e['insert'].encode('ascii')))
    return splice(data, changes), len(changes)

def dot_m37(data, regions):
    m = load(QA / 'v317-full-audit/integration-phase28/m37-stock-native/m37_exact_delta.py')
    hits = scan_window(data, m.SPAN, m.OLD_SPAN, regions)
    if len(hits) != 1: raise Conflict(f'M37: aralık {len(hits)} kez')
    j = hits[0] + (m.SPLIT - m.POS); out = data[:j] + m.ADD + data[j:]
    if sha(out[hits[0]:hits[0] + m.SPAN + len(m.ADD)]) != m.NEW_SPAN: raise Conflict('M37: yeni aralık pini tutmadı')
    return out, 1

def splice(data, changes):
    out, cur = [], 0
    for s, e, seg in sorted(changes):
        if s < cur: raise Conflict('segmentler örtüşüyor')
        out += [data[cur:s], seg]; cur = e
    out.append(data[cur:]); return b''.join(out)

# ---------------------------------------------------------------- JS syntax gate
NODE_SYNTAX = r"""
const fs=require('fs'),vm=require('vm');const s=fs.readFileSync(process.argv[1],'utf8');
const re=/<script(?![^>]*\bsrc=)([^>]*)>([\s\S]*?)<\/script>/gi;let m,n=0,bad=[];
let mods=0;while((m=re.exec(s))){const attrs=m[1]||'';if(/type=["']module["']/i.test(attrs)){mods++;continue}if(/type=["'](?!text\/javascript)[^"']+["']/i.test(attrs))continue;n++;
 try{new vm.Script(m[2],{filename:'inline-'+n})}catch(e){bad.push({n,err:String(e).slice(0,200),at:m.index})}}
console.log(JSON.stringify({scripts:n,modules_skipped:mods,errors:bad}));
"""

def syntax_gate(path):
    r = subprocess.run(['node', '--max-old-space-size=4096', '-e', NODE_SYNTAX, str(path)], capture_output=True, text=True)
    if r.returncode: raise SystemExit('sözdizimi kapısı çalışmadı: ' + r.stderr[-800:])
    return json.loads(r.stdout)

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--private', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--version-code', type=int, default=326)
    ap.add_argument('--skip', default='', help='virgüllü adım adları, ör. claude_c1c3,dot (A/B için)')
    ap.add_argument('--strict', action='store_true'); ap.add_argument('--keep-stages', action='store_true')
    a = ap.parse_args(); skip = set(filter(None, a.skip.split(',')))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix='afp-rc1-'))
    priv = Private(a.private, work); report = {'version_code': a.version_code, 'skip': sorted(skip), 'perf_p2': True, 'steps': []}
    def stage(name, data, before, edits, note='', status='applied'):
        report['steps'].append({'step': name, 'status': status, 'input': sha(before), 'output': sha(data),
                                'bytes': len(data), 'delta': len(data) - len(before), 'edits': edits, 'note': note})
        print(f"{name:14} {status:9} {sha(data)[:16]} {len(data):>10} Δ{len(data)-len(before):+} {note}", flush=True)
        if a.keep_stages: (out / f'{len(report["steps"]):02d}-{name}.html').write_bytes(data)
    order = ['nine', 'a13', 'a14', 'a15', 'c5v2']
    start = next((n for n in reversed(order[1:]) if PIN[n] in priv.index and not (n == 'c5v2' and 'c5v2' in skip)), 'nine')
    if start == 'nine':
        data = join_nine(priv); stage('nine', data, data, 0, 'dokuz-yama kök kaynak')
    else:
        data = priv.get(PIN[start], start).read_bytes(); stage(start, data, data, 0, 'özel girdiden hazır pinli aşama')
    q = work / f'{start}.html'; q.write_bytes(data)
    if order.index(start) < order.index('a13'):
        dst = work / 'a13.html'
        run_builder(IP / 'a13', 'port-nine.py', [q, priv.get(BLOBS['a13_atlas'], 'a13_atlas'), priv.get(BLOBS['a13_manifest'], 'a13_manifest'), dst],
                    extra_files=[(priv.get(BLOBS['a13_manifest'], 'a13_manifest'), 'manifest.json')])
        nd = dst.read_bytes(); assert sha(nd) == PIN['a13'], 'A13 çıktısı pinle eşleşmedi'; stage('a13', nd, data, 5, 'İskelet Savaşçı atlası'); data, q = nd, dst
    for name, atlas in [('a14', 'a14_atlas'), ('a15', 'a15_atlas')]:
        if order.index(start) >= order.index(name): continue
        dst = work / f'{name}.html'
        run_builder(IP / name, 'build-live.py', [q, priv.get(BLOBS[atlas], atlas), dst])
        nd = dst.read_bytes(); assert sha(nd) == PIN[name], f'{name} çıktısı pinle eşleşmedi'
        stage(name, nd, data, None, 'canlı atlas, eski mezar korunur'); data, q = nd, dst
    if 'c5v2' not in skip and start != 'c5v2':
        dst = work / 'c5v2.html'; run_builder(IP / 'c5', 'build-v2.py', [q, dst]); nd = dst.read_bytes()
        assert sha(nd) == PIN['c5v2'], 'C5 V2 çıktısı pinle eşleşmedi'; stage('c5v2', nd, data, 1, 'QA düzeltilmiş yan yuva yumuşatma'); data = nd
    def node_step(mode, data):
        i, o = work / f'{mode}-in.html', work / f'{mode}-out.html'
        for f in (i, o):
            if f.exists(): f.unlink()
        i.write_bytes(data)
        r = subprocess.run(['node', str(Path(__file__).with_name('astra_anchor.cjs')), mode, str(i), str(o)], capture_output=True, text=True)
        if r.returncode: raise Conflict(f'astra_{mode}: ' + r.stderr.strip()[-600:])
        return o.read_bytes()
    def guarded(name, fn, *args):
        nonlocal data
        if name in skip or name.split('_')[0] in skip: stage(name, data, data, 0, 'atlandı', 'skipped'); return
        before = data
        try: nd, edits = fn(data, *args)
        except Exception as e:
            if type(e).__name__ != 'Conflict': raise
            stage(name, data, before, 0, str(e), 'conflict')
            if a.strict: raise SystemExit(f'--strict: {e}')
            return
        data = nd; stage(name, data, before, edits)
    guarded('astra_p0', lambda d: (node_step('p0', d), 'patch-cloud+patch-google+native'))
    cc = load(QA / 'claude-combat/patch.py')
    c13 = [(o.encode('utf-8'), n.encode('utf-8')) for pid, _, o, n in cc.PATCHES if pid in ('C1', 'C3')]
    assert len(c13) == 2, 'patch.py C1/C3 bulunamadı'
    guarded('claude_c1c3', lambda d: pairs_apply(d, c13, 'C1C3'))
    sys.path.insert(0, str(Path(__file__).parent)); import dot_a15
    # M12 çıkarıldı: Dot a42d99af (SECOND-HIT-740-RED) adayı ortak sürüme almadı (ikinci vuruş pozu mızrağı 17 px dikleştiriyor).
    for name, fn in [('dot_m18', dot_m18), ('dot_m21', dot_m21), ('dot_m08', dot_m08),
                     ('dot_m53', dot_a15.m53), ('dot_m43', dot_a15.m43), ('dot_m46', dot_a15.m46),
                     ('dot_m30', dot_a15.m30), ('dot_m30k2_m37', dot_a15.dispatch_m30_m37)]:
        guarded(name, fn)
    # P1 (sprite-sheet hücre önbelleği) GERİ ALINDI, 12.12.2026: tuval zorla boşaltılarak ölçülen gerçek kare maliyetinde yalnız %3–10
    # kazanç (asıl maliyet atlas çözme değil, skin2D filtre/gölge katmanı); ImageBitmap varyantı da piksel-aynı değil. Ayrıntı: RC-DURUM.md.
    # RC1.3: Dot'un kalan doğrulanmış minyon tarifleri + ödül ekranı hızlandırması (dot_rc13.py; tarif dosyaları blob ile sabit).
    import dot_rc13
    # Dot'un 324'e özel (RC1.2) tarifleri: Dot'un aday hash'lerini birebir veren düzenlemeler (dot-rc12/README.md).
    for name in ['m22', 'm24', 'm31', 'm33', 'm36', 'm44', 'm47', 'm52', 'm54', 'm59']:
        guarded('dot12_' + name, dot_rc13.rc12(name))
    # 324 sürümü olmayan eski doğrulanmış tarifler (çapalar değişmeden uygulanır) ve ödül ekranı hızlandırması.
    # M28/M32: Dot'un 324 sürümü doğrulandı ama kodu yayımlanmadı; eski tarif farklı çıktı verdiği için alınmadı.
    for name in ['m06', 'm11', 'reward_fast']:
        guarded('dot_' + name if name.startswith('m') else name, dot_rc13.step(name))
    # P2 (skin2D filtre/gölge katmanını birim sınırına kırpma): kullanıcı onayı 12.12.2026, 3.60.324'ten itibaren resmî adayda.
    import perf_p2
    guarded('perf_p2', perf_p2.apply)
    guarded('astra_compose', lambda d: (node_step('compose', d), 'hakem/istemci ortak çevrim içi motor'))
    # ChatGPT QA (qa/phase28-cross-agent-collection c2ee12c2): bulut geri yükleme koruması ve teşhis yaşam döngüsü; hakem de içerir.
    guarded('qa_cloud_restore_guard', dot_rc13.qa_html('cloud_restore_guard'))
    guarded('qa_audit_lifecycle', dot_rc13.qa_html('audit_lifecycle'))
    guarded('qa_account_slot_guard', dot_rc13.qa_html('account_slot_guard'))
    guarded('qa_account_rollback', dot_rc13.qa_html('account_rollback'))
    # ChatGPT QA d3ca799 / f777ea2: elle kayıt yükleme/içe aktarma/sıfırlama hesap kilidi ve sıfırlamada eski otomatik yedeğin geri gelmesi.
    guarded('qa_manual_profile_write_guard', dot_rc13.qa_html('manual_profile_write_guard'))
    guarded('qa_local_reset_snapshot_guard', dot_rc13.qa_html('local_reset_snapshot_guard'))
    # Dot RC1.3 (325) teslimleri: M28+M32, M38+M39+M40 (dot-rc13/README.md).
    guarded('dot13_m28_m32', dot_rc13.rc13('m28_m32'))
    guarded('dot13_m38_m40', dot_rc13.rc13('m38_m40'))
    guarded('qa_reset_cloud_guard', dot_rc13.qa_html('reset_cloud_guard'))
    guarded('qa_cloud_restore_write_lock', dot_rc13.qa_html('cloud_restore_write_lock'))
    # Server referee = online compose output without the Android stamp (Astra convention: referee vs package differ only in meta/title).
    ref = out / 'referee.html'
    if ref.exists(): ref.unlink()
    ref.write_bytes(data); report['referee_sha256'] = sha(data); report['referee_bytes'] = len(data)
    # Android version stamp (same markers Astra's qa/android.py rewrites)
    before = data; code = str(a.version_code).encode()
    for marker in (b'<meta name="afp-build" content="v3.60.316" />', b'<title>Arena Forge Pro v3.60.316</title>'):
        if data.count(marker) != 1: raise SystemExit('sürüm işareti benzersiz değil: ' + marker.decode())
        data = data.replace(marker, marker.replace(b'316', code))
    stage('android_stamp', data, before, 2, f'v3.60.{a.version_code}')
    final = out / 'index.html'
    if final.exists(): final.unlink()
    final.write_bytes(data)
    report['syntax'] = syntax_gate(final); report['final_sha256'] = sha(data); report['final_bytes'] = len(data)
    (out / 'rc1-build-report.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps({'final': sha(data), 'referee': report['referee_sha256'], 'bytes': len(data), 'syntax_errors': len(report['syntax']['errors']),
                      'conflicts': [s['step'] for s in report['steps'] if s['status'] == 'conflict']}, ensure_ascii=False))
    shutil.rmtree(work, ignore_errors=True)
    if report['syntax']['errors']: raise SystemExit('sözdizimi hatası: ' + json.dumps(report['syntax']['errors'][:3], ensure_ascii=False))

if __name__ == '__main__':
    main()
