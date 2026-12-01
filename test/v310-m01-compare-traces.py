#!/usr/bin/env python3
"""Compare actual M01 battle traces, ignoring only visual Y offsets."""
import argparse
import json
import math
import zipfile
from pathlib import Path


def load(path):
    if path.suffix == '.zip':
        with zipfile.ZipFile(path) as archive:
            files = [n for n in archive.namelist() if n.endswith('m01-opposed-results.json')]
            assert len(files) == 1, 'Expected one trace JSON'
            return json.loads(archive.read(files[0]))
    return json.loads(path.read_text())


def compare(before, after):
    labels = {f'{w}-{lane}' for w in (800, 740) for lane in range(3)}
    assert len(before) == len(after) == 6
    assert {c['stat']['label'] for c in before} == labels
    assert {c['stat']['label'] for c in after} == labels
    result = []
    for left, right in zip(before, after):
        a, b = left['stat'], right['stat']
        assert a['label'] == b['label']
        assert all(a[k] == b[k] for k in a if k not in ('minDepthGap', 'depthSamples'))
        assert a['errors'] == 0 and not a['crossings']
        assert a['deathObserved'] and a['elimination'] and a['opposedMoves'] > 0
        assert len(left['trace']) == len(right['trace']) == a['frames']
        gaps = [[], []]
        matches = 0
        ratios, center_drifts = [], []
        for x, y in zip(left['trace'], right['trace']):
            assert all(x[k] == y[k] for k in ('t', 'fx', 'fallen'))
            for team in ('ally', 'enemy'):
                rows = x['rows'][team], y['rows'][team]
                assert len(rows[0]) == len(rows[1]) == 2
                for u, v in zip(*rows):
                    assert all(u[k] == v[k] for k in ('x', 'hp', 'atk', 'alive', 'phase', 'rig'))
                    assert bool(u['vis']) == bool(v['vis'])
                    if u['vis']:
                        assert math.isclose(u['vis']['x'], v['vis']['x'], abs_tol=1e-8, rel_tol=0)
                        matches += 1
                if all(p['alive'] and p['rig'] and p['vis'] for row in rows for p in row):
                    old, new = [abs(row[0]['vis']['y'] - row[1]['vis']['y']) for row in rows]
                    ratio = new / old
                    drift = abs(sum(p['vis']['y'] for p in rows[0])/2 - sum(p['vis']['y'] for p in rows[1])/2)
                    assert 1.249 <= ratio <= 1.251, ('formation width ratio', a['label'], ratio)
                    assert drift <= 1e-8, ('formation center drift', a['label'], drift)
                    ratios.append(ratio)
                    center_drifts.append(drift)
                for i, row in enumerate(rows):
                    if all(u['alive'] and u['vis'] and u['rig'] for u in row):
                        gaps[i].append(abs(row[0]['vis']['y'] - row[1]['vis']['y']))
        assert len(gaps[0]) == len(gaps[1]) >= 100
        assert all(math.isfinite(g) for values in gaps for g in values)
        assert min(gaps[1]) >= 24
        assert min(gaps[1]) >= min(gaps[0])
        assert len(ratios) == len(gaps[0])
        result.append({'label': a['label'], 'frames': a['frames'], 'visible_x_matches': matches,
                       'depth_samples': len(gaps[0]), 'before_min': min(gaps[0]), 'after_min': min(gaps[1]),
                       'ratio_min': min(ratios), 'ratio_max': max(ratios), 'center_drift_max': max(center_drifts)})
    return {'gameplay_equal': True, 'cases': result,
            'frames': sum(c['frames'] for c in result),
            'visible_x_matches': sum(c['visible_x_matches'] for c in result),
            'depth_samples': sum(c['depth_samples'] for c in result)}


def negative_tests(before, after):
    """Ensure the acceptance gate rejects deliberately corrupted copies of real traces."""
    from copy import deepcopy
    mutations = {
        'hp': lambda c: c[0]['trace'][0]['rows']['ally'][0].__setitem__('hp', 1),
        'x': lambda c: c[0]['trace'][0]['rows']['ally'][0].__setitem__('x', .99),
        'phase': lambda c: c[0]['trace'][0]['rows']['ally'][0].__setitem__('phase', 999),
        'alive': lambda c: c[0]['trace'][0]['rows']['ally'][0].__setitem__('alive', False),
        'depth': lambda c: c[0]['trace'][0]['rows']['ally'][0]['vis'].__setitem__('y', c[0]['trace'][0]['rows']['ally'][1]['vis']['y']),
        'center': lambda c: [u['vis'].__setitem__('y', u['vis']['y'] + 2) for u in c[0]['trace'][0]['rows']['ally']],
        'crossing': lambda c: c[0]['stat']['crossings'].append({'test': True}),
        'frame_count': lambda c: c[0]['trace'].pop(),
    }
    rejected = []
    for name, mutate in mutations.items():
        candidate = deepcopy(after)
        mutate(candidate)
        try:
            compare(before, candidate)
        except AssertionError:
            rejected.append(name)
        else:
            raise AssertionError('Undetected corruption: ' + name)
    return rejected


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    parser.add_argument('--negative-tests', action='store_true')
    args = parser.parse_args()
    before, after = load(args.before), load(args.after)
    result = compare(before, after)
    if args.negative_tests:
        result['mutation_rejections'] = negative_tests(before, after)
    print(json.dumps(result, indent=2))
