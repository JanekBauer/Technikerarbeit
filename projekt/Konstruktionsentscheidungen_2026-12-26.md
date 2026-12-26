# Konstruktionsentscheidungen vom 18. bis 26.12.2026

Zusammengestellt am 26.12.2026 von KI (Claude Code) aus den Projektchats, dem Prüfbericht vom 24.12. und dem Dokument zur Spannzange. Janek hat die Liste noch nicht geprüft.

Abschnitt 1 enthält, was Paul Baidinger laut Janek gesagt hat. Abschnitt 2 enthält Janeks Entscheidungen. Was die KI ausgewählt hat und Janek nicht ausdrücklich bestätigt hat, steht in Abschnitt 3. Steht in der Spalte Begründung „nicht belegt“, wurde im Chat kein Grund genannt. Alle Rechenwerte sind Überschlagsrechnungen der KI, nichts davon ist gemessen.

Datumsangaben sind in deutscher Zeit.

## 1. Vorgaben von Paul Baidinger (laut Janek)

| Nr. | Datum | Vorgabe | Begründung |
|---|---|---|---|
| 1.1 | 18.12. | Das Rohr dreht sich. Eine Seite treibt an, die andere hält das Rohr wie ein Loslager, damit die Länge schwimmen kann. | nicht belegt |
| 1.2 | 18.12. | Zwei Lünetten reichen wahrscheinlich, eine vor und eine hinter dem Sensor. Weitere Stützen sind nicht vorgesehen. | nicht belegt |
| 1.3 | 18.12. | 10 mm Steigung je Umdrehung, Mittelung bis 2048 Abtastungen und 8 Winkelklassen sind erlaubt. | nicht belegt |
| 1.4 | 23.12. | Teile der bisherigen Konzepte sind gut und dürfen umgeändert werden. | nicht belegt |

Zu 1.2 und 1.3 liegen schon Vorschläge im Postfach (p-257, p-260).

## 2. Entscheidungen von Janek

### Spannen und Antrieb

| Nr. | Datum | Entscheidung | Begründung von Janek | Ergänzung der KI |
|---|---|---|---|---|
| 2.1 | 23.12. | Normales Dreibackenfutter als Kaufteil auf beiden Seiten, auf der Abtriebsseite auf einem verschiebbaren Spannschlitten | Ein Futter spannt alle Durchmesser von 1 bis 6,5 mm. Einen Zangenwechsel will Janek nicht. | |
| 2.2 | 24.12. | Weiche Klemmung im Futter, keine Schäden am Rohr. Ersetzt die Greifbleche vom 23.12. | „Nein keine schaden am rohr“. Zugleich so wenig Rohr greifen wie möglich, damit viel gemessen wird. | Gefederte Auflagen aus Polyurethan, 16 mm Griff. Je Rohrende bleiben 22 mm ungemessen. |
| 2.3 | 24.12. | Spannzangen (Branch 1) verworfen | Beim Verwerfen kein Grund genannt. Belegt sind die früheren Vorgaben aus 2.1 und 2.2. | Stahl liegt direkt am Rohr, Haltekraft bei 3 m Edelstahl nur 1,0- bis 1,7-fach (Ziel 1,5-fach), sechs Zangen nötig. Einzelheiten im eigenen Dokument, siehe Abschnitt 5. |
| 2.4 | 24.12. | 300 U/min fest für alle Rohre von 1 bis 3 m. Eine langsamere Drehzahl bei 3 m entfällt. | Ergibt sich aus 50 mm/s Vorschub, 10 mm Steigung und der Abtastrate von 16.000 Hz (ergänzt am 26.12.). | Nötig sind je nach Rohr 10 bis 55 N Zug (Edelstahl Ø 6,5 mm am meisten). |
| 2.5 | 23.12. | Zug am Rohr ist erlaubt | Bedingung: Das Rohr wird dadurch nicht beschädigt. | |
| 2.6 | 23.12. | Zweiter, synchron laufender Motor auf der Abtriebsseite | Verringert die Torsion im Rohr. | |
| 2.7 | 23.12. | Motor seitlich versetzt mit Zahnriemen | Der Motor ist dann aus dem Weg. | |
| 2.8 | 23.12. | Rohrlänge von Hand einstellen und klemmen, Verfahrweg etwa 3,2 m | Die Rohre sind nie gleich lang. | |

### Messwagen

