# Prüfung: Gebäude mit Wikipedia-Eintrag in allen Ansichten

Stand 7.12.2026. Geprüft: 98 Gebäude mit Wikipedia-Eintrag, jeweils das Wikipedia-Foto neben den gemalten Ausschnitten
aller 8 Ansichten (Nordwest = Hauptkarte, Südost = ganze Karte, sonst Altstadt). Wie die Liste entsteht und abgearbeitet wird:
Prüfblätter mit Foto + Ansichten, Fehler in die Warteschlange (`pixel-map-luebeck/scripts/landmarks-views.sh`,
`isometric-cities/outputs/lmviews/todo.txt`), jeder Versuch wird vor dem Übernehmen angesehen.

## A. Falsche Form – wird auf der GPU nachgemalt

| Gebäude | Ansichten | Befund | Stand |
|---|---|---|---|
| Marienkirche | Nord, Nordost, Ost, Süd | runde/kegelförmige Türme statt quadratischer | **erledigt** (7.12.) |
| Holstentor | Nord, Nordost, Ost, Süd, Südwest, West | Rundturm, Herrenhaus oder Doppelkegel statt Tor mit zwei Rundtürmen und Kegeldächern | Nord, Nordost, Ost, Südwest **erledigt**; Süd **erledigt** im zweiten Anlauf (Seitenansicht: zwei Rundtürme hintereinander, Schieferkegel); West **erledigt** |
| Burgtor | alle außer Nordwest | Backsteinklotz statt Torturm mit grünem Barockhelm | **alle 7 erledigt** (7.12.) |
| Rathaus | alle außer Nordwest | Innenhofblock ohne schwarze Schaufassade mit Windlöchern | **alle 7 erledigt** (7.12.) |
| Salzspeicher | Nord, Süd, Ost, West | flacher Block oder verwaschene Giebel statt sechs Giebelhäuser | Nord **erledigt** im zweiten Anlauf (niedriger Block, parallele Dächer); Süd **erledigt** im dritten Anlauf (feinere Auflösung, parallele Dächer); Ost, West neu gemalt (Giebelreihe am Fluss) |
| Dom | Ost | Kuppelbau statt zwei Westtürme und langes Schiff | **erledigt** (7.12.) |
| St. Matthäi | alle | hoher neugotischer Turmhelm (dunkler Schiefer, Ecktürmchen) fehlt, Turm wie ein Schornstein | **alle 8 erledigt** (hoher Helm über der Maske: Einsetzen mit `BLEND_UP=150 BLEND_TOWER=30`, breiter Turm zusätzlich `BLEND_GROW=14`) |
| Propsteikirche Herz Jesu | alle | Turmhelm (schlanker Schieferhelm, Uhrengiebel) fehlt oder zu klein | **alle 8 erledigt** (7.12.) |

## A2. Fehlende Details – wird auf der GPU nachgemalt (Hinweis vom 7.12.)

Zweiter Durchgang mit Blick auf Einzelheiten: Fenster, Strebepfeiler, Kapellen, Turmform. Die Beschreibungen nennen
jetzt diese Merkmale ausdrücklich (`captions.json`).

| Gebäude | Ansichten | Befund | Stand |
|---|---|---|---|
| Marienkirche | Südost, West, Südwest | Türme als glatte Klötze ohne Fenster; West: Chor als Giebelfassade statt Kapellenkranz | **alle drei erledigt** (Fenster, Uhren, Strebepfeiler, Kapellenkranz) |
| Dom | Nordost, Südost, Südwest | Türme ohne Fenster, Schiffdach fleckig/zerfasert | **alle drei erledigt** |
| Dom | Nordwest (Hauptkarte) | eine Turmspitze rot statt Kupfergrün | **erledigt** (grün, `spires.py`) |
| Aegidienkirche | alle 7 Ansichten | Turm rund mit Kegel statt quadratisch mit achteckigem Helm; Dach mit türkisen Glitzerflecken | **alle 7 erledigt** (quadratischer Turm, achteckiger Helm, sauberes Dach) |
| Petrikirche | alle 7 Ansichten | Turm ohne Fenster und Ecktürmchen, Schiff ohne Fenster | **alle 7 erledigt** (Südost neu mit Uhr oben unter dem Helm; die grüne Fläche an der Schiffswand sind Bäume vor der Kirche, sie stehen so auch in der Vorlage) |
| Jakobikirche | Ost, Südost, Süd, West | Turm ohne Fenster, West: grelles türkises Dach | **alle 4 erledigt** (Turm mit Fenstern, Helm mit Ecktürmchen; West: Dach wieder kupfergrün statt grell) |
| Aegidienkirche, Petrikirche | Nordwest (Hauptkarte) | wie oben | **erledigt** (7.12.) |

## A3. Einheitlichkeit über alle Ansichten (Hinweis vom 7.12.)

