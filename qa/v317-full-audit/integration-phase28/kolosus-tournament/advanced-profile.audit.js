// Injected into the isolated server engine closure. Validate raw records before
// the browser's normal profile migrations can silently repair their loadouts.
function qaProfile(raw, expected) {
  const saved = profile;
  const record = JSON.parse(raw);
  const deck = record.preparedDeckTypes;
  const fail = reason => { throw Error('invalid_combat_' + reason); };
  if (!Array.isArray(deck) || deck.length !== 12 || !afDeckCopiesValid(deck) ||
      deck.some(type => !PREP_HERO_TYPES.includes(type) || record.unlocked?.[type] !== true) ||
      JSON.stringify(deck) !== JSON.stringify(expected.deck)) fail('deck');

  const commander = record.af332?.heroes?.[expected.hero];
  if (!AF332_HEROES[expected.hero] || record.af332.sel !== expected.hero ||
      commander?.unlocked !== true || commander.lv !== expected.level ||
      !Number.isInteger(commander.lv) || commander.lv < 1 || commander.lv > AF332_MAX_LV ||
      !Array.isArray(commander.load) || commander.load.length !== 2 ||
      new Set(commander.load).size !== 2 ||
      !Array.isArray(expected.abilities) || expected.abilities.length !== 2 ||
      commander.load.some((id, i) => {
        const level = commander.spells?.[id];
        return !af332SpellOpen(expected.hero, id, commander.lv) || !Number.isInteger(level) ||
          level < 1 || level > AF332_SPELL_MAX ||
          expected.abilities[i]?.id !== id || expected.abilities[i]?.level !== level;
      })) fail('commander');

  const items = record.af332.items;
  if (!Array.isArray(items) || items.some(item => !item || typeof item.id !== 'string') ||
      new Set(items.map(item => item.id)).size !== items.length) fail('commander_gear');
  for (const [slot, id] of Object.entries(commander.gear || {})) {
    const item = items.find(value => value.id === id);
    if (!AF332_SLOTS.some(value => value.id === slot) || !item ||
        item.hero !== expected.hero || item.slot !== slot || !Object.hasOwn(AF332_RAR, item.rar) ||
        !Number.isInteger(item.lv) || item.lv < 1 || item.lv > 10) fail('commander_gear');
  }

  for (const type of new Set(deck)) {
    const level = record.heroLevels?.[type] ?? 1;
    const stage = record.afpMG?.pu?.[type] ?? 0;
    if (!Number.isInteger(level) || level < 1 || level > 30 ||
        !Number.isInteger(stage) || stage < 0 || stage > 5 || (level === 30 && stage)) fail('card_level');
    for (const [slot, id] of Object.entries(record.equippedByHero?.[type] || {})) {
      if (id == null) continue;
      if (!Object.hasOwn(GEAR_ITEMS, id) || GEAR_ITEMS[id].slot !== slot ||
          !record.equipmentOwned?.includes(id)) fail('card_gear');
    }
  }

  profile = record;
  try {
    const totals = af332Totals(expected.hero);
    const stats = Object.fromEntries([...new Set(deck)].map(type => [type, heroStats(type)]));
    const abilities = commander.load.map(id => {
      const level = commander.spells[id];
      const spell = af334Eff(AF332_SPELLS[id], level);
      return { id, level, cooldown: Math.round(spell.cd * (1 - totals.spellCd) * 10) / 10,
        multiplier: totals.spellMul * (1 + .08 * (level - 1)) };
    });
    return { deck, stats, totals, abilities };
  } finally {
    profile = saved;
  }
}

// QA-only enemy wiring for an advanced-profile battle probe. The ranked
// verifier still admits only approved starter records until full parity passes.
function qaApplyOpponentProfile(raw, expected) {
  if (!session || !af332B?.enemy || af327E.type !== expected.hero) throw Error('opponent_not_started');
  const projection = qaProfile(raw, expected);
  session.qaOpponent = projection;
  af332B.enemy = { ...projection.totals, portalHp: 0, portalHpPct: 0 };
  return projection;
}

function qaOpponentAction(type, payload) {
  const projection = session?.qaOpponent;
  if (!projection) throw Error('opponent_projection_required');
  if (type === 'castAbility') {
    const result = action(2, type, payload);
    const event = af327E.events.at(-1);
    return { result, spell: result.ok && { multiplier: event.mul, cooldown: af327E.abil[payload.slot].cd } };
  }
  if (type !== 'playCard' || !Object.hasOwn(projection.stats, payload.heroType)) throw Error('unsupported_profile_action');
  const earlier = new Set(units);
  const originalStats = af329Stats;
  const originalLevel = af329.lv;
  const originalAlly = af332B.ally;
  af329.lv = projection.stats[payload.heroType].level;
  af329Stats = card => projection.stats[card];
  try {
    const result = action(2, type, payload);
    const spawned = units.filter(unit => unit.team === 'enemy' && !earlier.has(unit));
    af332B.ally = af332B.enemy;
    for (const unit of spawned) {
      unit.team = 'ally';
      try { af332OnAllySpawn(unit); } finally { unit.team = 'enemy'; }
    }
    return { result, spawned: spawned.map(unit => ({
      level: unit.level, hp: unit.maxHp, atk: unit.atk, abilMul: unit.abilMul
    })) };
  } finally {
    af329Stats = originalStats;
    af329.lv = originalLevel;
    af332B.ally = originalAlly;
  }
}
