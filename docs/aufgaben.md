# Aufgaben

Offene Punkte für Pixel Map, die Lübeck-Karte und die Spiele. Stand: 22.11.2026.

## Reihenfolge (Stand 23.11.2026)

**Ohne GPU, nacheinander:**
1. [x] **Barrierefreiheit**: axe-core ohne Befunde (WCAG 2 A/AA), deutsche Screenreader-Texte, Tab-Reihenfolge Leiste → Karte, sichtbarer Fokus, Fokus springt ins Popup und zurück, Vorlesen für alle 94 Gebäude mit Wikipedia-Text (beide Stimmen). Offen: Test mit echtem Screenreader (VoiceOver)
2. [ ] **Statistik ohne Tracking** – eingebaut, wartet auf den GoatCounter-Code (`config/analytics.json`) (keine Cookies, keine personenbezogenen Daten): welche Gebäude, Rundgänge, Spiele genutzt werden
3. [x] **Neue Rundgänge**: „Gänge und Höfe“ (6 zugängliche Gänge/Höfe, Texte aus der Wikipedia-Liste), „Stadtmauer und Tore“ (4,1 km, auch verschwundene Tore), „Rätselrunde für Kinder“ (5 Rätsel mit Quellen; automatisch weiter erst nach gelöstem Rätsel)
4. [x] **Thema „Geschichte“**: Zeitleiste mit Schieberegler (24 Ereignisse, 26 Baujahre, „Damals schon gebaut“), Karte in Sepia, „Früher“-Galerie mit gemeinfreien Bildern aus Commons für 23 Gebäude. Offen: frühere Läden aus der OSM-Versionsgeschichte, mehr Baujahre auf Wikidata
5. [x] **Krimi**: Figuren stehen an ihren Orten (mit Hinweis, wenn es Neues gibt), alle Dialoge vorgelesen (männliche/weibliche Stimme je Person), 🔊 an/aus. Weg zum nächsten Ort als gestrichelte Linie wie bei den Rundgängen (pixel-map-game, 29.11., im Browser getestet)

**GPU, nacheinander:** ~~dritter Ring~~ → ~~Nachtfassung~~ → ~~Uferkacheln~~ → **Drehen**: Pilot-Ausschnitt Marienkirche aus Süden, umschaltbar unter Ansicht → Blickrichtung

**Später:**
- [x] Teilen-Link für Gebäude (`#gebaeude=way-123`, Teilen-Knopf im Popup)
- [x] Rundgang offline mitnehmen: „⤓ Offline speichern“ in der Rundgang-Übersicht (Service Worker, Kacheln/Hitmap/Höhen entlang des Wegs, Audio)
- [x] „Wo bin ich?“ (Ansicht): GPS-Standort als Punkt, mit Genauigkeitskreis; Umrechnung im Browser, nichts wird gesendet
- [x] Schnitzeljagd vor Ort: „Vor Ort spielen“ in der Rätselrunde – Antworten erst innerhalb 40 m der Station (GPS, im Browser)
- [ ] Englische Fassung (Texte und Vorlesen) – erst später, nach den anderen Punkten

## Gerade in Arbeit

- [x] **Dritter Kachelring** gemalt und veröffentlicht (23.11.), Backup `luebeck-v3`
- [x] **Seitenleiste** ist Standard (`config/luebeck.json` → `"layout": "seitenleiste"` oder `"klassisch"`; `?seite=0/1` zum Vergleich); Aufklappen schließt die anderen Gruppen; Gedenken: Liste aller Stolpersteine nach Straßen mit Suche
  - [x] Thema, Rundgänge, Orte, Ansicht, Hilfe und Quellen links in einer Leiste; auf dem Handy als Schublade
  - [x] Gebäude-Infos als größeres Popup neben dem angeklickten Gebäude (folgt beim Verschieben, Pfeil zum Gebäude); auf dem Handy als Blatt von unten
  - [x] Laufender Rundgang bleibt oben in der Leiste; auf dem Handy kleine Leiste mit ‹ › ✕ über der Karte
  - [x] **Tabs** oben in der Leiste: Entdecken · Rundgänge · Ansicht · Info (gewählter Tab bleibt gespeichert)
  - [x] **Orte nach Kategorien**: 28 Wahrzeichen plus alle 66 weiteren Gebäude mit Wikipedia-Eintrag in 6 aufklappbaren Kategorien (automatisch eingeordnet, Ausnahmen in `config/luebeck.json` → `category_overrides`)
  - [x] **Suche** nach Gebäudenamen und Adressen (16.000 Gebäude), Taste `/`