Jedes Wahrzeichen in allen 8 Ansichten nebeneinander und neben dem Wikipedia-Foto. Festgelegte Merkmale (so in
`captions.json`), die in jeder Ansicht gleich sein sollen:

- **Marienkirche:** zwei quadratische Türme, schlichte schlanke Kupferhelme über vier kleinen Giebeln, keine Ecktürmchen, keine Laterne, keine Uhren; grünes Kupferdach, Kapellenkranz.
- **Dom:** zwei quadratische Westtürme mit Fenstern und schlichten Kupferhelmen; aus Nord und Süd stehen sie hintereinander.
- **Petrikirche:** quadratischer Turm, Kupferhelm mit vier Ecktürmchen, je eine Uhr oben unter dem Helm.
- **Jakobikirche:** quadratischer Turm mit Fenstern, Kupferhelm mit Ecktürmchen, keine Uhren; grünes Dach.
- **Katharinenkirche:** kein Turm, steiles grünes Kupferdach mit einem schlanken Dachreiter, hoher Westgiebel.
- **Salzspeicher:** sechs Giebelhäuser, jedes mit eigenem roten Ziegeldach.

| Gebäude | Ansichten | Abweichung | Stand |
|---|---|---|---|
| Marienkirche | Südost, Süd, Südwest, West | Helme mit Ecktürmchen und Laterne, Uhren – sonst schlichte Helme ohne Uhren | **alle 4 erledigt** – schlichte Helme ohne Uhren in jeder Ansicht |
| Dom | Nord, Süd | Turm als runder Schornstein ohne Fenster | **erledigt** (quadratischer Turm mit Fenstern und Kupferhelm) |
| Petrikirche | Nord, Nordost | Nord ohne Uhr, Nordost Uhr unten an der Tür | **erledigt** (Uhr oben unter dem Helm) |
| Jakobikirche | Nord, Nordost, Südwest | Nord/Nordost noch alter Schornsteinturm ohne Fenster; Südwest türkises Glitzerdach | **alle 3 erledigt** (ohne Uhren, sauberes Kupferdach) |
| Katharinenkirche | alle 8 (auch Hauptkarte) | Hauptkarte: rotes Ziegeldach statt Kupfer; übrige: zerfaserte Dächer mit türkisen Kanten, kein Dachreiter | **alle 8 erledigt** (Südost im zweiten Einsetzen mit größerer Fläche, `BLEND_GROW=26`) (Kupferdach, Dachreiter; Hauptkarte mit kleinem zweiten Reiter am Westgiebel – Neuversuch 8.12. ohne Gewinn, bleibt); übrige in Warteschlange |
| Holstentor | Südost | rote Kegel mit weißen Flecken statt Schiefer – war übersehen | **erledigt** (Schieferkegel, schwarze Ziegelbänder) |
| Burgtor | Ost | Kuppel ohne Laterne, Turm ohne Fenster | **erledigt** im zweiten Anlauf (Kuppel mit Laterne und Spitze) |
| Salzspeicher | Nordost, Südost, Südwest | verwaschene Ruinenoptik bzw. ein Block mit Gauben | **alle 3 erledigt** (Giebelreihe mit roten Ziegeldächern) |
| Salzspeicher | Ost, West | Dächer grau statt rot | **erledigt** im dritten Anlauf (gedeckt rote Ziegel, Treppengiebel) |
| Aegidienkirche, Rathaus | alle | passen zueinander | – |

## B. Falsche Farbe – Putzbauten als Backstein gemalt (alle Ansichten, auch Hauptkarte)

Das Modell malt fast jedes Haus in rotem Backstein. Weiß, gelb oder ocker verputzt sind in Wirklichkeit unter anderem:
Reformierte Kirche, Logenhaus, Schloss Rantzau, Behnhaus, Buddenbrookhaus (Fassade), Willy-Brandt-Haus, Hoghehus,
Wolpmann'sches Haus, Gertrudenherberge, Lindesche Villa, Schlösschen Bellevue, Aegidienstraße 22, Mengstraße 38,
Mühlenstraße 72, Königstraße 5, Königstraße 43, Rio, Progymnasium Dr. Bussenius, Werkmeister-Haus, An der Mauer 51,
Schullehrerseminarhaus.

Stand 8.12.: Rechnerisches Umfärben (`scripts/plaster.py`, Wände über die Höhenkarte erkannt) klappt nur bei großen,
frei stehenden Bauten, deren gemalte Fassade genau auf der Geometrie liegt: **Reformierte Kirche und
Schullehrerseminarhaus auf der Hauptkarte erledigt**. Sonst trifft es halbe Wände oder Nachbardächer. Alle übrigen
(115 Aufträge: jedes Haus in jeder Ansicht, in der es mindestens 1000 Pixel groß ist) werden auf der GPU mit
„weiß bzw. hellgelb verputzt“ neu gemalt, 2 Versuche je Auftrag, Hauptkarte zuerst. Kleinere sind im Kartenmaßstab
nur ein paar Pixel und bleiben.

