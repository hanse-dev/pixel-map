#!/usr/bin/env python3
"""Turn the painted church spires of a view green: copper patina, as on the real towers.

  python3 scripts/spires.py VIEW [--preview OUT.png]

The model paints spires it has no reference for in brick. Here a spire is the part of a church's pixels (hit map)
that stands high above the ground (depth map) and narrows to a point; those pixels keep their lightness and get the
patina's hue. Churches and their spire share come from config/<city>.json → "spires". Writes cities/VIEW/map.png
(the old one as map-before-spires.png) and records the change in cities/VIEW/landmark-repaints.json.
"""
import argparse, colorsys, hashlib, json, shutil
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[1]
Image.MAX_IMAGE_PIXELS = None
PATINA = (0.41, 0.34)            # hue, saturation of weathered copper, as the painted roofs of the main map

ap = argparse.ArgumentParser(); ap.add_argument('view'); ap.add_argument('--preview', type=Path); ap.add_argument('--dry', action='store_true')
a = ap.parse_args()
bundle = ROOT / 'cities' / a.view
cfg = json.loads((ROOT / 'config' / f'{a.view}.json').read_text())
main = json.loads((ROOT / 'config' / f"{cfg.get('view_of') or a.view}.json").read_text())
spires = main.get('spires', [])
if not cfg.get('view_of') and 'spires_main' in cfg:            # the main map: only churches not repainted by hand
    spires = [x for x in spires if x['wikidata'] in cfg['spires_main']]
src = bundle / 'map.png'                                      # repainted landmarks stay; only brick-red spire pixels change
art = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
hm = np.asarray(Image.open(bundle / 'hitmap.png').convert('RGB')).astype(np.uint32)
ids = hm[..., 0] | (hm[..., 1] << 8) | (hm[..., 2] << 16)
depth = np.asarray(Image.open(bundle / 'depth.png').convert('L')).astype(np.float32) * .5     # metres above ground
buildings = json.loads((bundle / 'buildings.json').read_text())['buildings']
done = []
for s in spires:
    bid = [b['id'] for b in buildings if b.get('wikidata') == s['wikidata']]
    if not bid: continue
    mask = np.isin(ids, bid)
    if mask.sum() < 200: continue
    ys, xs = np.nonzero(mask); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    m, d = mask[y0:y1, x0:x1], depth[y0:y1, x0:x1]
    top = d[m].max()
    high = m & (d >= top * s.get('from', .55))                       # the upper part of the towers
    high = ndi.binary_dilation(high, iterations=2) & m              # outline pixels of the spire too
    px = art[y0:y1, x0:x1]
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in px[high]])
    brickish = (hsv[:, 0] < .12) | (hsv[:, 0] > .9)                 # only reddish pixels: windows, shadows and lights stay
    rgb = np.array([colorsys.hsv_to_rgb(PATINA[0], PATINA[1] * min(1, sv[1] * 2.2), min(1, sv[2] * 0.98)) for sv in hsv])
    out = px[high]; out[brickish] = rgb[brickish]; px[high] = out
    done.append({'name': s['name'], 'wikidata': s['wikidata'], 'pixels': int(brickish.sum()), 'from_height_m': round(float(top * s.get('from', .55)), 1)})
result = (np.clip(art, 0, 1) * 255 + .5).astype(np.uint8)
if a.preview:
    Image.fromarray(result).save(a.preview)
if not a.dry:
    if not (bundle / 'map-before-spires.png').exists(): shutil.copyfile(bundle / 'map.png', bundle / 'map-before-spires.png')
    Image.fromarray(result).save(bundle / 'map.png')
    manifest = json.loads((bundle / 'manifest.json').read_text()); old = manifest['files']['map.png']
    new = hashlib.sha256((bundle / 'map.png').read_bytes()).hexdigest()
    (bundle / 'manifest.json').write_text((bundle / 'manifest.json').read_text().replace(old, new))
    rec = bundle / 'landmark-repaints.json'
    r = json.loads(rec.read_text()) if rec.exists() else {'landmarks': []}
    r['spires'] = {'method': 'upper part of each church (depth ≥ share of its top) recoloured to copper patina, lightness kept', 'churches': done}
    rec.write_text(json.dumps(r, indent=1, ensure_ascii=False) + '\n')
print(json.dumps(done, ensure_ascii=False))
