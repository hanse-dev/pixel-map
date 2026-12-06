'use strict';
// Viewing direction: the same city painted from other sides (DATA.views). Switching keeps the spot in the middle of
// the screen: its map pixel goes back to UTM through this view's camera and forward through the other one's.
// A compass beside the overview map shows where north lies on screen and which way the map looks; the directions
// that have a painted view can be clicked. Uses viewer globals: DATA, x, y, s, vw, vh, setPose.
(() => {
  const NAMES = ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'];
  const SHORT = ['N', 'NO', 'O', 'SO', 'S', 'SW', 'W', 'NW'];
  const views = DATA.views || [], button = document.getElementById('view-dir'), box = document.getElementById('compass');
  const bearing = views.length ? (views.find(v => v.id === DATA.city_id) || {}).bearing : DATA.camera && DATA.camera.bearing_deg;
  if (bearing == null) return;
  const sector = b => Math.round(((b % 360) + 360) % 360 / 45) % 8;       // the top of the picture lies in this direction
  const here = views.find(v => v.id === DATA.city_id), k = views.indexOf(here);

  const toGround = (m, u, v, h) => {                       // pixel (u, v) at height h -> easting, northing
    const [[a, b, c, d], [e, f, g, l]] = m, det = a * f - b * e, U = u - d - c * h, V = v - l - g * h;
    return [(U * f - b * V) / det, (a * V - e * U) / det];
  };
  const toPixel = (m, east, north, h) => [m[0][0] * east + m[0][1] * north + m[0][2] * h + m[0][3], m[1][0] * east + m[1][1] * north + m[1][2] * h + m[1][3]];
  function go(target) {
    if (!here || !target || target === here) return;
    const u = (vw / 2 - x) / s, v = (vh / 2 - y) / s, [east, north] = toGround(here.matrix, u, v, here.z0);
    const [nu, nv] = toPixel(target.matrix, east, north, target.z0);
    location.href = `${target.href}#blick=${Math.round(nu)},${Math.round(nv)},${s.toFixed(3)}`;
  }

  // compass: letters sit where their direction lies on screen (up = the camera's bearing)
  const NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg'), el = (n, a, p = svg) => {
    const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e };
  svg.setAttribute('viewBox', '-42 -42 84 84'); svg.setAttribute('role', 'group');
  svg.setAttribute('aria-label', `Kompass: die Karte schaut nach ${NAMES[sector(bearing)]}`);
  el('circle', { r: 41, class: 'ring' });
  const needle = el('g', { transform: `rotate(${-bearing})` });            // north on screen
  el('path', { d: 'M0,-22 L5,0 L-5,0 Z', class: 'needle' }, needle); el('path', { d: 'M0,22 L5,0 L-5,0 Z', class: 'tail' }, needle);
  const bySector = new Map(views.map(v => [sector(v.bearing), v]));
  for (let i = 0; i < 8; i++) {
    const a = (i * 45 - bearing) * Math.PI / 180, r = 31, view = bySector.get(i), now = i === sector(bearing);
    const g = el('g', { class: `dir${view ? ' has' : ''}${now ? ' now' : ''}${view && view.whole ? ' whole' : ''}`, transform: `translate(${(Math.sin(a) * r).toFixed(1)},${(-Math.cos(a) * r).toFixed(1)})` });
    el('circle', { r: 8.5 }, g); el('text', {}, g).textContent = SHORT[i];
    if (view && !now) {
      g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', `Zur Ansicht: ${view.label}`);
      const title = el('title', {}, g); title.textContent = `${view.label} – ${view.whole ? 'ganze Karte' : 'nur Altstadt'}`;
      g.addEventListener('click', () => go(view));
      g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(view) } });
    }
  }
  const label = document.createElement('span');
  const scope = here ? (here.whole ? 'ganze Karte' : 'nur Altstadt') : '';
  label.textContent = `Blick nach ${NAMES[sector(bearing)]}${scope ? ' · ' + scope : ''}`;
  label.title = 'Die ganze Karte gibt es mit Blick nach ' + views.filter(v => v.whole).map(v => NAMES[sector(v.bearing)]).join(' und ') + ' (gelber Ring); die anderen Richtungen zeigen die Altstadt.';
  box.replaceChildren(svg, label); box.hidden = false;
  const place = () => { const mini = document.getElementById('mini'); box.style.right = mini && mini.getBoundingClientRect().width > 0 ? '' : '12px' };   // no overview map (phones): to the edge
  place(); addEventListener('resize', place);

  if (views.length < 2 || !button || !here) return;
  const next = views[(k + 1) % views.length];
  button.hidden = false;
  document.getElementById('view-dir-name').textContent = `${here.label} · V`;
  button.setAttribute('aria-label', `Blickrichtung wechseln: jetzt ${here.label}, weiter zu ${next.label}`);
  button.onclick = () => go(next);
  addEventListener('keydown', e => { if ((e.key === 'v' || e.key === 'V') && !e.target.closest('input,textarea,select')) go(next) });
  const m = /#blick=(\d+),(\d+),([\d.]+)/.exec(location.hash);   // arriving from another direction
  if (m && here && !here.whole) setTimeout(() => {          // arriving in an Altstadt view: say so once
    const pill = document.getElementById('pill'); if (!pill) return;
    pill.textContent = 'Diese Richtung zeigt nur die Altstadt. Die ganze Karte gibt es nach ' + views.filter(v => v.whole).map(v => NAMES[sector(v.bearing)]).join(' und ') + '.';
    pill.classList.add('visible'); setTimeout(() => pill.classList.remove('visible'), 4500) }, 900);
  if (m) setTimeout(() => { const zs = +m[3]; setPose({ s: zs, x: vw / 2 - +m[1] * zs, y: vh / 2 - +m[2] * zs });
    try { history.replaceState(null, '', location.pathname + location.search) } catch {} }, 650);
})();