| Nr. | Datum | Entscheidung | Begründung von Janek | Ergänzung der KI |
|---|---|---|---|---|
| 2.9 | 23.12. | Sensor um 90° gedreht, Öffnung zur Seite | Das Rohr lässt sich seitlich einlegen. | |
| 2.10 | 23.12. | Lünetten mit drei Rollen oder Kugeln aus Kunststoff. Nahe am Futter öffnet die jeweilige Lünette. | Für das Öffnen: So viel Rohr wie möglich messen. Für den Kunststoff: nicht belegt. | |
| 2.11 | 24.12. | Endschalter von HIWIN statt Rollenschalter, in allen Varianten | nicht belegt | Der Anschlagträger bleibt, weil die Achse erst 67 mm nach dem Kontakt mit dem Futter stoppen würde. |
| 2.12 | 24.12. | Messwagen nach Katalog: Achshöhe 100 statt 110 mm, Platte 25 statt 15 mm | Janek hat dem Vorschlag mit „Ja“ zugestimmt. | Katalogmaß der Achse HIWIN HM080B |
| 2.13 | 24.12. | Stoßdämpfer auch am Spannschlitten | Janek hat dem Vorschlag mit „ja“ zugestimmt. | |

### Tisch, Grundplatte und Lagerböcke

| Nr. | Datum | Entscheidung | Begründung von Janek | Ergänzung der KI |
|---|---|---|---|---|
| 2.14 | 23.12. | Untertisch aus MiniTec-Profilen, die Grundplatte ist die Tischplatte. Ersetzt „kein Gestell“ vom selben Tag. | Ergonomische Arbeitshöhe. Vorbild sind kleinere Maschinen im Betrieb. | Rohrachse auf 1100 mm (Auswahl der KI) |
| 2.15 | 23.12. | Profil 45 mm als Rechenwert | nicht belegt | MiniTec führt keine 40er-Reihe. Im Januar nachmessen. |
| 2.16 | 24.12. | Drei Grundplatten statt einer | Die Schienenstrecke ist für eine Platte zu lang. | Leichter und einfacher zu fräsen |
| 2.17 | 24.12. | Zwei Schienen am Spannschlitten bleiben. Schmal oder breit entscheidet der Preis. | Janek hatte aus Kostengründen eine Schiene vorgeschlagen. | Eine einzelne Schiene gibt rechnerisch einige Zehntel Millimeter nach. |
| 2.18 | 24.12. | Lagerböcke auf beiden Seiten möglichst gleich | Von vier Teilen lassen sich je zwei gleiche fertigen. | Im Modell unterscheiden sie sich um 70 mm in der Länge. |
| 2.19 | 24.12. | Lagerböcke mit Füßen, von oben verschraubt und verstiftet | Zum Abschrauben muss niemand unter die Grundplatte. Die Stifte halten die Position. | |
| 2.20 | 24.12. | Lagerbock als ebenes Frästeil mit einer Dicke | nicht belegt | 16 mm dick |
| 2.21 | 24.12. | Fest- und Loslager ohne Distanzrohre, keine Frästaschen, keine Fußplatte am Antrieb | nicht belegt | |

### Umhausung

| Nr. | Datum | Entscheidung | Begründung von Janek | Ergänzung der KI |
|---|---|---|---|---|
| 2.22 | 23.12. | Klappen statt Schiebetür | Janek hat dem Vorschlag zugestimmt. | Ein 3-m-Rohr passt seitlich durch keine Schiebetür. |
| 2.23 | 23.12. | Front und Dach als ein L-förmiger Deckel mit Scharnier. Als Variante gewünscht, heute in Main. | Eine offene Tür wäre beim Platzieren des Rohrs im Weg. | |
| 2.24 | 24.12. | Branch 2 mit komplettem Rahmen und Rolltor. Ersetzt die kleine Abdeckung vom selben Tag. | Für den Fall, dass die Firma die feste Umhausung nicht will. Bei offener Tür soll nichts im Weg sein. | |
| 2.25 | 24.12. | Blechhauben an Antriebs- und Abtriebsseite aus allen Varianten entfernt | Ästhetische Gründe, und der Motor ist schneller erreichbar (ergänzt am 26.12.). | Riemen und Scheiben liegen innen offen. Der Schutz hängt an der Umhausung und ihrer Zuhaltung. |

### Vorgehen

