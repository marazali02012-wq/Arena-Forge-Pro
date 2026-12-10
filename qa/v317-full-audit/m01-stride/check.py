#!/usr/bin/env python3
"""Compare real M01 capture traces and measure rendered foot-joint travel in stance."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean, median
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compare_traces import compare

STRIDE = '933c503121fca1a266200c14ed9b232448230d1c0f5e9f530eb064ba2951d3fc'


def gait(trace):
    cadence = []
    stance = []
    for first, second in zip(trace, trace[1:]):
        dt = second['t'] - first['t']
        for prev, curr in zip(first['actors'], second['actors'], strict=True):
            a, b = prev['pose'], curr['pose']
            if not (a and b and a['tau'] is None and b['tau'] is None and
                    min(a['weight'], b['weight']) > .98 and curr['x'] != prev['x']):
                continue
            cadence.append(2 * ((b['phase'] - a['phase']) % 1) / dt)
            for i in range(2):
                phase_a, phase_b = [(p['phase'] + .5 * i) % 1 for p in (a, b)]
                if phase_a <= phase_b < a['stance']:
                    stance.append(math.dist(a['feet'][i], b['feet'][i]))
    if not cadence or not stance:
        raise ValueError('no steady walking or planted-foot samples')
    return {'median_steps_per_sec': median(cadence), 'mean_stance_joint_px': mean(stance),
            'max_stance_joint_px': max(stance), 'stance_pairs': len(stance)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    parser.add_argument('--edge', action='store_true')
    args = parser.parse_args()
    a, b = [json.loads(p.read_text()) for p in (args.before, args.after)]
    report = compare(a, b, STRIDE)
    labels = [case['label'] for case in report['cases']]
    if args.edge:
        assert labels == ['740-lane0-grave', '800-lane2-special']
        death, special = [case['trace'] for case in b['cases']]
        first_grave = next(i for i, row in enumerate(death) if row['graves'] == 1 and not row['actors'][2]['live'])
        assert len(special[-1]['specialHits']) >= 2
        report.update(grave_frame=first_grave, special_hits=special[-1]['specialHits'])
    else:
        assert labels == [f'{w}-lane{i}' for w in (740, 800) for i in range(3)]
        for before, after, case in zip(a['cases'], b['cases'], report['cases'], strict=True):
            case['before_gait'], case['after_gait'] = [gait(x['trace']) for x in (before, after)]
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report['all_equal'] else 1)


if __name__ == '__main__':
    main()