Übernommen: Logenhaus, Schloss Rantzau, Schlösschen Bellevue, Mengstraße 38, Gertrudenherberge, Aegidienstraße 22, Hoghehus, Buddenbrookhaus (Hauptkarte); Logenhaus, Schullehrerseminarhaus, Gertrudenherberge, Reformierte Kirche, Schloss Rantzau, Lindesche Villa, Mengstraße 38, Aegidienstraße 22, Schlösschen Bellevue, Willy-Brandt-Haus, Hoghehus, Wolpmann'sches Haus, Buddenbrookhaus (Südost); Logenhaus, Reformierte Kirche, Schloss Rantzau, Aegidienstraße 22, Gertrudenherberge, Lindesche Villa, Mengstraße 38, Königstraße 5, Mühlenstraße 72, Buddenbrookhaus, Behnhaus (Nord; Behnhaus erstmals in warmem Altweiß ohne Blaustich); Schloss Rantzau, Schullehrerseminarhaus, Logenhaus, Reformierte Kirche, Lindesche Villa, Behnhaus, Gertrudenherberge, Königstraße 5, Schlösschen Bellevue, Mühlenstraße 72, Willy-Brandt-Haus, Wolpmann'sches Haus (Nordost); Reformierte Kirche, Schullehrerseminarhaus, Logenhaus, Schloss Rantzau, Mengstraße 38, Lindesche Villa, Königstraße 5, Aegidienstraße 22, Behnhaus, Gertrudenherberge, Willy-Brandt-Haus, Buddenbrookhaus, Hoghehus (Ost); Schloss Rantzau, Schullehrerseminarhaus, Aegidienstraße 22, Gertrudenherberge, Reformierte Kirche, Lindesche Villa, Mengstraße 38, Behnhaus, Willy-Brandt-Haus, Wolpmann'sches Haus, Buddenbrookhaus, Mühlenstraße 72 (Süd); Schloss Rantzau, Schullehrerseminarhaus, Gertrudenherberge, Logenhaus, Aegidienstraße 22, Lindesche Villa, Schlösschen Bellevue, Behnhaus, Mühlenstraße 72, Mengstraße 38, Wolpmann'sches Haus (Südwest); Logenhaus, Reformierte Kirche, Schullehrerseminarhaus, Schloss Rantzau, Behnhaus, Lindesche Villa, Mühlenstraße 72, Mengstraße 38, Willy-Brandt-Haus, Hoghehus, Wolpmann'sches Haus (West). Verworfen (wirken aufgeklebt, heller Schleier am Rand): Behnhaus, Königstraße 5, Wolpmann'sches Haus, Mühlenstraße 72 auf der Hauptkarte; Behnhaus und Königstraße 5 Südost (bläulich-weißer Schimmer); Schullehrerseminarhaus Nord (nur halb verputzt, Rest bleibt Backstein); Willy-Brandt-Haus Nord (nur das Dach hell, Wände bleiben Backstein); Mengstraße 38 und Aegidienstraße 22 Nordost (von oben fast nur Dach, das hell statt rot wurde); Buddenbrookhaus Nordost (Versuche malen die Marientürme davor weiß); Mühlenstraße 72 und Wolpmann'sches Haus Ost (nur ein Streifen bzw. ein kleines Dach umgemalt); Logenhaus Süd (Versuche malen den Kirchturm daneben weiß); Reformierte Kirche Südwest (helles statt rotes Dach, passt nicht zu den anderen Ansichten); Buddenbrookhaus, Königstraße 5, Willy-Brandt-Haus Südwest (nur die Dächer verändert, Wände bleiben Backstein); Aegidienstraße 22 West (Versuche malen den Aegidien-Turm weiß); Gertrudenherberge West (grellweißes Dach, wirkt aufgeklebt); Königstraße 5 West (grüne Kupferdächer statt grau); Buddenbrookhaus West (nur das Dach verändert).

**Abgeschlossen 9.12.:** 115 Aufträge in 8 Ansichten durchgesehen, 87 Fassaden übernommen, 28 verworfen (meist: nur das Dach verändert, Nachbartürme übermalt oder zu grell). Wo verworfen, bleibt das Haus wie vorher in Backstein.

## C. Passt

Marienkirche (Nordwest), Jakobikirche (Nordwest, Nord, Nordost, Südwest), Katharinenkirche,
Musik- und Kongresshalle, Theater, Hansehalle, Schuppen 6/9/10/11, Buniamshof, Hubbrücke, Wasserkunst, Kaisertor,
Zeughaus, Tor der Hoffnung, Kanzleigebäude, Zöllnerhaus und die Giebel- und Bürgerhäuser (im Kartenmaßstab nur als
Dach und Giebel zu erkennen, Lage und Form stimmen). Grüne Turmhelme: in allen Ansichten per `scripts/spires.py`.