| Nr. | Datum | Entscheidung | Begründung von Janek |
|---|---|---|---|
| 2.26 | 23.12. | Eigenes, neues Konzept. Die alten Skizzen sind keine Vorlage. | nicht belegt |
| 2.27 | 23.12. | Edelstahl bei der Werkstoffwahl beachten | Die Fertigung der Firma arbeitet viel mit Edelstahl. |
| 2.28 | 23.12. | Geteilte Grundplatte, Längenmesssystem, Prüfdorn, Energiekette, Haube mit Türschalter und Druckluft kommen in die Konstruktion | Energiekette: wird auf jeden Fall gebraucht. Übrige: nicht belegt. |
| 2.29 | 23.12. | Baugruppen 100 bis 800 | nicht belegt |
| 2.30 | 24.12. | Vorerst nichts bestellen. Main und Branch 2 prüfen, danach baut Janek in SolidWorks nach. | Es ist reine Konstruktionsarbeit. |

## 3. Auswahl der KI ohne ausdrückliche Bestätigung

| Nr. | Auswahl | Begründung der KI |
|---|---|---|
| 3.1 | Zwei Federklemmen Zimmer MKS2001A am Spannschlitten | Der Hebel stieß an einen Ablagepfosten, die Handklemme war zu schwach. |
| 3.2 | Achsmotor HIWIN EM1-C-M-40-2 (400 W) mit Getriebe Neugart WPLQE080, 8:1 | Janek wollte einen neuen Motor, falls das Getriebe nicht passt. Der 200-W-Motor liefert dauernd 0,64 Nm, die Achse braucht schon leer 1,20 Nm. Passung vom Hersteller noch nicht bestätigt. |
| 3.3 | Stoßdämpfer ACE MC225EUMH am Antrieb | Nimmt 41 J auf, im schlimmsten Fall kommen rechnerisch etwa 19 J an. |
| 3.4 | Drehmotoren HIWIN EM1-C-M-10 (100 W), einer je Rohrende | Janek bat um einen anderen Motor, weil der Mädler-Motor nur 200 U/min schafft. |
| 3.5 | Zugzylinder mit Kraftsensor 100 N, Feinregler und Überdruckventil | Begrenzt den Zug am Rohr. Zum Kraftsensor sagte Janek „weiß ich nicht“. |
| 3.6 | Gasfedern SUSPA 600 N an den Klappen | Auslegung der KI. Neue Bestellangabe in der Liste der geänderten Teile vom 25.12. |
| 3.7 | Rolltor aus 13 Lamellen mit Rohrmotor in Branch 2 | Entwurf zu Janeks Vorgabe 2.24. Das Tor ist für die Zuhaltekraft noch zu weich. |

## 4. Noch offen

| Frage | Wer |
|---|---|
| Umhausung: L-Haube (Main) oder Rolltor (Branch 2)? Janek will höchstwahrscheinlich mit Main anfangen, weil es wahrscheinlich weniger kostet. | Janek, Betrieb |
| Federklemmen am Spannschlitten bestätigen (3.1) | Janek |
| Kleine Blechhaube nur über dem Riemen? Laut Janek denkbar (26.12.), noch nicht beschlossen. | Janek |
| Torprofil für das Rolltor kaufen oder selbst bauen? | Janek |
| Rohrablagen fahren nur 65 mm ein. Reicht das? | Janek |
| Lagerböcke 16 oder 15 mm dick, 70 mm Längenunterschied in Ordnung? | Janek |
| Wanddicken der Rohre. Gerechnet ist mit 0,2 mm bei Nitinol und 0,3 mm bei Edelstahl, beides angenommen. | Betrieb |
| Kunststoff am Rohr zulässig (T-036)? | Qualitätsmanagement |
| Passt das Getriebe an Achse und Motor? | HIWIN, Neugart |

## 5. Quellen

- Projektchat und Konstruktionsthreads, 18. bis 24.12.2026 (nicht im Repo)
- Prüfbericht vom 24.12.2026, Liste der geänderten Teile vom 25.12.2026 und Berechnungen zu 300 U/min und zum Messwagen (Projektordner, nicht im Repo)
- „Warum wir keine Spannzangen verwenden“, 24.12.2026: `docs/archiv/10 Konzept & Lösungsfindung/Spannzange (verworfen)/Warum_keine_Spannzangen_2026-12-24.docx`
