#!/usr/bin/env python3
"""Strict offline M01 platform gate. Visual/device/online acceptance is separate."""
import argparse
import json
import re
import zipfile

LABELS = {f'{w}-{lane}' for w in (800, 740) for lane in range(3)}
TEAMS = ('ally', 'enemy')
CORE = ('hp', 'x', 'atk', 'alive', 'phase', 'rig')
HERO = {'ally': 'ruul', 'enemy': 'noella', 'allyLevel': 1, 'enemyLevel': 1}
INPUTS = {'app/src/main/assets/www/index.html', 'test/v310-m01-opposed.cjs'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path, trace_name, commit):
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None, 'bad ZIP CRC')
        def read(name):
            matches = [n for n in z.namelist() if n.rsplit('/', 1)[-1] == name]
            require(len(matches) == 1, 'missing/duplicate ' + name)
            return z.read(matches[0])
        lines = read('platform-inputs.txt').decode().splitlines()
        require(len(lines) == 3 and lines[0] == commit, 'wrong commit or metadata')
        hashes = {}
        for line in lines[1:]:
            digest, name = line.split(maxsplit=1)
            require(re.fullmatch('[0-9a-f]{64}', digest) and name not in hashes, 'bad hash entry')
            hashes[name] = digest
        require(set(hashes) == INPUTS, 'wrong input paths')
        cases = json.loads(read(trace_name))
    require(len(cases) == 6 and {c['stat']['label'] for c in cases} == LABELS, 'scenario coverage')
    return hashes, {c['stat']['label']: c for c in cases}


def state(frame):
    result = {k: frame[k] for k in ('t', 'fx', 'fallen')}
    require(set(frame['rows']) == set(TEAMS), 'team coverage')
    for team in TEAMS:
        require(len(frame['rows'][team]) == 2, 'squad coverage')
        result[team] = [{k: u[k] for k in CORE} for u in frame['rows'][team]]
    diag = frame['diag']
    for side in ('before', 'after'):
        snap = diag[side]
        require({k: snap['heroContext'][k] for k in HERO} == HERO, 'hero context mismatch')
        result[side] = {k: snap[k] for k in ('elapsed', 'seed', 'gameSeed', 'squads')}
    # Absolute wall clock and stack URLs are not gameplay fields. Keep all HP event values.
    result['hpWrites'] = [{k: v for k, v in event.items() if k != 'stack'} for event in diag['hpWrites']]
    return result


def compare(a, b):
    for c in (a, b):
        s = c['stat']
        require(s['errors'] == 0 and s['crossings'] == [], 'combat error/crossing')
        require(s['deathObserved'] and s['elimination'] and s['opposedMoves'] > 0, 'incomplete fight')
        require(s['minDepthGap'] >= 24 and s['depthSamples'] >= 100, 'formation gate')
        require(s['damage'] == {'ally': 100, 'enemy': 112}, 'damage regression')
        require(s['frames'] == len(c['trace']) and s['frames'] > 0, 'frame count invalid')
    require(len(a['trace']) == len(b['trace']), 'frame count differs')
    for i, (x, y) in enumerate(zip(a['trace'], b['trace'])):
        try:
            require(state(x) == state(y), 'gameplay or HP write differs')
        except (ValueError, KeyError, TypeError) as e:
            raise ValueError(f'frame {i}: {e}') from e
    for k in ('fx', 'opposedMoves', 'damage'):
        require(a['stat'][k] == b['stat'][k], 'summary differs: ' + k)
    return len(a['trace'])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('chromium'); p.add_argument('android'); p.add_argument('--commit', required=True)
    args = p.parse_args()
    require(re.fullmatch('[0-9a-f]{40}', args.commit), 'full commit SHA required')
    ha, a = load(args.chromium, 'm01-opposed-results.json', args.commit)
    hb, b = load(args.android, 'm01-native-combat.json', args.commit)
    require(ha == hb, 'different HTML or fixture hashes')
    results = {}
    for label in sorted(LABELS):
        try:
            results[label] = {'pass': True, 'frames': compare(a[label], b[label])}
        except (ValueError, KeyError, TypeError) as e:
            results[label] = {'pass': False, 'reason': str(e)}
    passed = all(x['pass'] for x in results.values())
    print(json.dumps({'commit': args.commit, 'hashes': ha, 'pass': passed, 'cases': results}, indent=2))
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
