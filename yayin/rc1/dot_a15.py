"""RC1 — Dot makbuz yamalarının A15 tabanına uyarlanması (M53, M43, M46, M30, M37).

Dot'un tarifleri bb564/f37c tabanlarına pinlidir. A15'te (12.12.2026, 6ec31c85) ölçülen durum:
  * M53 bb564 tarifi (374c41f): beş eklemenin 48 bayt önce/sonra bağlam SHA-256'ları M43'ten ÖNCE birebir eşleşir → birebir uygulanır.
  * M43 / M46: `store_owner` ve `record_recipient` segmentleri birebir bulunur (Dot segment pinleriyle). `scope_recipient`
    satırları A15'te farklıdır (M53 `const t=` öneki; A05 koçbaşı `const pos=` istisnası). Dot'un GÖRELİ ekleme konumları
    (M43: 0 ve 10 = "  const t=" sonrası; M46: 0 ve 12 = "  const pos=" sonrası) aynı satıra, önek doğrulamasıyla uygulanır.
  * M30 V2: 5 kuralın 4'ü birebir; 3. kural (v2.97 kaldırılmış-efekt döngüsünde flame_wall) ve M37 (aynı döngüde
    El Arabalı Topçu ability_burst) bb564'te 186 bayt farklı bir satıra pinlidir. A15 satırında tek düzenlemeyle
    anlamsal olarak birleştirilir: özgün çizici `draw` olarak yakalanır, flame_wall → afM30GroundTravel (tembel başvuru),
    ability_burst yalnız afn_el_arabali_topcu için özgün çizici, diğer tüm anahtarlar eskisi gibi boş işlev.
Her düzenleme benzersizlik + tam geri dönüş ile denetlenir; uymazsa Conflict.
"""
import hashlib, importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
QA = Path(__file__).resolve().parents[2] / 'qa'

class Conflict(Exception): pass

def sha(b): return hashlib.sha256(b).hexdigest()

