// A02 sprite-only route. The original atlas remains the cold-load and death fallback.
const afA02Atlas = __A02_ATLAS_PAYLOAD__;
let afA02Image;

function afA02Draw(ctx, u, motion, now, x, y, px, facing, alpha,
                   state, frame, moving, wind, age, recovery) {
  if (!afA02Image) {
    afA02Image = new Image();
    afA02Image.decoding = 'async';
    afA02Image.src = afA02Atlas.src;
  }
  if (!ready(afA02Image)) return null;

  const {cell, base, height, states} = afA02Atlas;
  const scale = px * (55 / 55.5) / height;
  const delta = (x - motion.a02X) * facing;
  if (moving && motion.a02Facing === facing && delta > 0 && delta < px) {
    motion.a02Gait = ((motion.a02Gait || 0) + delta / (px * .46)) % 1;
  }
  motion.a02X = x;
  motion.a02Facing = facing;
  const phase = u._af285S | 0;
  if (phase >= 1 && phase <= 3 && u._af285B > u._af285A) {
    state = 'skill';
    const progress = Math.max(0, Math.min(.999, (now - u._af285A) / (u._af285B - u._af285A)));
    // Body windup and recovery only. Live root effects supply the ground impact.
    const phases = [[0, 1, 2, 3, 4, 5], [6], [10, 11]];
    const frames = phases[phase - 1];
    frame = frames[Math.floor(progress * frames.length)];
  } else if (state === 'attack') {
    const released = age >= 0 && age < recovery;
    const hitNumber = (u._afHits || 0) + (released ? 0 : 1);
    state = hitNumber % 2 ? 'attack_A' : 'attack_B';
    if (released) {
      const contact = 6;
      frame = contact + Math.min(11 - contact, Math.floor(age / recovery * (12 - contact)));
    } else if (wind) {
      frame = Math.min(5, Math.max(0, Math.floor(6 * (now - u._af290WindAt) /
        (u._af290WindEnd - u._af290WindAt))));
    }
  } else if (now - motion.hurtAt < .16 && !moving) {
    state = 'hurt';
    frame = Math.min(7, Math.floor(Math.max(0, now - motion.hurtAt) * 50));
  } else if (state === 'walk') {
    frame = Math.floor((motion.a02Gait || 0) * 8);
  }
  const [first, tops] = states[state];
  const index = first + frame;
  ctx.save();
  ctx.globalAlpha *= alpha;
  ctx.translate(x, y);
  ctx.scale(-facing, 1);
  ctx.drawImage(afA02Image, (index % 8) * cell, Math.floor(index / 8) * cell,
    cell, cell, -cell * scale / 2, -base * scale, cell * scale, cell * scale);
  ctx.restore();
  return {top: tops[frame] * scale, muzzleX: x + facing * px * .414,
    muzzleY: y - px * .577, state, frame};
}
