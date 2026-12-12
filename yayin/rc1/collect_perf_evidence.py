"""Collects the 12.12.2026 performance and pixel-equivalence measurements into one public evidence JSON (numbers only;
no game HTML, atlas or screenshot content). usage: python3 yayin/rc1/collect_perf_evidence.py OUT.json"""
import json, os, sys

P = '/var/tmp/afp-perf'


def load(path):
    try:
        with open(path) as f: return json.load(f)
    except FileNotFoundError:
        return None


def rt(d):
    """Condensed real-time run summary."""
    if not d: return None
    keep = {k: d.get(k) for k in ('duration', 'fps', 'renderedFps', 'drawOver33', 'drawOver16', 'units', 'errors', 'elapsed')}
    for k in ('draw', 'flush', 'drawPlusFlush', 'interval', 'tick'):
        if d.get(k): keep[k] = {x: d[k][x] for x in ('n', 'p50', 'p95', 'p99', 'max')}
    keep['heapMB'] = d.get('heapMB'); keep['rendererRssMB'] = d.get('rssMB'); keep['pageErrors'] = len(d.get('pageErrors') or [])
    if d.get('cells'): keep['p1CellCache'] = d['cells']
    if d.get('skin'): keep['skin2D'] = d['skin']
    if d.get('diag'): keep['diag'] = {k: d['diag'].get(k) for k in ('low', 'cores', 'renderMs')}
    return keep


def brk(d):
    if not d or not d.get('breakdown'): return None
    b = d['breakdown']; base = b['base']['totalP50']
    return {'frames': d['draw']['n'], 'errors': d.get('errors'), 'configs': {k: {'n': v['n'], 'totalP50': v['totalP50'], 'drawP50': v['drawP50'], 'flushP50': v['flushP50'],
            'totalMean': v['totalMean'], 'savedVsBaseP50': round(base - v['totalP50'], 1), 'stubInstalled': v.get('ok', True)} for k, v in b.items()}}


ev = {
    'date': '2026-12-12',
    'environment': {
        'where': 'bulut konteyneri, 4 çekirdek, headless Chromium (yazılımsal Canvas; GL satırları SwiftShader)',
        'game_frame_cap': 'oyun 4 çekirdeği LOW_POWER_DEVICE sayar → 30 FPS tavanı (RENDER_FRAME_MS 33,3)',
        'viewport': '740×360 CSS, oyun tuvali 1110×540',
        'crowd': '36 birim başlangıç, 59 oynanabilir türün hepsi, takviyeyle ≤42 canlı, HP×6, portal HP sabit',
        'caveat': 'Android FPS ölçümü değildir; fiziksel cihaz testi kullanıcıya aittir.',
        'method_note': 'drawImage süreleri tek başına yanıltıcı: Chrome tuvali kare sonunda rasterleştirir. Gerçek maliyet için '
                       'RT_FLUSH=1 her çizimden sonra getImageData(0,0,1,1) ile kaydı zorla boşaltır (draw+flush).',
    },
    'p1_atlas_cell_cache': {
        'status': 'GERİ ALINDI',
        'realtime_uncapped_rc1_vs_p1': {f'{n}-{s}': rt(load(f'{P}/suite/{n}-{s}.json')) for s in (30, 60, 120) for n in ('rc1', 'p1')},
        'forced_flush_20s': {n: rt(load(f'{P}/flush/{n}-20.json')) for n in ('rc1', 'p1')},
        'swiftshader_gl_20s': {n: rt(load(f'{P}/flush/{n}-gl-20.json')) for n in ('rc1', 'p1')},
        'pixel_imagebitmap_vs_image_software': (lambda d: d and {k: d[k] for k in ('mode', 'sheets', 'cases', 'identical', 'maxChannelDiff', 'diffPixelRatio', 'pixelsOver8')})(load(f'{P}/pixeq/sw.json')),
        'pixel_cause_experiment': load(f'{P}/pixexp/sw.json'),
    },
    'frame_cost_breakdown_round_robin_flush': {
        'L1_rc1': brk(load(f'{P}/brk/rc1.json')), 'L1_p1': brk(load(f'{P}/brk/p1.json')),
        'L2_rc1_unit_renderers': brk(load(f'{P}/brk/rc1-L2.json')), 'L3_rc1_skin2D_filter_shadow': brk(load(f'{P}/brk/rc1-L3.json')),
        'note': 'Bir yapılandırma o karede ilgili çiziciyi devre dışı bırakır (yalnız ölçüm); kaydedilen fark o çizicinin gerçek kare maliyetidir.',
    },
    'p2_skin2D_layer_clip': {
        'status': 'ADAY — kullanıcı onayı bekliyor; yayın derlemesinde yok (build_rc.py --with-perf-p2)',
        'forced_flush_30s_rc1_vs_p2': {n: rt(load(f'{P}/p2rt/{n}-flush-30.json')) for n in ('rc1', 'p2')},
        'realtime_uncapped_rc11_vs_p2': {f'{n}-{s}': rt(load(f'{P}/suite2/{n}-{s}.json')) for s in (30, 60, 120) for n in ('rc11', 'p2')},
        'forced_flush_60s_rc11_vs_p2': {n: rt(load(f'{P}/suite2/{n}-flush-60.json')) for n in ('rc11', 'p2')},
        'full_frame_pixel_ab': {w: load(f'{P}/p2eq/eq-{w}.json') for w in ('740', '800')},
    },
}
out = sys.argv[1]
with open(out, 'w') as f: json.dump(ev, f, ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out), 'bytes')
