# Prüfung: Gebäude mit Wikipedia-Eintrag in allen Ansichten

Stand 7.12.2026. Geprüft: 98 Gebäude mit Wikipedia-Eintrag, jeweils das Wikipedia-Foto neben den gemalten Ausschnitten
aller 8 Ansichten (Nordwest = Hauptkarte, Südost = ganze Karte, sonst Altstadt). Wie die Liste entsteht und abgearbeitet wird:
Prüfblätter mit Foto + Ansichten, Fehler in die Warteschlange (`pixel-map-luebeck/scripts/landmarks-views.sh`,
`isometric-cities/outputs/lmviews/todo.txt`), jeder Versuch wird vor dem Übernehmen angesehen.

## A. Falsche Form – wird auf der GPU nachgemalt

| Gebäude | Ansichten | Befund | Stand |
|---|---|---|---|
| Marienkirche | Nord, Nordost, Ost, Süd | runde/kegelförmige Türme statt quadratischer | Nord, Nordost, Ost **erledigt** (7.12.); Süd (beim Rathaus aufgefallen) in Warteschlange |
| Holstentor | Nord, Nordost, Ost, Süd, Südwest, West | Rundturm, Herrenhaus oder Doppelkegel statt Tor mit zwei Rundtürmen und Kegeldächern | Nord, Nordost, Ost, Südwest **erledigt**; Süd: alle 3 Versuche zeigen das Tor frontal, aus Süden sieht man es von der Seite – beim Einsetzen abgeschnitten, verworfen, neuer Anlauf mit Seitenansicht nötig; West **erledigt** |
| Burgtor | alle außer Nordwest | Backsteinklotz statt Torturm mit grünem Barockhelm | **alle 7 erledigt** (7.12.) |
| Rathaus | alle außer Nordwest | Innenhofblock ohne schwarze Schaufassade mit Windlöchern | **alle 7 erledigt** (7.12.) |
| Salzspeicher | Nord, Süd, Ost, West | flacher Block oder verwaschene Giebel statt sechs Giebelhäuser | Nord, Süd: alle Versuche als ein hohes Haus statt sechs niedriger Speicher – verworfen, neuer Anlauf mit Beschreibung der sechs Dächer von oben; Ost, West neu gemalt (Giebelreihe am Fluss) |
| Dom | Ost | Kuppelbau statt zwei Westtürme und langes Schiff | in Warteschlange |
| St. Matthäi | alle | hoher neugotischer Turmhelm fehlt | später |
| Propsteikirche Herz Jesu | Nord, Ost, Südost | Turmhelm fehlt oder zu klein | später |

## B. Falsche Farbe – Putzbauten als Backstein gemalt (alle Ansichten, auch Hauptkarte)

Das Modell malt fast jedes Haus in rotem Backstein. Weiß, gelb oder ocker verputzt sind in Wirklichkeit unter anderem:
Reformierte Kirche, Logenhaus, Schloss Rantzau, Behnhaus, Buddenbrookhaus (Fassade), Willy-Brandt-Haus, Hoghehus,
Wolpmann'sches Haus, Gertrudenherberge, Lindesche Villa, Schlösschen Bellevue, Aegidienstraße 22, Mengstraße 38,
Mühlenstraße 72, Königstraße 5, Königstraße 43, Rio, Progymnasium Dr. Bussenius, Werkmeister-Haus, An der Mauer 51,
Schullehrerseminarhaus. Geplant: Fassaden (nicht die Dächer) dieser Gebäude rechnerisch in Putzfarbe umfärben,
Wand und Dach getrennt über die Flächenart des Renderers – ohne GPU.

## C. Passt

Marienkirche (Nordwest, Südost, Süd, Südwest, West), Dom (außer Ost), Petri-, Jakobi-, Aegidien-, Katharinenkirche,
Musik- und Kongresshalle, Theater, Hansehalle, Schuppen 6/9/10/11, Buniamshof, Hubbrücke, Wasserkunst, Kaisertor,
Zeughaus, Tor der Hoffnung, Kanzleigebäude, Zöllnerhaus und die Giebel- und Bürgerhäuser (im Kartenmaßstab nur als
Dach und Giebel zu erkennen, Lage und Form stimmen). Grüne Turmhelme: in allen Ansichten per `scripts/spires.py`.
