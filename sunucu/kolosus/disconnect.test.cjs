const test = require('node:test');
const assert = require('node:assert/strict');
const {EventEmitter} = require('node:events');
const {createSession} = require('./session.cjs');

test('a failed transport cannot hide the verdict or duplicate settlement on rejoin', async () => {
  let commits = 0, winner;
  const session = createSession('m', {
    start() {}, viewFor: seat => ({seat}), verdict: () => winner && {winner}
  }, {commit() { commits++ }});
  function join(id) {
    const socket = Object.assign(new EventEmitter(), {
      readyState: 1,
      send(raw) { this.last = JSON.parse(raw) },
      terminate() { this.readyState = 3; this.emit('close') }
    });
    assert.ok(session.attach(id, socket).ok);
    socket.emit('message', JSON.stringify({type:'ready', matchId:'m'}));
    return socket;
  }
  const [first,...others] = ['a','b','c','d'].map(join);
  await session.idle();
  first.send = () => { throw Error('broken pipe') };
  winner = 'B';
  session.refresh();
  for (const peer of others) assert.equal(peer.last.result.winner, 'B');
  const replacement = join('a');
  first.emit('close');
  await session.idle();
  assert.equal(replacement.last.seat, 1);
  assert.equal(replacement.last.result.winner, 'B');
  assert.equal(replacement.last.roster.players[0].connected, true);
  assert.equal(commits, 1);
});
