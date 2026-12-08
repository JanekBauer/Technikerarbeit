# Bewertung Konzept A und Konzept B (Rohr dreht)

Stand 07.12.2026 · KI (Claude Code) · Vorschlag, keine Festlegung. Gleiche Punktelogik wie `projekt/Bewertung_Konzept_C_2026-12-06.md`.

Grundlagen: Kriterien, Stufen und Gewichte aus `projekt/Entwurf_Bewertungskriterien_PH-V0.7_2026-12-04.md`. Beschreibung von Konzept A und die Auswahl für Konzept B im Morph. Kasten (`cockpit/daten/tools.json`, Stand 07.12.2026). Stützabstände und Drehzahlen aus `projekt/Analyse_Projektstand_Helix_2026-12-04.md` (Abschn. 5.2 und 5.4) und `projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`.

Kennzeichnung: **[DB]** Datenblattwert, **[R]** eigene Rechnung, **[A]** Annahme.

## 1. Was Konzept B ist

Für Konzept B gibt es im Cockpit noch keine Beschreibung. Die Auswahl im Morph. Kasten lautet: Rohr dreht durchgehend, Mehrachs-Messkopf mit 2 oder 3 Achsen steht auf dem Schlitten, Schlitten fährt die Länge ab, direktes Längenmesssystem, der Sensor erkennt Rohranfang und Rohrende. Auflage, Halten und Stütze sind wie bei A.

Die Punkte im Cockpit passen nicht ganz dazu: K2 = 2 entspricht einem festen Kopf ohne Drehung (≥ 75 %), K3 = 1 einem drehenden Rohr. Diese Bewertung folgt dem Morph. Kasten (Rohr dreht). Die zweite Lesart steht in Abschnitt 4.

Mit 2 Achsen reichen 90° Drehung je 2 mm, mit 3 Achsen 60°. Bei 50 mm/s sind das 375 bzw. 250 U/min statt 750 U/min bei A [R].

## 2. Gemeinsamer Befund: Stützen über die Länge

Konzept A nennt nur die gefassten Enden und eine mitfahrende Stütze. Ein Rohr Ø 1 mm braucht für 0,1 mm Durchhang etwa alle 150 mm eine Stütze, ein Rohr Ø 6,35 mm etwa alle 545 mm [R]. Eine einzelne Stütze reicht also für keinen Ø: Die freie Länge neben ihr beträgt bis zu 3 m.

A und B brauchen deshalb wie C Stützen über die ganze Länge, rund 20 bei Ø 1 mm. Weil der Schlitten am Rohr entlangfährt, müssen sie vor ihm ausweichen (wie bei C, Abschn. 3). Anders als bei C dreht sich das Rohr in diesen Stützen. Das wirkt auf K3 und K7.

## 3. Punkte