def load(path):
    spec = importlib.util.spec_from_file_location('m_' + sha(str(path).encode())[:8], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def code_regions(data, min_run=2048):
    import re
    regions, last = [], 0
    for m in re.finditer(rb'[A-Za-z0-9+/=]{%d,}' % min_run, data):
        if m.start() > last: regions.append((last, m.start()))
        last = m.end()
    regions.append((last, len(data))); return regions

def find_context(data, n, before, after, regions):
    wa, wb = bytes.fromhex(after), bytes.fromhex(before); mv = memoryview(data); H = hashlib.sha256; hits = []
    for a, b in regions:
        for j in range(max(a, n), b - n + 1):
            if H(mv[j:j+n]).digest() == wa and H(mv[j-n:j]).digest() == wb: hits.append(j)
    return hits

def splice(data, changes):
    out, cur = [], 0
    for s, e, seg in sorted(changes):
        if s < cur: raise Conflict('segmentler örtüşüyor')
        out += [data[cur:s], seg]; cur = e
    out.append(data[cur:]); return b''.join(out)

def unique(data, needle, label):
    c = data.count(needle)
    if c != 1: raise Conflict(f'{label}: çapa {c} kez')
    return data.index(needle)

def line_at(data, prefix, must_contain, label):
    """Unique line starting with `prefix` that contains `must_contain`; returns (start, end) excluding newline."""
    hits = []; i = 0
    while True:
        i = data.find(b'\n' + prefix, i)
        if i < 0: break
        s = i + 1; e = data.find(b'\n', s)
        if must_contain in data[s:e]: hits.append((s, e))
        i = s
    if len(hits) != 1: raise Conflict(f'{label}: satır {len(hits)} kez')
    return hits[0]

def relative_inserts(segment, edits):
    out, last = [], 0
    for old_pos, _new_pos, text in edits:
        if old_pos < last or old_pos > len(segment): raise Conflict('göreli ekleme konumu geçersiz')
        out += [segment[last:old_pos], text.encode()]; last = old_pos
    out.append(segment[last:]); return b''.join(out)

# ------------------------------------------------------------------ M53 (birebir bb564 tarifi, M43'ten önce)
def m53(data):
    R = json.loads((QA / 'v317-full-audit/minions/m53-bb564-receipt-recipe.json').read_text()); n = R['context_bytes']
    regions = code_regions(data); changes = []
    for e in R['edits']:
        hits = find_context(data, n, e['before_context_sha256'], e['after_context_sha256'], regions)
        if len(hits) != 1: raise Conflict(f"M53: bağlam {len(hits)} kez (bb564 ofset {e['offset']})")
        changes.append((hits[0], hits[0], e['insert'].encode('ascii')))
    out = splice(data, changes)
    if len(out) - len(data) != R['candidate_bytes'] - R['base_bytes']: raise Conflict('M53: bayt farkı tarifle eşleşmedi')
    return out, len(changes)

# ------------------------------------------------------------------ M43 / M46 (segment pinleri + göreli satır uyarlaması)
def _sites(data, path, label, scope_prefix, scope_contains):
    m = load(path)
    pinned = [(n, on, oh) for n, on, oh, *_ in m.SITES if n != 'scope_recipient']
    try: pos = m.locate(data, pinned)
    except ValueError as e: raise Conflict(f'{label}: {e}')
    changes = []
    for name, on, oh, nn, nh, edits in m.SITES:
        if name == 'scope_recipient':
            s, e = line_at(data, scope_prefix, scope_contains, label + ' scope')
            seg = data[s:e]
            if not seg.startswith(scope_prefix) or max(p for p, _, _ in edits) > len(scope_prefix):
                raise Conflict(f'{label}: göreli konum önek dışında')
            changes.append((s, e, relative_inserts(seg, edits)))
        else:
            s = pos[name]; seg = m.insertion_edits(data[s:s+on], edits, False)
            if (len(seg), sha(seg)) != (nn, nh): raise Conflict(f'{label}: {name} segment pini tutmadı')
            changes.append((s, s + on, seg))
    return splice(data, changes), len(changes)

def m43(data):
    return _sites(data, QA / 'v317-full-audit/phase28-m43-recipient/m43_delta.py', 'M43', b'  const t=', b'units.find(v=>v&&v.lane===f.lane')

def m46(data):
    return _sites(data, QA / 'v317-full-audit/phase28-m46-recipient/m46_delta.py', 'M46', b'  const pos=', b"name==='fx_302_ram'?c:(t?af285Pos(t):c)")

# ------------------------------------------------------------------ M30 V2 (kural 0,1,3,4 birebir) + M30 kural 2 & M37 birleşik
DISPATCH_OLD = b'"pull_line"])if(AF285_VFX[k])AF285_VFX[k]=n;'
DISPATCH_NEW = (b'"pull_line"])if(AF285_VFX[k]){const draw=AF285_VFX[k];AF285_VFX[k]='
                b'k==="flame_wall"?function(f,p){if(typeof afM30GroundTravel==="function")return afM30GroundTravel(f,p);}:'
                b'k==="ability_burst"?function(f,p){if(f.card==="afn_el_arabali_topcu")return draw(f,p);}:n;}')

def m30(data):
    d = QA / 'v317-full-audit/phase28-m21-m30/m30-v2-hash-only'
    mod = load(d / 'apply.py'); rules = json.loads((d / 'recipe.json').read_text())['changes']
    keep = [r for i, r in enumerate(rules) if i != 2]
    try: offs = mod.locate(data, keep, 'before')
    except ValueError as e: raise Conflict(f'M30: {e}')
    changes = [(p, p + r['before']['size'], mod.apply_span(data[p:p + r['before']['size']], r, 'before')) for p, r in zip(offs, keep)]
    return splice(data, changes), len(changes)

def dispatch_m30_m37(data):
    unique(data, DISPATCH_OLD, 'M30k2+M37 dağıtım')
    if b'afM30GroundTravel' not in data: raise Conflict('M30 kural 0 (afM30GroundTravel) önce uygulanmalı')
    out = data.replace(DISPATCH_OLD, DISPATCH_NEW, 1)
    if out.replace(DISPATCH_NEW, DISPATCH_OLD, 1) != data: raise Conflict('dağıtım geri dönüşü birebir değil')
    return out, 1
