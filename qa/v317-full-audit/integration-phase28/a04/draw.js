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
  let state, frame;
  if (age >= 0 && age < recovery) {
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
  ctx.restore();
  return {state, frame, top:(sole-top)*scale, muzzleX:x+facing*(w/2-left)*scale,
    muzzleY:y-(sole-top)*scale*.55};
}
