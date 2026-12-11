#!/usr/bin/env python3
"""Run the pinned engine with an approved profile pair in isolated Chromium."""
import hashlib
import json
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
PIN = '80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d'
SEED = 42
MATCH = 'qa-headless-colossus'
SCRIPTED = [
    (100, 1, 'af37_cuce_savasci'), (100, 2, 'af37_kilicli_asker'),
    (200, 1, 'af37_dovus_ustasi'), (400, 1, 'afn_alize_bicakli'),
    (600, 1, 'af37_zehirci'), (800, 1, 'af37_isik_sifacisi'),
    (900, 1, 'mage'), (1000, 1, 'afn_donuk_mizrakci'),
    (1100, 1, 'af37_orman_okcu'), (1200, 1, 'af37_iskelet_savasci'),
    (1200, 1, 'af37_kilicli_asker'), (1400, 1, 'mage'),
]

ADVANCE = b""" function qaAdvance(frames){
  if(af316Raf)cancelAnimationFrame(af316Raf);
  window.requestAnimationFrame=()=>0;
  if(!session.qaTime){session.qaTime=1000;last=1000;lastPresentedFrame=0;}
  for(let i=0;i<frames&&!window.__AFPOnlineContext.final&&playing;i++){
   session.qaTime+=40;tick(session.qaTime);
  }
  const final=window.__AFPOnlineContext.final, boss=window.__AFPColossusState;
  return {elapsed,playing,score:boss.score,hp:boss.hp,pulse:boss.pulse,
   final:final&&{winnerSeat:final.winnerSeat,reason:final.resultReason,hash:final.finalStateHash}};
 }
"""


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def patch(html):
    before, after = json.loads(subprocess.check_output(
        ['node', '-e', "const fs=require('node:fs');const x=require('./bridge-input.audit.cjs').prepare(fs.readFileSync(process.argv[1]));process.stdout.write(JSON.stringify([x.original,x.candidate]));", str(html)],
        cwd=ROOT,
    ))
    source = html.read_bytes()
    assert sha(source) == PIN
    for old, new in (
        (before.encode(), after.encode()),
        (b":.7,deployMode:rear?'behind-enemy':'normal'});if(r.ok)session.accepted[seat]++;return r;",
         b":.7,deployMode:rear?'behind-enemy':'normal',peerLevel:session.qaOpponent?.stats[heroType]?.level});if(r.ok)session.accepted[seat]++;return r;"),
        (b' function snapshot(){if(!session)return null;',
         (ROOT / 'advanced-profile.audit.js').read_bytes() + ADVANCE + b' function snapshot(){if(!session)return null;'),
        (b'{start,action,snapshot,status}', b'{start,action,snapshot,status,qaAdvance,qaProfile,qaApplyOpponentProfile,qaOpponentAction}'),
    ):
        assert source.count(old) == 1
        source = source.replace(old, new, 1)
    return source


def advanced_fixture(raw):
    data = json.loads(raw)
    card = data['preparedDeckTypes'][0]
    data['heroLevels'][card] = 12
    data['equippedByHero'][card] = {'weapon': 'training_blade', 'armor': 'leather_vest'}
    data['preparedDeckTypes'][1:3] = reversed(data['preparedDeckTypes'][1:3])
    hero = data['af332']['sel']
    commander = data['af332']['heroes'][hero]
    commander['lv'] = 8
    commander['spells'][commander['load'][0]] = 5
    commander['gear']['head'] = 'qa-head'
    data['af332']['items'].append(dict(id='qa-head', hero=hero, slot='head', rar='rare', lv=3))
    return json.dumps(data)