## Piloten (24.11.2026, zur Entscheidung)

- Nachtfassung (outputs/night-pilot): sehr gut – ganze Karte ≈ 400 Fenster, mehrere Nächte
- Drehen, Blick von Süden (outputs/south-pilot): stimmig – pro Richtung eine ganze Karte
- Leere Straßen: ganze Karte fertig und online (26.11.)
- Nachtfassung ganze Karte: fertig 30.11. (391 Fenster + 41 Randfenster unten/rechts, die das Rezept ausgelassen hatte; 6 helle Flecken auf Wasser/Flächen neu mit angeglichenem Ton). Online als Farbstufe „Nacht“ (Taste F, eigene Kacheln `night_files`); Wasser rechnerisch geglättet (`outputs/recipes/night_water.py`: einheitlicher Nachtton, keine Monde, keine erfundene Stadt auf der Wakenitz). Landflecken: oben Mitte auf der GPU neu (besser), Streifen bei x≈7350 rechnerisch angeglichen; unten rechts (x≈9000–9332, y≈6400) bleibt – Neumalen machte es schlechter
- Hörprobe Chatterbox: ~Desktop/stimmen-vergleich (je ~5 Min. Rechenzeit pro 40 s Audio)

## Digitaler Zwilling

- [x] Pilot 3D (`app/3d.html`): amtliche LoD2-Gebäudemodelle (LVermGeo SH, CC BY 4.0) der Kachel Altstadt-Mitte, 1.642 Gebäude, drehbar, Sonnenstand mit Schatten
- [x] Innenstadt (Altstadtinsel, OSM-Stadtteilgrenze): 4.300 Gebäude, Gelände (DGM), Wasser, Gebäude anklickbar (3.720 mit Pixelkarten-Infos), Startseite verlinkt
- [x] Dachfarben aus dem Luftbild (DOP20)
- [x] Wahrzeichen als Namensschilder (abschaltbar), Klick fliegt hin und öffnet die Infos; Rundgänge in 3D: Station für Station mit ‹ › (Pfeiltasten), Gebäude golden markiert (29.11., im Browser getestet). Daten: `places3d.json` aus `scripts/build.py`
- [x] 3D-Zuordnung LoD2 ↔ Karte nach größter Überlappung, Gebäude mit Wikipedia-Eintrag zuerst (`scripts/lod2_match.py`): 26 von 28 Wahrzeichen (Kaisertor, Wasserkunst liegen außerhalb), anklickbar 3.510 statt 3.346 Gebäude, mit Infos 74 statt 62. Für das Modell auf R2 als Korrekturliste `config/luebeck.lod2-ids.json` (`scripts/lod2_rematch.py`)
- [x] 3D: Rundgang-Weg als gestricheltes Band entlang der Straßen, hinter Häusern blass (Kartenpixel → UTM über `camera.json` und Gelände; alle 7 Wege 0 % in Gebäuden)

## Website / UX

- [x] **Leben auf der Straße** (Ansicht): Autos auf Fahrstraßen, Menschen auf Wegen und Plätzen, verdeckt durch Gebäude; aus bei „Bewegung reduzieren“, im Gedenken und beim Tiefeneffekt
- [x] Gemalte Autos entfernen: alle Straßen auf der GPU neu gemalt (378 Fenster, fertig 26.11.), veröffentlicht als Kacheln 859bb2b36ae9-9a507a, Sicherung luebeck-v4. Außerhalb der Straßenmaske kein Pixel verändert. Rest: einzelne Autos am Straßenrand, auf Parkplätzen und Brücken, wo die Maske nicht hinreicht
- [ ] Später: Busse auf Buslinien, Züge auf Gleisen, Schiffe auf der Trave

