#!/usr/bin/env python3
"""What a fresh fetch_info.py run changed in info/<city>.<lang>.json, as Markdown for a pull request.

  python3 scripts/info_changes.py luebeck [--lang de] [--out FILE]

Compares the working file with the committed one (git HEAD). The retrieval date alone is no change.
Exit code 0 with a summary when entries changed, 1 when nothing but the date did.
Changed introductions that are read aloud are listed, so their audio can be made again (scripts/narrate.py).
"""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'title': 'Titel', 'intro': 'Einleitung', 'url': 'Link', 'label': 'Bezeichnung', 'facts': 'Fakten', 'image': 'Bild'}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('city'); ap.add_argument('--lang', default='de'); ap.add_argument('--out', type=Path)
    a = ap.parse_args()
    path = f'info/{a.city}.{a.lang}.json'
    old = json.loads(subprocess.run(['git', 'show', f'HEAD:{path}'], cwd=ROOT, capture_output=True, text=True, check=True).stdout)['items']
    new = json.loads((ROOT / path).read_text())['items']
    name = lambda q: (new.get(q) or old.get(q) or {}).get('title') or (new.get(q) or old.get(q) or {}).get('label') or q

    added, removed = sorted(set(new) - set(old)), sorted(set(old) - set(new))
    changed = {q: [f for f in FIELDS if old[q].get(f) != new[q].get(f)] for q in sorted(set(old) & set(new))}
    changed = {q: f for q, f in changed.items() if f}
    failed = sorted(q for q in new if new[q].get('error') and not old.get(q, {}).get('error'))
    if not (added or removed or changed):
        print('Nur das Abrufdatum hat sich geändert.', file=sys.stderr)
        return 1

    # what is read aloud: popups (audio.json "buildings") and walk stations (tours.json, by Wikidata id)
    audio = ROOT / 'config' / f'{a.city}.audio.json'
    spoken = set(json.loads(audio.read_text()).get('buildings', {})) if audio.exists() else set()
    tours_file = ROOT / 'config' / f'tours.{a.city}.json'
    stations = {}
    for t in json.loads(tours_file.read_text())['tours'] if tours_file.exists() else []:
        for k, st in enumerate(t['stations']):
            if st.get('wikidata'):
                stations.setdefault(st['wikidata'], []).append(f"„{t['title']}“ Station {k + 1}")
    stale = [q for q in set(changed) | set(removed) if (q in changed and 'intro' in changed[q] or q in removed) and (q in spoken or q in stations)]

    link = lambda q: f"[{name(q)}](https://www.wikidata.org/wiki/{q})"
    lines = ['Monatliche Aktualisierung der Gebäude-Infos aus Wikipedia, Wikidata und Wikimedia Commons (`scripts/fetch_info.py`).', '']
    if changed:
        lines += [f'**Geändert ({len(changed)}):**', ''] + [f"- {link(q)}: {', '.join(FIELDS[f] for f in fs)}" for q, fs in changed.items()] + ['']
    if added:
        lines += [f'**Neu ({len(added)}):**', ''] + [f'- {link(q)}' for q in added] + ['']
    if removed:
        lines += [f'**Entfallen ({len(removed)}):**', ''] + [f'- {link(q)}' for q in removed] + ['']
    if failed:
        lines += ['**Beim Abruf fehlgeschlagen** (alte Fassung prüfen):', ''] + [f'- {link(q)}: {new[q]["error"]}' for q in failed] + ['']
    if stale:
        lines += ['**Vorlesen neu erzeugen** – der gesprochene Text weicht jetzt vom Wikipedia-Text ab:', '']
        lines += [f"- {link(q)}" + (' (Popup)' if q in spoken else '') + (f" – {', '.join(stations[q])}" if q in stations else '') for q in sorted(stale)]
        lines += ['', 'Nach dem Zusammenführen lokal: `python3 scripts/narrate.py ' + a.city + ' tiles` (spricht nur geänderte Texte neu), dann `python3 scripts/upload_r2.py tiles` und `config/' + a.city + '.audio.json` committen.', '']
    lines += ['Die Wege der Rundgänge hängen nicht von den Texten ab und bleiben gleich; Namen und erste Sätze der Stationen übernimmt der Build.']
    text = '\n'.join(lines) + '\n'
    (a.out.write_text(text) if a.out else print(text))
    return 0


if __name__ == '__main__':
    sys.exit(main())