def prepared(raw, claimed_winner):
    users = ['qa-ally', 'qa-enemy']
    players = [dict(seat=i+1, userId=user) for i, user in enumerate(users)]
    seq = [0, 0]
    actions = []
    for frame, seat, card in SCRIPTED:
        seq[seat-1] += 1
        actions.append(dict(seq=len(actions)+1, seat=seat, receivedAt=1000+frame*40, actionType='playCard',
                            payload=dict(heroType=card, lane=1 if seat == 1 else 2, x=.39,
                                         deployMode='normal', _net=dict(matchId=MATCH, userId=users[seat-1], seat=seat, seq=seq[seat-1]))))
    identity = dict(matchId=MATCH, tournamentId='qa-bracket', recordId='qa-record')
    journal = dict(header=dict(**identity, version=1, mode='colossus', seed=SEED, startAt=1000, players=players),
                   terminal=dict(endedAt=181040, kind='consensus', reason='objective', winnerSeat=claimed_winner),
                   actions=actions, issues=[], verified=False, scope='server_observed_peer_relay')
    profiles = dict(**identity, players=[dict(**p, source='server_progression_v1', revision=1, profile=raw,
                                              profileSha256=sha(raw.encode())) for p in players])
    jr, pr = json.dumps(journal), json.dumps(profiles)
    bundle = dict(journalRaw=jr, journalHash=sha(jr.encode()), profileRaw=pr, profileHash=sha(pr.encode()))
    return json.loads(subprocess.check_output(
        ['node', '-e', "const fs=require('node:fs');const p=require('./verifier-inputs.cjs');process.stdout.write(JSON.stringify(p.prepare(JSON.parse(fs.readFileSync(0,'utf8')),process.argv[1])));", MATCH],
        input=json.dumps(bundle).encode(), cwd=ROOT,
    ))


def open_game(browser, url, raw=None):
    context = browser.new_context(viewport={'width': 740, 'height': 360}, service_workers='block')
    context.route('**/*', lambda r: r.continue_() if r.request.url == url or r.request.url.startswith(('data:', 'blob:')) else r.abort())
    context.route_web_socket('**/*', lambda socket: socket.close())
    init = "localStorage.setItem('afpFtueOffV1','1');"
    if raw is not None:
        init += f"localStorage.setItem('arenaForgeProProfileV19',{json.dumps(raw)});"
    context.add_init_script(init)
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.goto(url, wait_until='load', timeout=60000)
    page.wait_for_function('window.afp309BootReady===true')
    guest = page.locator('button[data-act=guest]').first
    if guest.is_visible():
        guest.click()
    page.wait_for_function('window.AFPHomeV207.state().visible')
    return context, page, errors


def replay(browser, url, inputs, advanced=False):
    plan = inputs['plan']
    own, enemy = inputs['players']
    if not advanced and own['profileSha256'] != enemy['profileSha256']:
        raise ValueError('unsupported_independent_profile')
    context, page, errors = open_game(browser, url, own['raw'])
    try:
        page.evaluate('''({plan, own, enemy, ownRaw, enemyRaw, advanced})=>{
          AFPServerBattleEngine.qaProfile(ownRaw,own);
          AFPServerBattleEngine.qaProfile(enemyRaw,enemy);
          const current=AFPOnlineBattleInternal.commanderSnapshot();
          for(const field of ['hero','level','abilities','deck']){
            if(JSON.stringify(current[field])!==JSON.stringify(own[field]))throw Error('battle_profile_changed');
          }
          let rng=plan.seed;
          Math.random=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng/4294967296;};
          window.requestAnimationFrame=()=>0;
          AFPServerBattleEngine.start({modeId:'colossus',seed:plan.seed,matchId:plan.matchId,
            opponentCommander:{...enemy,netRev:75}});
          if(advanced)AFPServerBattleEngine.qaApplyOpponentProfile(enemyRaw,enemy);
        }''', {'plan': {'seed': plan['seed'], 'matchId': plan['matchId']}, 'own': own['commander'], 'enemy': enemy['commander'],
              'ownRaw': own['raw'], 'enemyRaw': enemy['raw'], 'advanced': advanced})
        value = page.evaluate('''({actions,observedDurationMs,advanced})=>{
          const api=AFPServerBattleEngine;
          let frame=0, i=0, state=api.qaAdvance(0), minHp=state.hp;
          const projected=[];
          const bound=Math.min(4600,Math.ceil(observedDurationMs/40));
          for(;frame<bound&&!state.final&&state.playing;frame++){
            for(;i<actions.length&&actions[i].at<=frame*40;i++){
              const a=actions[i];
              let r;
              if(advanced&&a.seat===2&&['playCard','castAbility'].includes(a.type)){
                const receipt=api.qaOpponentAction(a.type,a.payload);
                r=receipt.result;
                projected.push({seq:a.seq,spawned:receipt.spawned,spell:receipt.spell});
              }else r=api.action(a.seat,a.type,a.payload);
              if(!r?.ok) throw Error('journal_action_rejected:'+a.seq);
            }
            state=api.qaAdvance(1);
            minHp=Math.min(minHp,state.hp);
          }
          return {frame,consumed:i,minHp,projected,...state};
        }''', {**plan, 'advanced': advanced})
        assert not errors, errors
        if not value['final'] or value['consumed'] != len(plan['actions']):
            raise ValueError('incomplete_independent_terminal')
        return value
    finally:
        context.close()


