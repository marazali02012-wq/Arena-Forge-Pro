"""QA only: expand the known real-combat fixture; no game bytes are edited."""
import json, math, os, subprocess, sys, tempfile
from pathlib import Path

CASES = [(740, 'ally'), (740, 'enemy'), (800, 'ally'), (800, 'enemy')]
KEYS = 'phase enemyStun effects quake t hp enemyHp x enemyX facing hits kind'.split()


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def validate(a, b):
    for rows in (a, b):
        require(len(rows) == 113, 'incomplete combat trace')
        require(all(r['kind'] == 'af317_tas_body_candidate' for r in rows), 'wrong Stone Giant body')
        require(all(math.isfinite(r[k]) for r in rows for k in ('t', 'hp', 'enemyHp', 'x', 'enemyX', 'walk', 'hurt', 'hits')), 'invalid numbers')
        require(all(v['t'] > u['t'] for u, v in zip(rows, rows[1:])), 'time not increasing')
        require(any(r['walk'] > .45 for r in rows), 'no walk')
        require(rows[-1]['hits'] > rows[0]['hits'], 'no normal hit')
        require(min(r['hp'] for r in rows) < rows[0]['hp'], 'no received damage')
        require(min(r['enemyHp'] for r in rows) < rows[0]['enemyHp'], 'no inflicted damage')
        require(any(f[0] == 'lib' for r in rows for f in r['effects']), 'no special effect')
        # The transient quake queue is empty after resolution in this fixture.
        # Require a real resolved special hit, not queue presence or a label.
        impacts = [i for i, (prev, cur) in enumerate(zip(rows, rows[1:]), 1)
                   if cur['phase'] == 3 and cur['enemyHp'] < prev['enemyHp']
                   and cur['enemyStun'] > cur['t'] and cur['enemyStun'] > prev['enemyStun']
                   and cur['enemyX'] != prev['enemyX'] and cur['hits'] == prev['hits']
                   and any(f[0] == 'lib' for f in cur['effects'])
                   and any(f[0] == 'ability_result' and f[4] == 702 for f in cur['effects'])]
        require(bool(impacts), 'no resolved special hit with damage, stun and displacement')
    for i, (u, v) in enumerate(zip(a, b)):
        require(all(u[k] == v[k] for k in KEYS), f'mechanics mismatch at frame {i}')
    return {'frames': 113, 'final_hp': a[-1]['hp'], 'final_enemy_hp': a[-1]['enemyHp'], 'normal_hits': a[-1]['hits'], 'equal_fields': KEYS}


def generate(source):
    replacements = [
        ("[[740,'ally',1]]", "[[740,'ally',1],[740,'enemy',1],[800,'ally',1],[800,'enemy',1]]"),
        ("  const trace=[];", "  const folder=out+'/'+w+'-'+team;fs.mkdirSync(folder,{recursive:true});\n  const trace=[];"),
        ("if([1,53,77,78,80,86,92,93].includes(i))await page.screenshot({path:out+'/'+String(i).padStart(3,'0')+'.jpg', type:'jpeg',quality:90});", "await page.screenshot({path:folder+'/'+String(i).padStart(3,'0')+'.jpg',type:'jpeg',quality:90});"),
        ("fs.writeFileSync(out+'/clip.json',JSON.stringify(trace));", "fs.writeFileSync(folder+'/clip.json',JSON.stringify(trace));"),
    ]
    for old, new in replacements:
        require(source.count(old) == 1, 'unexpected fixture source: '+old)
        source = source.replace(old, new, 1)
    return source


def main():
    driver, old, new, out = map(lambda p: Path(p).resolve(), sys.argv[1:5])
    out.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp)/'combat.cjs'
        script.write_text(generate(driver.read_text()))
        subprocess.run(['node', '--check', str(script)], check=True)
        for label, html in [('before', old), ('after', new)]:
            subprocess.run(['node', str(script), str(html), str(out/label)], check=True, env={**os.environ, 'STN': '1'})
    results = []
    for width, team in CASES:
        pair = f'{width}-{team}'
        paths = [out/label/pair for label in ('before', 'after')]
        a, b = [json.loads((p/'clip.json').read_text()) for p in paths]
        for p in paths:
            require(all((p/f'{i:03}.jpg').is_file() for i in range(113)), 'missing screenshot')
        results.append({'width': width, 'team': team, **validate(a, b)})
    (out/'combat-matrix.json').write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
