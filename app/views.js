'use strict';
// Viewing direction: the same city painted from another side (DATA.views). Switching keeps the spot in the middle of
// the screen: its map pixel goes back to UTM through this view's camera and forward through the other one's.
// Uses viewer globals: DATA, x, y, s, vw, vh, setPose, draw.
(() => {
  const views = DATA.views || [], button = document.getElementById('view-dir');
  if (views.length < 2 || !button) return;
  const k = views.findIndex(v => v.id === DATA.city_id), here = views[k], next = views[(k + 1) % views.length];
  button.hidden = false;
  document.getElementById('view-dir-name').textContent = `${here.label} · V`;
  button.setAttribute('aria-label', `Blickrichtung wechseln: jetzt ${here.label}, weiter zu ${next.label}`);
  const toGround = (m, u, v, h) => {                       // pixel (u, v) at height h -> easting, northing
    const [[a, b, c, d], [e, f, g, l]] = m, det = a * f - b * e, U = u - d - c * h, V = v - l - g * h;
    return [(U * f - b * V) / det, (a * V - e * U) / det];
  };
  const toPixel = (m, east, north, h) => [m[0][0] * east + m[0][1] * north + m[0][2] * h + m[0][3], m[1][0] * east + m[1][1] * north + m[1][2] * h + m[1][3]];
  function go() {
    const u = (vw / 2 - x) / s, v = (vh / 2 - y) / s, [east, north] = toGround(here.matrix, u, v, here.z0);
    const [nu, nv] = toPixel(next.matrix, east, north, next.z0);
    location.href = `${next.href}#blick=${Math.round(nu)},${Math.round(nv)},${s.toFixed(3)}`;
  }
  button.onclick = go;
  addEventListener('keydown', e => { if ((e.key === 'v' || e.key === 'V') && !e.target.closest('input,textarea,select')) go() });
  const m = /#blick=(\d+),(\d+),([\d.]+)/.exec(location.hash);   // arriving from another direction
  if (m) setTimeout(() => { const zs = +m[3]; setPose({ s: zs, x: vw / 2 - +m[1] * zs, y: vh / 2 - +m[2] * zs });
    try { history.replaceState(null, '', location.pathname + location.search) } catch {} }, 650);
})();