def check_advanced_profile(page, starter):
    return page.evaluate('''raw=>{
      const inspect=AFPServerBattleEngine.qaProfile;
      const expect=p=>{
        const hero=p.af332.sel,c=p.af332.heroes[hero];
        return {hero,level:c.lv,abilities:c.load.map(id=>({id,level:c.spells[id]})),deck:p.preparedDeckTypes};
      };
      const run=p=>inspect(JSON.stringify(p),expect(p));
      const assert=(ok,detail)=>{if(!ok)throw Error('advanced_profile_mismatch:'+JSON.stringify(detail));};
      const base=JSON.parse(raw),type=base.preparedDeckTypes[0];
      const initial=run(base),advanced=structuredClone(base),c=advanced.af332.heroes[advanced.af332.sel];
      advanced.preparedDeckTypes.reverse();
      advanced.heroLevels[type]=12;
      c.lv=8;c.spells[c.load[0]]=5;
      const progressed=run(advanced);
      advanced.equippedByHero[type]={weapon:'training_blade',armor:'leather_vest'};
      advanced.af332.items.push({id:'qa-head',hero:advanced.af332.sel,slot:'head',rar:'rare',lv:3});
      c.gear.head='qa-head';
      const equipped=run(advanced);
      assert(equipped.deck.at(-1)===type&&equipped.stats[type].level===12);
      assert(progressed.stats[type].atk>initial.stats[type].atk);
      assert(equipped.stats[type].hp>progressed.stats[type].hp&&equipped.stats[type].atk>progressed.stats[type].atk);
      assert(equipped.totals.gear.spellPower>0&&equipped.abilities[0].multiplier>progressed.abilities[0].multiplier);
      assert(equipped.abilities[0].level===5&&Number.isFinite(equipped.abilities[0].cooldown));
      const mutations=[
        ['deck',p=>p.preparedDeckTypes.fill(type)],
        ['card_level',p=>p.heroLevels[type]=31],
        ['card_gear',p=>p.equipmentOwned=[]],
        ['commander_gear',p=>p.af332.items[0].hero='valen'],
        ['commander',p=>p.af332.heroes[p.af332.sel].load[0]='unknown_spell']
      ];
      for(const [reason,change] of mutations){
        const bad=structuredClone(advanced);change(bad);
        let error;try{run(bad);}catch(e){error=e.message;}
        assert(error==='invalid_combat_'+reason);
      }
      assert(JSON.stringify(run(base))===JSON.stringify(initial));
      // Put the audited minion into the opponent's opening hand and exercise
      // the existing deployment and cast functions in a real running battle.
      advanced.preparedDeckTypes.splice(advanced.preparedDeckTypes.indexOf(type),1);
      advanced.preparedDeckTypes.unshift(type);
      const opponent=expect(advanced),api=AFPServerBattleEngine;
      window.requestAnimationFrame=()=>0;
      api.start({modeId:'colossus',seed:42,matchId:'advanced-profile-probe',
        opponentCommander:{...opponent,netRev:75}});
      const projection=api.qaApplyOpponentProfile(JSON.stringify(advanced),opponent);
      api.qaAdvance(500);
      const deploy=api.qaOpponentAction('playCard',{heroType:type,lane:2,x:.61,deployMode:'normal'});
      assert(deploy.result.ok&&deploy.spawned.length>0&&deploy.spawned.every(unit=>unit.level===12),deploy);
      assert(deploy.spawned.reduce((hp,unit)=>hp+unit.hp,0)===projection.stats[type].hp,deploy);
      const cast=api.qaOpponentAction('castAbility',{slot:0,lane:1,x:.4});
      assert(cast.result.ok&&cast.spell.multiplier===projection.abilities[0].multiplier&&
        cast.spell.cooldown===projection.abilities[0].cooldown,cast);
      return {deployed:deploy.spawned.length,cast:cast.spell,card:type,baseLevel:initial.stats[type].level,advancedLevel:equipped.stats[type].level,
        gearedAttack:equipped.stats[type].atk,commanderGear:equipped.totals.gear.spellPower,
        ability:equipped.abilities[0],rejected:mutations.length};
    }''', starter)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--advanced-fixture':
        print(advanced_fixture(Path(sys.argv[2]).read_text()), end='')
        return
    raw = patch(Path(sys.argv[1]).resolve())
    worker = len(sys.argv) in (4, 5) and sys.argv[2] == '--worker'
    advanced = worker and len(sys.argv) == 5
    if not worker and len(sys.argv) != 2:
        raise ValueError('usage: HTML [--worker APPROVED_STARTER_SHA256 [APPROVED_OPPONENT_SHA256]]')
    if worker:
        inputs = json.load(sys.stdin)
        approved = [sys.argv[3], sys.argv[4] if advanced else sys.argv[3]]
        if len(inputs['players']) != 2 or any(
            len(digest) != 64 or profile['profileSha256'] != digest or sha(profile['raw'].encode()) != digest
            for profile, digest in zip(inputs['players'], approved)
        ):
            raise ValueError('unsupported_independent_profile')
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            if self.path != '/':
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server, sync_playwright() as playwright:
        Thread(target=server.serve_forever, daemon=True).start()
        url = f'http://127.0.0.1:{server.server_port}/'
        browser = playwright.chromium.launch(executable_path=os.environ.get('CHROMIUM', '/usr/bin/chromium'),
                                             args=['--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'],
                                             chromium_sandbox=worker)
        try:
            if worker:
                first = replay(browser, url, inputs, advanced)
                second = replay(browser, url, inputs, advanced)
                if first != second:
                    raise ValueError('independent_replay_diverged')
                print(json.dumps({'engineBuildSha256': PIN, **first}))
                return
            context, page, errors = open_game(browser, url)
            starter = page.evaluate('''()=>{const base=structuredClone(profile);
              base.preparedDeckTypes=AFPOnlineBattleInternal.commanderSnapshot().deck;
              return JSON.stringify(base);
            }''')
            assert not errors, errors
            progression = check_advanced_profile(page, starter)
            context.close()
            a = replay(browser, url, prepared(starter, 1))
            b = replay(browser, url, prepared(starter, 2))
            assert a == b, (a, b)
            assert a['score']['ally'] == 100 and a['minHp'] < 1000
            assert a['final']['winnerSeat'] == 1 and a['final']['reason'] == 'objective'
            print(json.dumps({'scope': 'isolated_equal_starter_full_engine', 'engineSha256': PIN,
                              'claimedWinnerIgnored': True, 'result': a,
                              'advancedProfileAudit': progression}, ensure_ascii=False))
        finally:
            browser.close()
            server.shutdown()


if __name__ == '__main__':
    main()