- [x] **Rundgänge überarbeitet**: 4 neue Rundgänge mit rotem Faden (Hanse · Hauptkirchen · Kaufmannshäuser/Thomas Mann/Willy Brandt · Klöster und Herbergen), Reihenfolge nach echten Fußwegen; Weg als Linie entlang der Straßen mit nummerierten Stationen; Übersicht vor dem Start mit Länge und Gehzeit; Fortsetzen bei der letzten Station; Abschluss mit Vorschlag für den nächsten
- [x] Rundgang-Wege folgen Straßen statt Gängen; hinter Häusern verdeckte Stücke zart gestrichelt
- [x] **Vorlesen**: jede Station als Audio (Piper, Stimme Thorsten, lokal erzeugt, in R2); Player mit ⏮ ⏯ ⏭, Timer, Fortschritt, „Automatisch weiter“ mit Countdown; Taste K
- [x] Vorlesen bleibt bei Azure (Conrad, Amala) – Chatterbox gestrichen (30.11.)
- [x] Stimmenauswahl männlich/weiblich (`config/luebeck.json` → `voices`)
- [x] Vorlesen: Ausspracheregeln (`narrate.py` → `pronounce()`: Sankt, Jahrhundert, Nummer, Jahresspannen), 94 Aufnahmen neu mit Azure (30.11.). Offen: „Heinrich I.“, Namen anhören
- [ ] Rundgänge: eigene Überleitungstexte zwischen den Stationen (bisher erster Satz der Wikipedia-Einleitung im Popup); weitere Themen (z. B. Gänge und Höfe, Stadtmauer und Wälle)
- [x] **Tiefeneffekt**: doppelt so stark, schwenkt von selbst wenn die Maus ruht (und auf dem Handy), Umrisse/Hervorhebung währenddessen aus, Hinweis beim Einschalten
- [x] Tiefeneffekt: Schlieren hinter hohen Türmen – wo der Strahl einen Turm von der Seite trifft (die Stelle, die der Turm freigibt), zeigt der Shader den Boden dahinter statt den Turm zu verschmieren (30.11.)
- [x] Schuppen 10/11, Polizei- und Feuerwache St. Lorenz, Hubbrücke in `groups` zusammengefasst (Kacheln 0baa8e75a17b-ba8e60)
- [ ] **Karte drehen – Blick von Süden** (Rezept `outputs/recipes/luebeck-south-04.json`, Quelle `outputs/south-src`, 30.11.): Malen läuft seit 30.11. 19:51 (432 Fenster, `south-watchdog.sh`). Danach: Höhenbild für den Export (`atlas.py tilesource`), `atlas.py bundle` (Hit-Map, Gebäude, Straßen aus Süden; braucht ~20 GB, erst nach dem Malen), Kacheln nach R2, im Viewer „Blickrichtung“ umschaltbar (eigene Hit-Map/Umrisse je Richtung). Nacht und neu gemalte Wahrzeichen gibt es aus Süden zunächst nicht
- [x] 360° Innenstadt, erster Schritt: Pixel-Stil auf der 3D-Ansicht (grobe Pixel, Kanten aus Tiefe und Flächen, kräftigere Farben, begrenzte Palette), abschaltbar, Pixelgröße 2–6 (30.11.)
- [ ] 360° Innenstadt gemalt: 6 weitere Richtungen (45°, 90°, 135°, 225°, 270°, 315°; dazu Haupt- und Südkarte = 8). Eingereiht nach dem Süden (`innenstadt-views.sh`), nur über der Insel (`island_mask.py`, je ~95 Fenster ≈ 8 h), zusammen ≈ 2 Tage GPU
- [x] 3D-Modell wird nicht weiter ausgebaut (1.12. entschieden): Luftbild-/Fassaden-Versuche zurückgenommen (Commits 4999f4e, 2cb0c39, b8cfabf, per Revert). Drehen gibt es über die gemalten Richtungen
- [ ] **Thema „Geschichte“** fertigstellen: Zeitleiste (Daten in `config/timeline.luebeck.json`), „Was war hier?“ aus der OSM-Versionsgeschichte, historische Fotos von Commons
- [ ] Auf echtem Handy und Tablet testen (bisher nur Desktop-Browser-Engines), auch WebGL
- [x] Chrome: keine Haarlinien an Kachelgrenzen (29.11. gemessen: Headless-Chromium, WebGL und `?gl=0`, Pixeldichte 1 und 2, fünf Zoomstufen). Einzige Quelle waren Kacheln, die nicht laden – Chrome rahmt sie hell ein; sie werden jetzt ausgeblendet. Auf echtem Gerät mit GPU noch einmal ansehen
- [x] Favicon für Karte und 3D-Seite (wie auf der Startseite)

## Karte Lübeck

