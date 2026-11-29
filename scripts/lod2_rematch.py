#!/usr/bin/env python3
"""Match the buildings of a published 3D model (scripts/lod2_gltf.py) to the pixel map again, with the rule
lod2_gltf.py uses now, and write only the differences. app/3d.html applies them, so the model on R2 stays as it is.

  python3 scripts/lod2_rematch.py MODEL.glb MODEL.json BUNDLE OSM.json OUT.json

OSM.json: Overpass output with geometry (`out geom`) for the model area, as for lod2_gltf.py.
OUT.json: {"source": ..., "ids": {"<LoD2 gml id>": <map building id or 0>}}.
"""
import json, sys
from pathlib import Path
import numpy as np, trimesh
from shapely.geometry import MultiPoint, Polygon
from shapely.strtree import STRtree
from pyproj import Transformer

sys.path.insert(0, str(Path(__file__).parent))
from lod2_match import best_match, priority, landmarks_of

glb, model_json, bundle, osm_path, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
meta = json.load(open(model_json)); ox, oy = meta['origin_utm']
mesh = trimesh.load(glb, force='mesh', process=False)
east, north = mesh.vertices[:, 0] + ox, -mesh.vertices[:, 2] + oy        # model axes: x east, y up, z south

recs = {b['osm']: b for b in json.loads((bundle / 'buildings.json').read_text())['buildings']}
curated = landmarks_of(Path(__file__).resolve().parents[1], bundle.name)
to_utm = Transformer.from_crs(4326, 25832, always_xy=True)
polys, ids, named = [], [], []
for e in json.load(open(osm_path))['elements']:
    k = f"{e['type']}/{e['id']}"
    if k in recs and 'geometry' in e and len(e['geometry']) > 3:
        xs, ys = to_utm.transform([p['lon'] for p in e['geometry']], [p['lat'] for p in e['geometry']])
        try: polys.append(Polygon(zip(xs, ys)).buffer(0)); ids.append(recs[k]['id']); named.append(priority(recs[k], curated))
        except Exception: pass
tree = STRtree(polys)

changes = {}
for f0, f1, old, gml in meta['buildings']:
    vs = np.unique(mesh.faces[f0:f1].ravel())
    foot = MultiPoint(list(zip(east[vs], north[vs]))).convex_hull
    new = best_match(foot, polys, ids, named, tree)
    if new != old: changes[gml] = new
out.write_text(json.dumps({'source': f'{Path(model_json).name}, rematched with scripts/lod2_match.py', 'ids': changes}, separators=(',', ':')) + '\n')
before = {r[3]: r[2] for r in meta['buildings']}
print({'buildings': len(meta['buildings']), 'changed': len(changes), 'now_unmatched': sum(1 for v in changes.values() if not v),
       'newly_matched': sum(1 for g, v in changes.items() if v and not before[g])})
