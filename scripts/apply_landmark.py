#!/usr/bin/env python3
"""Blend a chosen landmark try into a view's map and record it.

  python3 scripts/apply_landmark.py VIEW TRY_DIR RUN   e.g. luebeck-nord …/lmviews/luebeck-nord-Q695065 zoom2-0

Uses isometric-cities' landmark_blend.py (mask from the view's hit map, soft edge, spires may rise above the mask),
updates the manifest hash and appends to cities/VIEW/landmark-repaints.json. Tiles are made afterwards.
"""
import hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
view, folder, run = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
bundle = ROOT / 'cities' / view; m = bundle / 'map.png'
old = hashlib.sha256(m.read_bytes()).hexdigest()
import shutil; shutil.copyfile(m, bundle / 'map-before-last-landmark.png')       # one step back, if the blend looks wrong in place
IC = Path.home() / 'MyStuff/repos/pixel-map-projekt/isometric-cities'
subprocess.run([str(IC / '.venv/bin/python'), str(IC / 'outputs/recipes/landmark_blend.py'), str(m), str(folder), run, str(m)], check=True)
new = hashlib.sha256(m.read_bytes()).hexdigest()
(bundle / 'manifest.json').write_text((bundle / 'manifest.json').read_text().replace(old, new))
rec = bundle / 'landmark-repaints.json'
r = json.loads(rec.read_text()) if rec.exists() else {'landmarks': []}
info = json.loads((folder / 'inputs.json').read_text())
r.setdefault('landmarks', []).append({'wikidata': info['name'], 'try': run, 'note': 'repainted from geometry and a description of the building',
    'raw_sha256': hashlib.sha256((folder / run / 'art/raw.png').read_bytes()).hexdigest()})
rec.write_text(json.dumps(r, indent=1, ensure_ascii=False) + '\n')
print({'view': view, 'landmark': info['name'], 'try': run})
