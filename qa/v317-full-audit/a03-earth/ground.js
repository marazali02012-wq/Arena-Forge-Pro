const afA03Tunnels = new WeakMap();
const afA03Arrivals = new WeakSet();
window.__AFPA03Arrived = u => afA03Arrivals.has(u?._af285C);

// The local receipt belongs to one cast. Mirrored legacy events have no owner
// and keep the same eased travel and lifetime from their existing payload.
AF285_VFX.tunnel_dirt = function(f, progress) {
  const bond = afA03Tunnels.get(f);
  if (bond && (bond.unit._af285C !== bond.cast || bond.cast.done ||
      bond.unit._af285S !== AF285_CAST || bond.unit.hp <= 0 ||
      bond.unit.lane !== f.lane || !units.includes(bond.unit) ||
      !af264Buried(bond.unit))) return;
  const x = bond ? bond.unit.x : f.x0 + (f.x1 - f.x0) * af285Ease(progress);
  if (!Number.isFinite(x)) return;
  afA03Ground(f.lane, x, progress, f.x1 >= f.x0 ? 1 : -1);
};
