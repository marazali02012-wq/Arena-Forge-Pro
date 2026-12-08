import { createHash } from 'node:crypto';
import { writeFile } from 'node:fs/promises';

const [port, output] = process.argv.slice(2);
if (!/^\d+$/.test(port) || !output) throw Error('local debug port and result filename required');
const url = `http://127.0.0.1:${port}/json/list`;
const guestIdPattern = /^AFP-[A-Z0-9]{8}$/;
const expression = `(() => {
  const raw = localStorage.getItem('arenaForgeProProfileV19');
  if (!raw) return {state:'no-save'};
  const p = JSON.parse(raw);
  const id = p?.af328?.id;
  if (typeof id !== 'string') return {state:'no-id'};
  if (!${guestIdPattern}.test(id)) return {state:'id-format'};
  const fields = ['level','xp','credits','wins','battles'];
  return {state:'ready', id, values: Object.fromEntries(fields.map(k => [k, p[k]!=null && Number.isFinite(+p[k]) ? +p[k] : null]))};
})()`;

async function inspect(wsURL) {
  if (new URL(wsURL).hostname !== '127.0.0.1') throw Error('non-local WebView debugger');
  const ws = new WebSocket(wsURL);
  try {
    return await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(Error('guest snapshot timed out')), 4500);
      const done = (err, value) => {
        clearTimeout(timer);
        if (err) reject(err); else resolve(value);
      };
      ws.addEventListener('error', () => done(Error('guest debugger connection failed')), {once:true});
      ws.addEventListener('open', () => ws.send(JSON.stringify({id:1,method:'Runtime.evaluate',params:{expression,returnByValue:true}})), {once:true});
      ws.addEventListener('message', e => {
        const m = JSON.parse(e.data);
        if (m.id !== 1) return;
        if (m.error || m.result.exceptionDetails) done(Error('guest snapshot unavailable'));
        else done(null, m.result.result.value);
      });
    });
  } finally { ws.close(); }
}

for (let n=0, verified=false; !verified && n<12; n++) {
  try {
    const response = await fetch(url, {signal: AbortSignal.timeout(2000)});
    if (!response.ok) throw Error('guest debug endpoint not ready');
    const pages = await response.json();
    const page = pages.find(x => x.type === 'page' && x.url.endsWith('/assets/www/index.html'));
    if (!page?.webSocketDebuggerUrl) throw Error('game WebView not found');
    const p = await inspect(page.webSocketDebuggerUrl);
    if (p?.state!=='ready' || !guestIdPattern.test(p.id)) throw Error('guest snapshot rejected: '+(p?.state||'no-value'));
    if (['level','xp','credits'].some(k=>p.values[k]===null)) throw Error('saved counters incomplete');
    const identitySHA256 = createHash('sha256').update(p.id).digest('hex');
    await writeFile(output, JSON.stringify({identitySHA256, ...p.values}, null, 2) + '\n');
    verified=true;
  } catch (e) {
    if (n === 11) throw e;
    await new Promise(r => setTimeout(r,800));
  }
}


