"""Which pixel-map building an official LoD2 building belongs to (used by lod2_gltf.py and lod2_rematch.py).

A building with a Wikipedia entry wins when the LoD2 building covers at least 60 % of its OSM footprint: LoD2
sometimes joins two houses (Hoghehus and Koberg 1) or a church with its annex. Otherwise the OSM footprint with
the largest overlap, if that overlap is a real share of either. Footprints are in UTM metres.
named[i]: 0 without a Wikipedia entry, else its rank (priority()): a curated landmark first, then the larger on the map.
"""


def best_match(foot, polys, ids, named, tree):
    if foot.is_empty or foot.area <= 0: return 0
    hits = [(polys[i].intersection(foot).area, i) for i in tree.query(foot)]
    hits = [(a, i) for a, i in hits if a > 0]
    landmarks = [(round(a), named[i], i) for a, i in hits if named[i] and a >= .6 * polys[i].area]
    if landmarks: return ids[max(landmarks)[2]]
    if not hits: return 0
    a, i = max(hits)
    return ids[i] if a >= .25 * foot.area or a >= .5 * polys[i].area else 0


def priority(rec, landmarks):
    """Rank for named[]: curated landmarks (config "landmarks") before other buildings with a Wikipedia entry."""
    if not rec.get('wikidata'): return 0
    return rec['visible_px'] + (10 ** 8 if rec['wikidata'] in landmarks else 0)


def landmarks_of(root, city):
    import json
    f = root / 'config' / f'{city}.json'
    return {l['wikidata'] for l in json.loads(f.read_text())['landmarks']} if f.exists() else set()