- [x] **Uferkacheln**: Schaum-Sprenkel und Bäume im Wasser ohne GPU entfernt (`outputs/recipes/day_shore.py`: wo das neue Quellbild Wasser zeigt, die Karte aber nicht, mit dem Wasser daneben gefüllt; 108 Fenster, Teich an der Wallanlage ausgenommen). Neu malen auf der GPU verworfen (fleckiges Wasser, Treppenkanten). Karte 0baa8e75a17b, Nacht nachgezogen (30.11.)
- [x] Bahnhof in 4-facher Vergrößerung neu gemalt (Gleisfeld, Bahnsteige, Brücke am Bahnhof)
- [x] **Brücken über die Gleise**: neu gemalt aus OSM bridge=yes-Straßen (24.11.)
- [x] **Bahnhofsgebäude:** Dächer Schiefer statt OSM-Blau (24.11.)
- [x] Marienkirche neu gemalt mit Luftbild als Referenz: grüne Kupferhelme statt Backsteinspitzen, grüne Dächer, Kapellenkranz; Nacht nachgezogen (30.11., Karte abde6bc878c4)
- [ ] Marienkirche: goldener Umriss folgt der Geometrie, an der linken Turmspitze leicht neben dem neuen Bild (Hit-Map-Korrektur wie beim Dom)
- [x] „Geistergleise“ am Übergang östlich vom Bahnhof: mit den Gleisbrücken am 24.11. behoben (30.11. geprüft)
- [x] **Theater Lübeck** mit Fotoreferenz neu gemalt (Steinfassade mit Giebel, rotes Dach; 3 Versuche, `zoom2-ref-2`), Nacht im Theaterbereich nachgezogen; neues Werkzeug `outputs/recipes/landmark_inputs_bundle.py` (Maske aus der Hit-Map, für jeden Ring). Karte de8c4fd894a7 (30.11.)
- [x] **Dom**: der neben der Geometrie gemalte linke Turmschaft gehört jetzt in der Hit-Map zum Dom (`config/luebeck.hitmap-fixes.json`, `scripts/fix_hitmap.py`; 30.11.) – Klick und Hervorhebung erfassen ihn, Neumalen nicht nötig
- [x] Wahrzeichen aus mehreren OSM-Gebäuden geprüft: alle Wikidata-Einträge mit mehreren Gebäuden sind in `groups` (Rathaus, Schuppen 10/11, Polizei- und Feuerwache, Hubbrücke)
- [x] Backups `luebeck-v3` (dritter Ring) und `luebeck-v4` (leere Straßen) im Repo `pixel-map-luebeck`

## Spiele (`pixel-map-game`)

- [ ] Feedback zu Krimi, Hanse-Kaufmann und Quiz einarbeiten
- [ ] Figuren an den Orten zeigen; Musik/Geräusche
- [ ] Auf dem Handy testen (Steuerung, Lesbarkeit)
- [ ] Optional: Zeitreise-Spiel (nutzt die Zeitleisten-Daten)

## Infrastruktur

- [x] Monatliche Aktualisierung der Wikipedia-Daten als Pull Request (am 3. jedes Monats, `.github/workflows/wikipedia.yml`); PR nur bei echten Änderungen, mit Liste der neu zu vertonenden Texte. Die Wege der Rundgänge hängen nicht mehr an den Texten (kein lokaler Build nötig)
- [ ] GitHub zeigt für `pixel-map` noch 848 MB; falls das nach einigen Tagen nicht sinkt, GitHub-Support um Bereinigung bitten

## Geschichte einzelner Häuser (Ideen)

- [ ] „Was war hier?“: Läden und Betriebe aus der OSM-Versionsgeschichte
- [ ] Wikipedia-Artikel zu einzelnen Häusern über die Adresse finden
- [ ] Historische Fotos und Postkarten von Commons
- [ ] Optional, aufwendig: historische Lübecker Adressbücher (ca. 1800–1950)

## Erledigt (zuletzt)

- [x] Hervorhebung der Gebäude geschlossen: Lücken bis 10 px (Wände, Boden zwischen Strebepfeilern) in der Klick-Karte gefüllt; Rathaus aus 6 OSM-Teilen als ein Gebäude

- [x] Zentrale Startseite: Karte, Rundgänge, Gedenken und Spiele an einer Stelle; Direktlinks `?tour=…` und `?theme=…`; ⌂ in der Karte
- [x] Cloudflare R2: Kacheln liegen in R2, Website und Spiele laden sie von dort
- [x] Repo verkleinert: Git-Verlauf von 848 MB auf 32 MB (Sicherung unter `~/MyStuff/backups/`)
- [x] Spiele: gemeinsame Basis, Krimi „Die Marzipan-Krone“, Hanse-Kaufmann (1400), Lübeck-Quiz; online unter hanse-dev.github.io/pixel-map-game
- [x] Karten-Durchsicht auf Artefakte; Renderer-Korrektur für Ufer und Wasser
- [x] WebGL-Kartenebene standardmäßig an (`?gl=0` als Rückfall); keine schwarzen Flecken beim Zoomen
- [x] Zweiter Ring mit Bahnhofsgleisen und Kleingärten veröffentlicht; Backup `luebeck-v2`
