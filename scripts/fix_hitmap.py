#!/usr/bin/env python3
"""Apply config/<city>.hitmap-fixes.json to the bundle's hit map, remake its tiles and record the new hash.

  python3 scripts/fix_hitmap.py luebeck

Each fix gives the pixels inside a box that belong to one of the listed ids (0 = no building) to another building.
Writes cities/<city>/hitmap.png and hitmap_files/ (256 px tiles, 1 px overlap, nearest), updates manifest.json.
Running it again changes nothing. The map version (config/<city>.tiles.json) follows the hit map's hash.
"""
import hashlib, json, math, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
Image.MAX_IMAGE_PIXELS = None
city = sys.argv[1]
bundle = ROOT / 'cities' / city
fixes = json.loads((ROOT / 'config' / f'{city}.hitmap-fixes.json').read_text())['fixes']
rgb = np.asarray(Image.open(bundle / 'hitmap.png').convert('RGB')).copy()
ids = rgb[..., 0].astype(np.uint32) | (rgb[..., 1].astype(np.uint32) << 8) | (rgb[..., 2].astype(np.uint32) << 16)
changed = 0
for f in fixes:
    x0, y0, x1, y1 = f['box']
    box = ids[y0:y1, x0:x1]
    pick = np.isin(box, f['from']) & (box != f['building'])
    box[pick] = f['building']; changed += int(pick.sum())
rgb = np.stack([ids & 255, (ids >> 8) & 255, (ids >> 16) & 255], -1).astype(np.uint8)
Image.fromarray(rgb).save(bundle / 'hitmap.png', optimize=True)
image = Image.fromarray(rgb)
spec = json.loads((bundle / 'manifest.json').read_text())
tile, pad = spec['tiles']['hitmap']['tile_size'], spec['tiles']['hitmap']['overlap']
top = math.ceil(math.log2(max(image.size)))
count = 0
for level in range(top, -1, -1):
    d = 2 ** (top - level); size = (math.ceil(image.width / d), math.ceil(image.height / d))
    reduced = image if d == 1 else image.resize(size, Image.Resampling.NEAREST)
    (bundle / 'hitmap_files' / str(level)).mkdir(parents=True, exist_ok=True)
    for r in range(math.ceil(size[1] / tile)):
        for c in range(math.ceil(size[0] / tile)):
            reduced.crop((max(0, c * tile - pad), max(0, r * tile - pad), min(size[0], (c + 1) * tile + pad), min(size[1], (r + 1) * tile + pad))
                         ).save(bundle / 'hitmap_files' / str(level) / f'{c}_{r}.png', optimize=True); count += 1
digest = hashlib.sha256((bundle / 'hitmap.png').read_bytes()).hexdigest()
spec['tiles']['hitmap']['image_sha256'] = digest; spec['files']['hitmap.png'] = digest
(bundle / 'manifest.json').write_text(json.dumps(spec, indent=2) + '\n')
print({'pixels_changed': changed, 'tiles': count, 'hitmap_sha256': digest[:12]})
