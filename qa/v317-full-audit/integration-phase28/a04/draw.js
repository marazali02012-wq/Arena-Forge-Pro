const afA04Sheets = A04_SHEETS;
const afA04Images = {};
function afA04Preload() {
  for (const [state, sheet] of Object.entries(afA04Sheets)) {
    if (afA04Images[state]) continue;
    const image = new Image();
    image.decoding = 'async';
    image.src = sheet.src;
    afA04Images[state] = image;
  }
}

function afA04Draw(u, ctx, st, now, x, y, px, facing, alpha, moving, wind, recovery) {
  const age = now - (u._afA04ContactAt ?? -Infinity);
  const hurt = now - st.hurtAt;
  const special = window.__AF285Pose?.(u);
  const phase = special ? u._af285S : 0;
  const progress = phase ? Math.max(0, Math.min(1,
    (now - u._af285A) / Math.max(.01, u._af285B - u._af285A))) : 0;
  let state, frame;
  if (phase) {
    state = 'attack';
    // Lift the sword into guard, brace, then lower it without a melee swing.
    frame = phase === 1 ? Math.min(4, Math.floor(progress * 5)) :
      phase === 2 ? 4 : Math.max(0, 4 - Math.floor(progress * 5));
  } else if (age >= 0 && age < recovery) {
    state = 'attack';
    frame = 5 + Math.floor(4 * age / recovery);
  } else if (hurt >= 0 && hurt < .16) {
    state = 'hurt';
    frame = Math.floor(6 * hurt / .16);
  } else if (wind && !(u.stunUntil > now)) {
    state = 'attack';
    frame = Math.max(0, Math.min(4, Math.floor(5 * (now - u._af290WindAt) /
      (u._af290WindEnd - u._af290WindAt))));
  } else if (moving) {
    state = 'walk';
    frame = Math.floor(8 * st.walk);
  } else {
    state = 'idle';
    frame = Math.floor(6 * Math.max(0, now + (u.phase || 0) * .21)) % 6;
  }
  const image = afA04Images[state];
  if (!ready(image)) return null;
  const {cell: [w,h], cols, boxes} = afA04Sheets[state];
  const [left, top, right, sole] = boxes[frame];
  const scale = px / (boxes[0][3] - boxes[0][1]);
  ctx.save();
  ctx.globalAlpha *= alpha;
  ctx.translate(x, y);
  ctx.scale(-facing, 1);
  ctx.drawImage(image, frame % cols * w, Math.floor(frame / cols) * h, w, h,
    -w * scale / 2, -sole * scale, w * scale, h * scale);
  if (phase) {
    const strength = phase === 1 ? progress : phase === 2 ? 1 : 1 - progress;
    afA04Ward(ctx, px, strength);
  }
  ctx.restore();
  return {state, frame, top:(sole-top)*scale, muzzleX:x+facing*(w/2-left)*scale,
    muzzleY:y-(sole-top)*scale*.55};
}

// Amber kite shield projected in front of the two-handed sword.
// Local coordinates face left like the original atlas.
function afA04Ward(ctx, px, strength) {
  if (strength <= 0) return;
  ctx.translate(-px * .30, -px * .49);
  ctx.scale(px * (.64 + .36 * strength), px);
  ctx.globalAlpha *= strength;
  const fill = ctx.createLinearGradient(-.25, -.25, .10, .24);
  fill.addColorStop(0, 'rgba(255,238,163,.94)');
  fill.addColorStop(.32, 'rgba(242,174,52,.78)');
  fill.addColorStop(.62, 'rgba(138,69,22,.82)');
  fill.addColorStop(1, 'rgba(255,191,63,.70)');
  ctx.beginPath();
  ctx.moveTo(-.08,-.35);
  ctx.quadraticCurveTo(-.17,-.27,-.27,-.24);
  ctx.quadraticCurveTo(-.30,.07,-.09,.32);
  ctx.quadraticCurveTo(.09,.15,.10,-.22);
  ctx.quadraticCurveTo(.01,-.25,-.08,-.35);
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
  ctx.lineJoin = 'round';
  ctx.lineWidth = .023;
  ctx.strokeStyle = '#814617';
  ctx.stroke();
  ctx.lineWidth = .012;
  ctx.strokeStyle = '#ffe4a1';
  ctx.stroke();
  // Forked antlers echo the knight's helm around the central amber gem.
  ctx.beginPath();
  for (const side of [-1,1]) {
    const cx = -.09;
    ctx.moveTo(cx,-.015);
    ctx.quadraticCurveTo(cx + side*.11,-.08,cx + side*.095,-.20);
    ctx.moveTo(cx + side*.084,-.10);
    ctx.lineTo(cx + side*.14,-.15);
  }
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(-.09,-.068);
  ctx.lineTo(-.045,.005);
  ctx.lineTo(-.09,.13);
  ctx.lineTo(-.135,.005);
  ctx.closePath();
  ctx.fillStyle = '#743e23';
  ctx.fill();
  ctx.stroke();
}