| Nr. | Kriterium | Gewicht | A Cockpit | A Vorschlag | B Cockpit | B Vorschlag | Begründung |
|---|---|---|---|---|---|---|---|
| K1 | Reserve %GRR | 20,0 % | 1 | 1 (vorläufig) | 1 | 1 (vorläufig) | Hängt am Sensor. Mit dem LS-9030 wäre K1 bei allen Konzepten 0 = K.-o. (Bewertung C, Abschn. 2). Konzeptbedingt: Das drehende Rohr schlägt durch Krümmung im Messfeld. B dreht langsamer und misst die Länge ohne Schlupf. |
| K2 | Vollständigkeit der Formerfassung | 16,7 % | 4 | 4 | 2 | **4** | A: Rohr dreht 180° je Messpunkt. B: Rohr dreht 90° (2 Achsen) bzw. 60° (3 Achsen), zusammen 180° (Analyse Helix, Abschn. 5.2). Gilt nur mit Drehung, sonst 2. |
| K3 | Belastung der Oberfläche | 16,7 % | 1 | **0** | 1 | **0** | Das Rohr dreht in den Stützen über die ganze Länge (Abschnitt 2). Die mitfahrenden Rollen rollen am Umfang ab und gleiten zugleich mit 50 mm/s in Längsrichtung. Das ist Drehen und Gleiten. |
| K4 | Taktzeit | 10,0 % | 3 | 3 | 3 | 3 | Messung 60 s bei 50 mm/s (E-005), dazu Einlegen, Spannen beider Enden, Entnehmen. ≤ 2 min erreichbar [A]. |
| K5 | Platzbedarf | 1,1 % | 4 | 4 | 4 | 4 | Schlitten fährt am liegenden Rohr, etwa 3,5 m (Entscheidungsvorlage, Abschn. 3) [R]. |
| K6 | Einlegen | 10,0 % | 2 | 2 | 2 | 2 | Beide Enden fassen, das Rohr muss mittig im Drehantrieb sitzen. Bei A zusätzlich den beweglichen Anschlag stellen. |
| K7 | Eigenentwicklungsanteil | 5,6 % | 2 | **1** | 3 | **1** | Mehrere Sonderbaugruppen: ausweichende Stützen (Abschnitt 2), mitfahrende Rollenstütze, Drehantrieb mit Spannung für Ø 1 bis 6,5 mm. Der Mehrachskopf bei B ist ein Serienteil, der Eigenbau bleibt gleich. |
| K8 | Wartung und Verschleiß | 5,6 % | 2 | 2 | 2 | 2 | Rollen, Spannstellen, Lager der Gegenseite und Stützenantriebe verschleißen. Ob nach einem Rollentausch neu justiert werden muss, ist offen. |
| K9 | Kalibrier- und Nachweisaufwand | 13,3 % | 2 | 2 | 2 | 2 | Einstellmeister je Ø-Bereich, also mehrere Normale. Bei B müssen die Achsen zueinander abgeglichen sein, sonst zeigt ein rundes Rohr eine Scheinform. |
| K10 | Beschädigung erkennbar | 1,1 % | 1 | 1 | 1 | 1 | Ein Schattenmikrometer erkennt nur grobe Fehler. |

Ergebnis [R]:

| | A (Cockpit) | A (Vorschlag) | B (Cockpit) | B (Vorschlag) | C (übernommen) |
|---|---|---|---|---|---|
| Nutzwert (0–4) | 2,08 | 1,86 | 1,80 | 1,86 | 2,76 |
| Erfüllung | 52 % | 46 % | 45 % | 46 % | 69 % |

Mit dem Vorschlag haben A und B dieselben Punkte. Ihre Unterschiede landen in keiner Stufe: B dreht langsamer (375 statt 750 U/min) und misst die Länge ohne Schlupf, A braucht keinen Abgleich mehrerer Messachsen. Den Abstand zu C machen K3 (0 gegen 4), K6 und K9 (je 2 gegen 3).

Hinweis zu K9: Der Unterschied zu C kommt allein aus dem gewählten Normal. Mit einem Stufendorn wie bei C hätten A und B dort ebenfalls 3 Punkte (+3,3 Prozentpunkte).

## 4. Zweite Lesart für Konzept B: fester Kopf, Rohr dreht nicht

Falls B als fester Mehrachskopf ohne Drehung gemeint ist (Option c der Entscheidungsvorlage, Stand der Technik bei Medizinrohren):

- K2 = 2 (3 Achsen ≥ 75 %, Hinweis zu K2).
- K3 = 3: Das Rohr steht, die mitfahrende Stütze rollt nur in Längsrichtung. Mit ausweichenden Stützen ohne Gleiten wäre auch 4 denkbar.
- Die übrigen Punkte wie oben.

Ergebnis: Nutzwert 2,02, Erfüllung 51 % [R]. B läge dann vor A, aber weiter klar hinter C.

## 5. Offen

1. ~~Konzept B: Dreht das Rohr?~~ Geklärt: Das Rohr dreht (Janek, 08.12.2026). Abschnitt 4 gilt damit nicht.
2. Stützen über die Länge bei A und B: in die Beschreibungen aufnehmen (Feld „Offene Punkte und Risiken“).
3. K1 für alle Konzepte nach den Herstellerantworten am 11.12. neu setzen (Bewertung C, Abschn. 4).
4. K9: Normal für A und B (Einstellmeister je Ø oder Stufendorn) festlegen.
5. Herkunft der Cockpit-Punkte für A und B (T-028) ist weiter offen.
