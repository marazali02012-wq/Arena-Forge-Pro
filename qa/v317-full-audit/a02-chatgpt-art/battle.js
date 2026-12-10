window.a02Battle = (() => {
  const id = 'afn_kok_titani';
  const stop = () => { if (af316Raf) cancelAnimationFrame(af316Raf); };
  let titan, enemy;
  function unit(heroType, team, lane, x, uid) {
    const s = heroStats(heroType);
    return {heroType, team, lane, x, uid, hp: 3000, maxHp: 3000, atk: s.atk,
      level: s.level, attackPeriod: s.period, cd: 0, isRoster: true,
      speed: 0, power: s.power, mass: s.mass, dots: {}, spawnedAt: -20,
      showLabelUntil: 0, facingDir: team === 'ally' ? 1 : -1, _af285R: 9999};
  }
  return {
    start() {
      window.__AFPOnlineContext = null;
      window.__AFPQueueFallbackBypass = window.__afVsPass = true;
      try { startGame('arena'); }
      finally { window.__AFPQueueFallbackBypass = window.__afVsPass = false; }
      stop();
      window.__AF321_FORCE_2D = true;
      af321Mode = '2d';
    },
    ready() {
      draw(0);
      return window.__AFPBattleSceneArtReady && !!af285FxImg('fx_vines12');
    },
    setup(team, lane) {
      stop();
      elapsed = 10;
      last = lastPresentedFrame = performance.now();
      af285ResetBattleEffects();
      fallenUnits = []; shots = []; af323Shots = []; af323Resolved = []; combatTexts = [];
      AFX.clear();
      // Match commander passives between the two independently opened clients.
      if (af332B?.ally && af332B?.enemy) af332B.ally.hero = af332B.enemy.hero = 'valen';
      af330State = 0x316;
      let seed = 813;
      Math.random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
      const dir = team === 'ally' ? 1 : -1;
      titan = unit(id, team, lane, .5 - dir * .16, 701);
      enemy = unit('af37_kilicli_asker', team === 'ally' ? 'enemy' : 'ally', lane, .5, 702);
      enemy.speed = -.035 * dir; titan.speed = .074 * dir; titan._af285R = 10.55;
      units = [titan, enemy];
      draw(0);
    },
    step() {
      if ((titan._afHits || 0) >= 5 && titan.hp > 0 && elapsed - titan._afHitAt > .35) {
        // Put the existing opponent in real attack range for the lethal strike.
        enemy.x = titan.x + titan.facingDir * .035;
        titan.hp = 1;
        af323ApplyHit(enemy, titan, enemy.atk);
      }
      enemyClock = eventClock = enemyEnergy = enemyGoldClock = 0;
      tick(last + 40);
      stop();
      return {
        t: elapsed, x: titan.x, ex: enemy.x, hp: titan.hp, ehp: enemy.hp,
        hits: titan._afHits || 0, cd: titan.cd, period: titan.attackPeriod, atk: titan.atk,
        root: enemy._af264RootUntil || 0, phase: titan._af285S || 0,
        graves: fallenUnits.map(f => [f.heroType, f.life, f.x, f.lane]),
        error: window.__afLastDrawError || null, pose: window.a02Observed || null,
      };
    },
    render() { draw(0); return window.a02Observed || null; }
  };
})();
