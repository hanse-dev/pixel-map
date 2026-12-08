#!/usr/bin/env python3
"""Paint the walls of plastered buildings in plaster colour: the model paints almost every house in red brick.

  python3 scripts/plaster.py VIEW [--preview OUT.png] [--dry] [--only Q…]

A wall is where the height above ground (depth map) rises by about one step per pixel going up the picture – a
vertical surface in this camera; roofs rise slower, the ground not at all. Of a building's wall pixels (hit map) only
the brick-red ones change: windows, doors, shadows and plants keep their colour. The new colour keeps each pixel's
lightness pattern, so the painted window rows and edges stay. Buildings and colours: config/<city>.json → "plaster" (method "recolour"; narrow
houses whose painted façade does not line up with the geometry are "repaint": done on the GPU from a description).
Writes cities/VIEW/map.png and records the change in cities/VIEW/landmark-repaints.json.
"""
import argparse, colorsys, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[1]
Image.MAX_IMAGE_PIXELS = None
COLOURS = {'white': (0.10, 0.16, 0.72), 'cream': (0.11, 0.30, 0.68), 'ochre': (0.11, 0.48, 0.60)}   # hue, saturation, mean lightness

ap = argparse.ArgumentParser(); ap.add_argument('view'); ap.add_argument('--preview', type=Path); ap.add_argument('--dry', action='store_true')
ap.add_argument('--only', nargs='*')
a = ap.parse_args()
bundle = ROOT / 'cities' / a.view
cfg = json.loads((ROOT / 'config' / f'{a.view}.json').read_text())
main = json.loads((ROOT / 'config' / f"{cfg.get('view_of') or a.view}.json").read_text())
groups = {o: g['wikidata'] for g in main.get('groups', []) for o in g['osm']}
art = np.asarray(Image.open(bundle / 'map.png').convert('RGB')).astype(np.float32) / 255
hm = np.asarray(Image.open(bundle / 'hitmap.png').convert('RGB')).astype(np.uint32)
ids = hm[..., 0] | (hm[..., 1] << 8) | (hm[..., 2] << 16)
depth = np.asarray(Image.open(bundle / 'depth.png').convert('L')).astype(np.float32)   # half metres above ground
buildings = json.loads((bundle / 'buildings.json').read_text())['buildings']
done = []
for p in main.get('plaster', []):
    if a.only and p['wikidata'] not in a.only or p.get('method', 'recolour') != 'recolour': continue
    bid = [b['id'] for b in buildings if b.get('wikidata') == p['wikidata'] or groups.get(b['osm']) == p['wikidata']]
    if not bid: continue
    mask = np.isin(ids, bid)
    if mask.sum() < 80: continue
    ys, xs = np.nonzero(mask); y0, y1, x0, x1 = max(ys.min() - 4, 0), ys.max() + 5, max(xs.min() - 4, 0), xs.max() + 5
    m, d = mask[y0:y1, x0:x1], depth[y0:y1, x0:x1]
    rise = np.zeros_like(d); rise[:-3] = (d[:-3] - d[3:]) / 3                      # height gained per pixel going up
    rise = ndi.median_filter(rise, size=3)
    wall = m & (rise > .8) & (d > 2)
    wall = ndi.binary_opening(ndi.binary_erosion(m, iterations=2) & wall | (wall & ~ndi.binary_erosion(m, iterations=2) & (rise > 1.2)), iterations=1)
    lab, n = ndi.label(wall); size = ndi.sum(wall, lab, range(1, n + 1))
    wall = np.isin(lab, 1 + np.nonzero(size >= 40)[0])                              # whole façades, no specks on roofs
    px = art[y0:y1, x0:x1]
    hls = np.array([colorsys.rgb_to_hls(*c) for c in px[wall]]) if wall.any() else np.zeros((0, 3))
    brick = ((hls[:, 0] < .1) | (hls[:, 0] > .95)) & (hls[:, 2] > .25) & (hls[:, 1] > .22)   # red/orange, not dark windows
    h, s, L = COLOURS[p.get('colour', 'cream')]
    lum = hls[:, 1]; mean = lum[brick].mean() if brick.any() else .5
    if brick.sum() < 120 or brick.sum() < .55 * len(brick):                        # façade hardly visible or not brick-painted here
        continue
    newl = np.clip(L + (lum - mean) * 1.0, .2, .9)                                # same light and dark pattern, lighter
    rgb = np.array([colorsys.hls_to_rgb(h, l, s) for l in newl]) if len(newl) else np.zeros((0, 3))
    out = px[wall]; out[brick] = rgb[brick]; px[wall] = out
    done.append({'name': p['name'], 'wikidata': p['wikidata'], 'colour': p.get('colour', 'cream'), 'pixels': int(brick.sum())})
result = (np.clip(art, 0, 1) * 255 + .5).astype(np.uint8)
if a.preview:
    Image.fromarray(result).save(a.preview)
if not a.dry:
    Image.fromarray(result).save(bundle / 'map.png')
    manifest = json.loads((bundle / 'manifest.json').read_text()); old = manifest['files']['map.png']
    new = hashlib.sha256((bundle / 'map.png').read_bytes()).hexdigest()
    (bundle / 'manifest.json').write_text((bundle / 'manifest.json').read_text().replace(old, new))
    rec = bundle / 'landmark-repaints.json'
    r = json.loads(rec.read_text()) if rec.exists() else {'landmarks': []}
    r.setdefault('plaster', []).extend(done)
    r['plaster_method'] = 'walls (height rises ~1 step per pixel upward) of plastered buildings: brick-red pixels to plaster colour, lightness pattern kept'
    rec.write_text(json.dumps(r, indent=1, ensure_ascii=False) + '\n')
print(json.dumps(done, ensure_ascii=False))
