"""Compare the playable engine and capture actual sprite states in Chromium Canvas."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import sync_playwright

base, candidate, out = map(Path, sys.argv[1:])
out.mkdir(parents=True, exist_ok=True)
marker = b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
draw = b'  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);'
docs = {}
for name, file in [('base', base), ('candidate', candidate)]:
    html = file.read_bytes()
    assert html.count(marker) == html.count(draw) == 1
    docs['/' + name] = html.replace(marker, Path(__file__).with_name('battle.js').read_bytes() + marker).replace(
        draw, draw + b"\n  if(u.uid===701)window.a02Observed=sprite;")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in docs:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(docs[self.path])

    def log_message(self, *_):
        pass


server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}'
results = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    for name in ('base', 'candidate'):
        context = browser.new_context(viewport={'width': 740, 'height': 360})
        context.route('**/*', lambda r: r.continue_() if r.request.url.startswith(url) else r.abort())
        context.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url + '/' + name, timeout=90000)
        page.wait_for_function('window.afp309BootReady && window.a02Battle')
        page.locator('button[data-act=guest]').first.click()
        page.evaluate('a02Battle.start()')
        page.wait_for_function('a02Battle.ready()')
        for width in (740, 800):
            page.set_viewport_size({'width': width, 'height': 360})
            for team in ('ally', 'enemy'):
                for lane in range(3):
                    key = f'{width}-{team}-{lane}'
                    page.evaluate('([team,lane])=>a02Battle.setup(team,lane)', [team, lane])
                    if name == 'candidate':
                        page.wait_for_function("a02Battle.render()?.state === 'idle' && a02Battle.render()?.top > 0")
                    rows = []
                    seen = set()
                    while len(rows) < 400:
                        batch = page.evaluate('''([seen, limit]) => {
                          const rows = [];
                          for (let i = 0; i < limit; i++) {
                            const row = a02Battle.step();
                            rows.push(row);
                            const label = row.graves.length ? 'grave' : row.pose?.state;
                            const contact = !['attack_A', 'attack_B'].includes(label) || row.pose.frame === 6;
                            if (label && contact && !seen.includes(label)) return {rows, label};
                            if (row.graves.length) break;
                          }
                          return {rows};
                        }''', [list(seen), min(40, 400-len(rows))])
                        rows.extend(batch['rows'])
                        if label := batch.get('label'):
                            seen.add(label)
                            if lane == 1:
                                page.screenshot(path=out / f'{name}-{key}-{label}.png')
                        if rows[-1]['graves']:
                            break
                    assert not errors and all(r['error'] is None for r in rows), errors
                    results.setdefault(key, {})[name] = rows
                    print(name, key, sorted(seen), rows[-1]['hits'], flush=True)
        context.close()
    browser.close()
server.shutdown()
(out / 'result.json').write_text(json.dumps(results, separators=(',', ':')))
for key, pair in results.items():
    def gameplay(rows):
        return [{k: v for k, v in row.items() if k != 'pose'} for row in rows]
    assert gameplay(pair['base']) == gameplay(pair['candidate']), key
    rows = pair['candidate']
    assert rows[-1]['graves'] and any(r['root'] > r['t'] for r in rows), key
    strikes = [(r['hits'], r['pose']['state'], r['pose']['frame'])
               for prev, r in zip(rows, rows[1:]) if r['hits'] != prev['hits']]
    assert len(strikes) >= 4
    assert all(state == ('attack_A' if number % 2 else 'attack_B') and frame == 6
               for number, state, frame in strikes), (key, strikes)
print(sum(len(p['candidate']) for p in results.values()), 'paired engine steps')
