# Neubewertung der Technikerarbeit: Annahmen, ausgeschlossene Wege, Konzepte A bis E

Stand 11.12.2026 · KI (Claude Code) · Arbeitspapier für Janek, keine Festlegung. Enthält Toleranzen: nicht an Hersteller geben.

Kennzeichnung: **[PH]** Pflichtenheft V0.8 · **[B]** Aussage Betrieb (Paul Baidinger, Simon Hochstuhl) · **[J]** Festlegung Janek · **[DB]** Herstellerangabe · **[R]** eigene Rechnung · **[S]** Schätzung · **[A]** Annahme. Gerechnet wird immer ohne √2 (Janek, 10.12.2026).

Grundlagen: PH V0.8 im Archiv, `cockpit/daten` (tasks, tools, reqs, postfach bis p-192), die Analysen unter `projekt/` (Helix 04.12., Entscheidungsvorlage E-014/E-015, Bewertung A/B und C, Bericht „Messstrategien Rohr unter einer Minute“) und die Sensorpapiere im Projektordner `sensoren/` bis zur Prüfung LS-9030 vom 11.12. Janeks Bericht vom Keyence-Termin ist in Abschnitt 9 nachgetragen.

## 1. Kurzfassung

1. **Drei Werte, die bisher fest wirkten, sind selbst gesetzt:** die Steigung P ≤ 2 mm, der Vorschub von 50 mm/s als Ziel und die Grenze „Taktzeit über 5 min = K.-o.“. Das PH verlangt davon nichts. Die Taktzeit ist dort nur Wunsch (Anf. 4.1, W), und E-005 legt 50 mm/s als **Obergrenze** fest.
2. **Die Formwert-Länge von 2 mm reicht, wenn P = 4 mm ist.** Für alle Richtungen genügt eine halbe Umdrehung. Bei einer Messachse deckt deshalb ein 2-mm-Fenster 180° ab, wenn das Rohr je 4 mm Vorschub einmal dreht. Die Frage p-192 (10 mm) ist damit nicht mehr Voraussetzung.
3. **Der LS-9030 schafft die NiTi-Form auch mit 2-mm-Fenster, wenn langsamer gefahren wird:** etwa 15 mm/s, also 3,4 min Messfahrt für 3 m [R]. Edelstahl (Toleranz 25 µm) geht mit demselben Sensor bei 50 mm/s. Ein Sensor, zwei Vorschübe je Werkstoff, wäre eine einfache Lösung. Bedingung bleibt: Mittelung über ein kleines Fenster ist zulässig, und σ der Einzelabtastung liegt bei etwa 2,3 µm [S].
4. **Die wichtigste offene Frage bleibt die Mittelung (PH 2.7).** Seit p-191 („Messpunkt = eine Abtastung“) ist sie schärfer geworden: Gilt jede Abtastung als Messwert, der in der Toleranz liegen muss, erreicht kein Schattenmikrometer von Keyence die Anforderung, auch nicht beim Ø (LS-9030: 53 %). Vorschlag an Baidinger und Hochstuhl: Ein Messwert ist der gefilterte Wert eines kleinen Flecks (etwa 0,25 mm lang, 22,5° breit), kein Mittel über verschiedene Messorte.
5. **Der Platz ist laut T-011 unbegrenzt.** Damit ist ein Durchlauf erlaubt: Das Rohr läuft auf festen Rollen durch eine feststehende Messstation. Das löst das größte Mechanikproblem der Konzepte A, B und C, die rund 20 bis 30 Stützen, die vor dem fahrenden Sensor ausweichen müssen. Daraus wird das neue **Konzept D**.
6. **Eine telezentrische Kamera mit großem Bildfeld (Keyence TM-X5040) wurde bisher nur wie ein Zeilensensor gerechnet.** Ein Bild erfasst rund 24 mm Rohrlänge auf einmal. Das Rohr muss dann nur etwa 60 U/min drehen statt 750, und jeder Querschnitt liegt eben in einer Ebene. Daraus wird **Konzept E**. Nachtrag: Im Keyence-Termin wurde die TM-X-Reihe aus Kostengründen verworfen (Abschnitt 9).
7. **Neue Bewertung (gleiche Kriterien, gleiche Gewichte):** Mit einem Sensor wie dem LS-9030 liegen C' bei 64 %, D bei 60 %, E bei 55 %, A' bei 49 %, B' bei 48 %. Mit einem rauschärmeren Sensor (σ ≤ 0,7 µm) bei 84 %, 80 %, 70 %, 69 % und 66 % [R]. Die Rangfolge bleibt C vor A und B, D rückt dicht an C heran.
8. **Empfehlung:** Konzept D (Durchlauf mit feststehender, drehender Messstation) als Vorzugsvariante, C' als Alternative. D liegt nach Punkten 4 Prozentpunkte hinter C', braucht aber keine ausweichenden Stützen. Diese Baugruppe ist bei C das größte Risiko für Messung und Termin. Vor der Variantenauswahl am 18.12. sollten die fünf Fragen in Abschnitt 8 beantwortet sein.

Korrektur zu älteren Papieren: PH V0.8 enthält in Anf. 2.1 den Wert 0,010 mm. Die Angabe „in V0.8 leer“ in der Prüfung vom 11.12. stimmt nicht mehr.

## 2. Annahmen und Ausschlüsse: fest, selbst gesetzt, hinfällig

| Nr. | Annahme oder Ausschluss | Quelle | Stand | Folge |
|---|---|---|---|---|
| 1 | Werkstoffe NiTi und Edelstahl (F), Tantal Wunsch | [PH] 1.1, 1.5, E-002 | fest | – |
| 2 | Länge 1 bis 3 m, Ø 1 bis 6,5 mm | [PH] 1.2, 1.3 | fest | Welche Ø es wirklich gibt, ist offen (Abschn. 8, Frage B3) |
| 3 | Zylinderform = Ø max − Ø min je Querschnitt | T-013 [B], E-007 | fest | Ungerade Formen (Dreieck) zählen nicht. Schattenmikrometer passen. |
| 4 | Toleranz Form NiTi 10 µm, Edelstahl 25 µm | [PH] 2.1, 2.2, Mail Hochstuhl 04.12. | fest | NiTi bestimmt die Sensorwahl |
| 5 | Ø-Toleranz ±13 µm (T = 26 µm) | [PH] 2.3, 2.4 | fest | – |
| 6 | %GRR ≤ 10 % bezogen auf die Toleranz | [PH] 2.6 (M), E-008 [B] | fest | σ je Wert: NiTi-Form 0,17 µm, Edelstahl-Form 0,42 µm, Ø 0,43 µm [R] |
| 7 | „Jeder Messwert in der Toleranz, Mittelwerte unzulässig“ | [PH] 2.7 aus der Rohrspezifikation | fest, **Auslegung offen** | Entscheidet über alle Sensoren (Abschn. 3.3) |
| 8 | T-007 „Keine Mittelung, jede Messung ist ihr eigener Wert“ | Cockpit, erledigt, ohne „Entschieden von“ | **ungeklärt** | Widerspricht E-015 (offen). Urheber fehlt. |
| 9 | Messpunkt in Anf. 2.5 = eine Abtastung | p-191 [J], 11.12. | fest (Janek) | P ist durch 2.5 nicht begrenzt. Verschärft aber die Lesart von 2.7. |
| 10 | Messpunkt höchstens alle 2 mm, Helix erlaubt | T-018 [B] | fest | – |
| 11 | Formwert (Querschnitt) über höchstens 2 mm Länge | T-018 [B] | fest bis 2 mm, mehr offen (p-192) | Mit P = 4 mm reichen 2 mm (Abschn. 3.2) |
| 12 | Steigung P ≤ 2 mm | [J], aus Unwissenheit gewählt | **hinfällig** | Verdoppelte die nötige Drehzahl |
| 13 | Messpunkt = eine Steigung P | E-005 [J] 04.12. | **hinfällig** durch p-191 | E-005 von Janek gelöscht (p-196, 11.12.) |
| 14 | Vorschub 50 mm/s | E-005 [J] „max. 3 m/min“ | fest als **Obergrenze** | Langsamer ist erlaubt |
| 15 | Messung eines Rohres unter 1 min | Bericht 22.11., [J] Ampel | **selbst gesetzt** | Taktzeit ist im PH nur Wunsch (4.1) |
| 16 | Taktzeit über 5 min = K.-o. | Bewertungskriterien [J] | **selbst gesetzt** | Kann bleiben, sollte aber mit der Stückzahl begründet werden |
| 17 | 100 % der Rohre werden gemessen | Ist-Zustand [PH] (Sichtprüfung 100 %) | **offen** | Soll-Zustand nennt keinen Prüfumfang. Frage aus dem Ersttermin unbeantwortet. |
| 18 | Berührungslos messen, Auflage erlaubt | [PH] 5.3 | fest | Taktile Verfahren nur als Referenz (Abschn. 4) |
| 19 | Keine Beschädigung, sauber und ölfrei | [PH] 3.3 (F) | fest | Gewicht von K3 in der Bewertung |
| 20 | Durchbiegung zählt in die %GRR | [PH] 3.4 | fest | – |
| 21 | Platzbedarf | T-011 [B] „bleibt unbegrenzt“ | fest | Durchlauf über etwa 7 m ist erlaubt (neu: Konzept D) |
| 22 | Raumhöhe | – | offen | Nur für die stehende Variante wichtig |
| 23 | In Konzept B dreht das Rohr | [J] 08.12. | fest | – |
| 24 | 30 % der Streuung gehen an die Mechanik | [A] | selbst gesetzt | Vorsichtig, eher zu streng (Abschn. 3.4) |
| 25 | σ der Einzelabtastung aus Datenblättern zurückgerechnet (√N) | [S] | **unbelegt** | Nur eine Probemessung klärt das |
| 26 | Mindestens 12 Winkelklassen je 180° | Kennwerte 09.12. [A] | selbst gesetzt | K = 8 reicht für Ovalität (Abweichung bis 10 %) |
| 27 | Rechnung ohne √2 | [J] 10.12. | fest | – |
| 28 | Variantenauswahl | [PH] 11.12., Cockpit d14 18.12. | widersprüchlich | Vorschlag: 18.12. nutzen |

## 3. Die Rechnung neu aufgestellt

### 3.1 Eine Formel für alle Sensoren

Ein Wert der Zylinderform ist die Spannweite von K Klassenwerten. Jeder Klassenwert ist das Mittel von k Abtastungen. Dann gilt [R]:

    %GRR = 6 · σ_e / (T · √k)        k = z · f · L_w / (v · K)

σ_e = Streuung einer Abtastung · T = Toleranz · z = Zahl der Messachsen · f = Abtastungen je Sekunde und Achse · L_w = Länge, über die ein Formwert gebildet wird · v = Vorschub · K = Winkelklassen je 180°.

Damit gibt es fünf Hebel: rauschärmerer Sensor (σ_e), mehr Achsen (z), längeres Formfenster (L_w), langsamer fahren (v), weniger Klassen (K). Die Steigung P steht nicht in der Formel. P folgt aus L_w und z: Damit jedes Fenster 180° abdeckt, braucht es **P = 2 · L_w · z**. Bei L_w = 2 mm und einer Achse sind das 4 mm je Umdrehung.

### 3.2 Folgen für die Drehzahl

| Vorschub | L_w 2 mm, 1 Achse | L_w 2 mm, 2 Achsen | L_w 10 mm, 1 Achse |
|---|---|---|---|
| 50 mm/s (60 s) | 750 U/min | 375 U/min | 150 U/min |
| 25 mm/s (120 s) | 375 U/min | 188 U/min | 75 U/min |
| 10 mm/s (300 s) | 150 U/min | 75 U/min | 30 U/min |

Der GRR-Rechner im Cockpit nennt P „Vorschub je Umdrehung, höchstens 2 mm“ und zählt beide Durchgänge einer Umdrehung. Das Ergebnis für k ist gleich, solange L_w = P gesetzt wird. Er sollte P aber nicht mehr auf 2 mm begrenzen. Das ist eine Änderung an der Oberfläche und braucht deinen Auftrag.

### 3.3 Welche Mittelung ist gemeint? Drei Lesarten

| Lesart | Was ein Messwert ist | Folge |
|---|---|---|
| L1 streng | jede einzelne Abtastung | LS-9030: NiTi-Form 138 %, Ø 53 %. LS-9006: 41 % und 16 %. Kein Schattenmikrometer schafft es [R]. Offen nur konfokale Paare und die TM-X-Kamera (Werte [S]). |
| L2 lokaler Fleck | Mittel der Abtastungen eines kleinen Flecks: bei P = 4 mm und K = 8 rund 0,25 mm lang und 22,5° breit | Rechnung wie Tabelle 3.4. Jeder Fleck ist ein eigener Ort und wird einzeln bewertet. |
| L3 Winkelklasse über ein langes Fenster | Mittel über 10 mm Länge (Prüfung 11.12., P = 10) | Mittelt über verschiedene Orte. Genau das könnte „Mittelwerte unzulässig“ verbieten. |

Für L2 spricht: Jeder Sensor mittelt intern. Eine Abtastung des LS-9000 belichtet eine Zeile über eine Zeit, eine Kamera wertet eine Kante über viele Pixel aus. Auch die Messschraube des Lieferanten berührt das Rohr über ihre ganze Messfläche [S]. Der Satz in der Rohrspezifikation zielt vermutlich darauf, dass der Lieferant aus vier Punkten keinen Mittelwert bilden darf [S]. Das muss der Betrieb bestätigen.

Vorschlag für die Frage an Baidinger und Hochstuhl: „Darf ein Messwert das Mittel der Abtastungen innerhalb eines Flecks von höchstens 0,25 mm Länge und 22,5° Umfang sein, wenn jeder Fleck einzeln gegen die Toleranz geprüft wird?“

### 3.4 Sensoren unter Lesart L2

NiTi-Form, L_w = 2 mm (bestätigt), K = 8, Grenze 8,4 % (30 % Mechanik [A]). Angegeben ist der größte Vorschub und die Messfahrt für 3 m, höchstens 50 mm/s [R]. Alle σ_e sind aus Datenblättern zurückgerechnet [S].

| Sensor | σ_e [S] | f, Achsen | %GRR bei 50 mm/s | v max | Messfahrt 3 m | Ø-Bereich [DB] |
|---|---|---|---|---|---|---|
| Keyence LS-9006 | 0,68 µm | 16 000/s, 1 | 4,6 % | 50 mm/s | 60 s | nur bis Ø 6 mm |
| Keyence LS-9030 | 2,3 µm | 16 000/s, 1 | 15,4 % | 14,7 mm/s | 204 s | bis Ø 30 mm |
| Keyence LS-9030D | 2,3 µm | 16 000/s je Achse [A], 2 | 10,9 % | 29,4 mm/s | 102 s | bis Ø 30 mm |
| Mitutoyo LSM-501S | 0,45 µm | 3200/s, 1 | 6,8 % | 50 mm/s | 60 s | bis Ø 10 mm |
| Aeroel XLS XY PLUS | 0,38 µm | 1500/s je Achse [A], 2 | 5,9 % | 50 mm/s | 60 s | bis Ø 13 mm |
| Nordson AccuScan 6012 | bis 1,3 µm | 2400/s, 4 | 11,3 % | 27,6 mm/s | 109 s | Genauigkeit bei Ø 6,5 zu grob |

Für Edelstahl-Form und Ø reichen alle Geräte der Tabelle bei 50 mm/s (LS-9030: 6,2 % und 5,9 %) [R].

Mit L_w = 10 mm (falls p-192 positiv) schafft auch der LS-9030 die 50 mm/s (6,9 %, wie in der Prüfung vom 11.12.). Nötig ist das nicht, wenn langsamer gefahren werden darf.

**Ein Sensor, zwei Vorschübe:** Mit dem LS-9030 fährt die Anlage Edelstahl mit 50 mm/s und NiTi mit etwa 15 mm/s. Mit 40 s für Einlegen und Entnehmen [A] sind das rund 1,7 min (Edelstahl) und 4,1 min (NiTi) je Rohr [R]. Beides liegt unter deiner 5-min-Grenze. Der LS-9030 deckt den ganzen Ø-Bereich ab. Offen sind seine Ø-Genauigkeit (±2 µm [DB], nötig etwa ±1,3 µm [A]) und sein echtes σ_e.

### 3.5 Mechanik: was die 30 % wirklich bedrohen

- Seitliches Auswandern im Messfeld ändert den gemessenen Ø eines Schattenmikrometers nur über den Lagefehler im Feld, weil beide Kanten gleich wandern. Schwingungen quer zum Strahl sind deshalb weniger kritisch als bisher angenommen [R].
- Schräglage zählt: Fehler ≈ Ø · α² / 2. Bei Ø 6,5 mm sind 0,3° nur 0,09 µm, 0,5° schon 0,25 µm, 1° etwa 1 µm [R].
- Durchhang eines Ø-1-mm-NiTi-Rohres: 0,12 mm bei 150 mm Stützabstand, aber 2,0 mm bei 300 mm [R]. Hebt in Konzept C eine Stütze ab, verdoppelt sich der Abstand genau an der Messstelle, und das Rohr kippt dort um bis zu etwa 1°. Das ist der wichtigste Einwand gegen ausweichende Stützen.

## 4. Früher ausgeschlossene Wege neu geprüft

| Weg | Früherer Grund | Neue Lage | Ergebnis |
|---|---|---|---|
| Langsamer fahren | 60-s-Ziel | Taktzeit nur Wunsch, 50 mm/s ist Obergrenze | **wieder offen**, wichtigster Hebel für den LS-9030 |
| Stichprobe statt 100 % | Frage vom Ersttermin unbeantwortet | Soll-Zustand nennt keinen Prüfumfang | **offen**, Frage an Baidinger mit Stückzahl je Woche |
| Rohr läuft durch festen Sensor | 6,5 bis 7 m Länge | Platz unbegrenzt (T-011) | **wieder offen**, wird Konzept D |
| Telezentrische Kamera mit großem Feld | 9 min wegen 16-facher Mittelung je Winkel | Ein Bild deckt etwa 24 mm Länge ab, p-191 | **wieder offen**, wird Konzept E |
| Zwei Sensoren nach Ø (LS-9006 bis Ø 6, LS-9030 darüber) | LS-9006 deckt 6,5 mm nicht | Nur nötig, wenn NiTi über Ø 6 mm vorkommt | **möglich**, hängt an Frage B3 |
| Zwei Messköpfe teilen die Länge | doppelter Kalibrieraufwand | halbiert die Zeit bei langsamem Sensor | Reserve, nur falls die Taktzeit zählt |
| Mehrachskopf ohne Drehung (Industriestandard) | erfasst Ovalität nur zu 0 bis 75 % | unverändert | **bleibt ausgeschlossen** für die Form, möglich nur für Ø |
| Rohr hängt senkrecht | Bauhöhe über 3 m | Kein Durchhang, keine Stützen über die Länge. Braucht etwa 4 m Raumhöhe und einen Schwenkrahmen zum Einlegen. | **nachrangig**, nur wenn Raumhöhe und Einlegen geklärt sind |
| Rollende statt gleitender Stützen (Kugel- oder Allseitenrollen) | nicht betrachtet | Das Rohr dreht und fährt, ohne zu gleiten | **übernommen** in A' und B' |
| Luftlager-Prisma | Idee im Morph. Kasten | berührungsfrei, Druckluft vorhanden | möglich als Stütze, Schwingung durch Luftstrom offen [S] |
| Taktil (Messschraube, Messtaster) | PH 5.3 berührungslos | Kratzer über 3 m Länge, Verformung dünner Wände | **bleibt ausgeschlossen**, nur als Referenz für Normal und GRR-Studie |
| Pneumatischer Messring | nicht betrachtet | berührungslos, aber kleiner Messbereich und ein Ring je Ø [S] | **ausgeschlossen**, solange es viele Ø gibt |
| Computertomografie, Streifenprojektion, Laserprofil | zu grob, zu langsam | unverändert | **bleibt ausgeschlossen** |
| Konfokales Sensorpaar | Bereich und Versatz kritisch | Einzelwert-Rauschen unter der NiTi-Schwelle [S] | Ersatz für Lesart L1, Umrüsten je Ø |

## 5. Konzepte A bis E

Alle Varianten: Einlegen von Hand, Rohrtyp am Bedienpanel wählen, Stufendorn als Normal (außer B), i.O./n.i.O. in zwei Ablagen.

**A' (überarbeitet), Rohr dreht, Sensor fährt.** Wie bisher, aber P = 4 mm statt 2 mm (750 U/min bei 50 mm/s, mit LS-9030 für NiTi etwa 220 U/min bei 14,7 mm/s) [R]. Alle Stützen sind frei laufende Kugel- oder Allseitenrollen, auch die mitfahrende. Das Rohr rollt dann nur ab und gleitet nirgends. Die Stützen klappen vor dem Schlitten weg. Offen: Torsion über 3 m, Schlag durch Krümmung.

**B' (überarbeitet), wie A' mit 2-Achs-Kopf.** Halbe Drehzahl, doppelt so viele Abtastungen je Klasse. Mit LS-9030D für NiTi 29 mm/s, also 102 s Messfahrt [R]. Offen: volle Rate je Achse [A], Abgleich der Achsen gegeneinander.

**C' (überarbeitet), Rohr steht, Ring dreht und fährt.** Wie bisher. Die Stützen stehen enger (etwa alle 100 mm, rund 30 Stück), damit beim Abheben einer Stütze 200 mm frei bleiben: Durchhang dann etwa 0,4 mm statt 2 mm [R]. Ring mit Schleifring, 750 U/min bei 50 mm/s, mit zwei Sensoren auf dem Ring 375 U/min.

**D (neu), Durchlauf mit feststehender Messstation.** Das Rohr liegt auf festen Rollenböcken und wird von einem Greiferschlitten am Ende axial durch einen feststehenden drehenden Messring gezogen. Es dreht sich nicht. Die Rollen rollen in Längsrichtung ab. Direkt vor und hinter dem Ring stehen feste Stützen, die Lage an der Messstelle ändert sich nicht. Länge etwa 7 m. Offen: das gegriffene Ende (einige cm) misst der Ring nicht, außer ein zweiter Greifer übernimmt. Schleifring wie bei C.

**E (neu), telezentrische Kamera, Rohr dreht langsam.** Keyence TM-X5040: Sichtfeld Ø 40 mm, hochgenau Ø 26 mm, Genauigkeit ±1 µm [DB]. Ein Bild misst den Ø an allen Stellen über etwa 24 mm Länge [R]. Damit jede Stelle 180° sieht, reicht bei 50 mm/s eine Drehzahl von etwa 63 U/min. Jede Stelle wird dabei in 12 bis 19 Bildern erfasst (25 bis 40 Bilder/s [S]). Jeder Querschnitt liegt in einer Ebene, ein Helixfenster gibt es nicht. Aufbau wie A' (Kamera fährt, Rohr dreht in Rollen). Offen: Streuung je Bild an einem kurzen Kantenstück, Bildrate im Vollbild, ob die Steuerung viele Ø je Bild ausgibt.

### 5.1 Punkte

Kriterien, Stufen und Gewichte wie im Cockpit (K1 20 %, K2 und K3 je 16,7 %, K9 13,3 %, K4 und K6 je 10 %, K7 und K8 je 5,6 %, K5 und K10 je 1,1 %). Szenario 1: Sensor wie LS-9030, L_w 2 mm, K 8, Vorschub so gewählt, dass die %GRR gerade passt. Szenario 2: Sensor mit σ_e ≤ 0,7 µm bei 50 mm/s. Taktzeit mit 40 s Einlegen und Entnehmen [A].

| Kriterium | A' | B' | C' | D | E |
|---|---|---|---|---|---|
| K1 %GRR-Reserve (S1 / S2) | 1 / 4 | 1 / 4 | 1 / 4 | 1 / 4 | 1 vorläufig / 4 |
| K2 Formerfassung | 4 | 4 | 4 | 4 | 4 |
| K3 Oberfläche | 1 | 1 | 4 | 3 | 1 |
| K4 Taktzeit (S1 / S2) | 1 / 3 | 2 / 3 | 1 / 3 | 1 / 3 | 3 / 3 |
| K5 Länge | 4 | 4 | 4 | 1 | 4 |
| K6 Einlegen | 2 | 2 | 3 | 3 | 2 |
| K7 Eigenentwicklung | 1 | 1 | 1 | 2 | 2 |
| K8 Wartung | 2 | 2 | 2 | 2 | 2 |
| K9 Kalibrierung | 3 | 2 | 3 | 3 | 3 |
| K10 Beschädigung | 1 | 1 | 1 | 1 | 1 |
| **Erfüllung S1** | **49 %** | **48 %** | **64 %** | **60 %** | **55 %** |
| **Erfüllung S2** | **69 %** | **66 %** | **84 %** | **80 %** | **70 %** |

Zum Vergleich der Stand im Cockpit: A 46 %, B 46 %, C 69 %.

Begründungen in Kürze:

- K3: A', B' und E steigen von 0 auf 1, weil keine Stütze mehr gleitet. Bei E dreht das Rohr nur etwa ein Zwölftel so oft wie bei A' (63 statt 750 U/min). Die Stufen bilden das nicht ab. D bekommt 3 („axialer Vorschub auf Rollen“).
- K4: E erreicht 50 mm/s auch mit dem jetzigen Wissen, wenn die Kamera die Rauschgrenze hält. Darum steht dort in S1 eine 3.
- K5: D braucht etwa 7 m. Der Platz ist zwar unbegrenzt, die Stufen werten aber über 7 m mit 0 und bis 7 m mit 1.
- K7: D braucht nur eine Sonderbaugruppe (den Ring). Feste Rollenböcke und ein Greiferschlitten sind Serienteile. E braucht keine mitfahrende Stütze, weil die Kamera 10 bis 20 mm Schärfentiefe hat [DB].
- K9: einheitlich Stufendorn (3). B' bleibt bei 2, weil die Achsen gegeneinander abgeglichen werden müssen.

### 5.2 Was die Punkte nicht zeigen

- **Lage an der Messstelle:** Bei D ist sie über die ganze Fahrt gleich, bei A', B', C' und E wechselt sie mit jeder Stütze, die vorbeiklappt. Das betrifft K1 über den Mechanikanteil, steckt aber in keiner Stufe.
- **Termin:** C' braucht zwei bewegte Sonderbaugruppen, die aufeinander abgestimmt sein müssen (fahrender Ring und 30 abhebende Stützen). Bis zur Konstruktionsfreigabe am 15.01.2027 sind es fünf Wochen mit Feiertagen. D ist einfacher zu konstruieren.
- **Drehender Ring (C', D):** Einen Keyence-Kopf mit 375 bis 750 U/min zu drehen, mit Schleifring für Strom und Signal, hat keine bekannte Serienlösung. Ausweg: zwei bis drei Messachsen auf dem Ring und Schwenken um ±90° bzw. ±60° statt Drehen, bei langsamerem Vorschub. Das muss Keyence beurteilen (Kabel, Beschleunigung).

## 6. Empfehlung

1. **Konzept D als Vorzugsvariante**, C' als Alternative. Nach Punkten liegt D 4 Prozentpunkte hinter C'. Der Unterschied kommt aus K3 (3 gegen 4) und K5 (Gewicht 1,1 %). D vermeidet dafür die ausweichenden Stützen, die bei C' die Messung an der Messstelle stören und die Konstruktion verlängern. Die Entscheidung zwischen C' und D triffst du mit Paul Baidinger.
2. **Sensor:** Wiederholmessung am Rohr (Abschnitt 9): dieselbe Stelle etwa 30-mal mit der geplanten Mittelung messen. Erst damit wird K1 belastbar.
3. **Rechnung ab jetzt mit L_w = 2 mm und P = 4 mm** (eine Achse). Die Frage p-192 bleibt sinnvoll, ist aber nicht mehr Voraussetzung.
4. **Taktzeit begründen:** 5-min-Grenze mit der Zahl der Rohre je Woche hinterlegen. Bei wenigen Rohren reichen 4 min für NiTi.
5. **E entfällt** (Keyence-Termin 11.12.: TM-X-Reihe für reine Ø-Messung zu teuer). Die Punkte für E bleiben in Abschnitt 5 nur zum Vergleich stehen.

## 7. Belegt, geschätzt, offen

| Aussage | Stand |
|---|---|
| Toleranzen, %GRR-Grenze, Definition Zylinderform, Helix erlaubt, Platz unbegrenzt | belegt [PH], [B] |
| Vorschub 50 mm/s ist Obergrenze, Taktzeit nur Wunsch | belegt (E-005, PH 4.1) |
| Formel, Drehzahlen, Durchhang, Schräglage, Punkte | eigene Rechnung [R], nachvollziehbar mit `neubewertung/Rechnung_Neubewertung_2026-12-11.py` |
| σ_e aller Schattenmikrometer, Streuung je Bild TM-X | Schätzung [S], nicht belegt |
| volle Abtastrate je Achse bei Mehrachsgeräten | Annahme [A] |
| 30 % Mechanikanteil, 40 s Handhabung | Annahme [A] |
| Auslegung „Mittelwerte unzulässig“ | **offen**, wichtigste Frage |
| Prüfumfang, Stückzahl, vorkommende Ø, Raumhöhe | **offen** |

## 8. Fragen

**Paul Baidinger (B)**

- B1. Darf ein Messwert das Mittel eines kleinen Flecks sein (höchstens 0,25 mm lang, 22,5° breit), wenn jeder Fleck einzeln bewertet wird? (PH 2.7, T-007, E-015)
- B2. Wie viele Rohre kommen je Woche, und müssen alle gemessen werden oder reicht eine Stichprobe? (PH 4.1)
- B3. Welche Außendurchmesser kommen tatsächlich vor, und gibt es NiTi-Rohre über Ø 6 mm? (PH 1.3, entscheidet über LS-9006)
- B4. Ist ein Durchlauf mit etwa 7 m Länge im Wareneingang möglich? (T-011)
- B5. Darf NiTi langsamer gemessen werden als Edelstahl (etwa 4 min je Rohr)?

**Simon Hochstuhl, QM (S)**

- S1. Wie B1, dazu: Ist eine GRR-Studie mit lokal gefilterten Werten nach ISO 13485 annehmbar? (T-006)
- S2. Darf die Prüfgrenze um den Rauschanteil enger gesetzt werden (Guard Band)?

**Keyence (K)**

- K1. Wiederholmessung am Rohr Ø 1 mm und 6,35 mm mit Mittelung 256 und 64, je 30 Werte (Abschnitt 9).
- K2. ~~TM-X5040~~ entfällt (Termin 11.12., Kosten).
- K3. Kann ein LS-9030-Kopf auf einem Ring mit 375 U/min drehen oder um ±90° schwenken (Kabel, Schleifring)?
- K4. Ø-Genauigkeit des LS-9030 nach Abgleich mit einem Normal gleichen Durchmessers.

**Janek (J)**

- J1. Was hat Keyence sonst noch gesagt (Abschnitt 9)?
- J2. ~~P-Grenze im GRR-Rechner~~ erledigt (Rechner ohne 2-mm-Grenze, 11.12.). Offen: L_w als eigenes Feld?
- J3. Sollen D und E als Varianten ins Cockpit (Postfach-Vorschlag)?

## 9. Nachtrag: Keyence-Termin 11.12.2026 (Bericht Janek)

Was der Vertreter gesagt hat, nach Janeks Gedächtnis:

- Die 2048-fache Mittelung im Datenblatt lässt sich herunterstellen. Je weniger gemittelt wird, desto größer die Streuung. Das entspricht der Rechnung in Abschnitt 3: σ sinkt mit √N.
- Die Wiederholgenauigkeit im Datenblatt (±0,1 µm) ist pessimistisch angegeben. Real ist sie meist besser. Eine Zahl hat er nicht genannt.

### Was sich ändert

Die Empfehlung bleibt (D vor C'). σ_e bleibt eine Schätzung [S], bis Messwerte vorliegen. Zwei Punkte werden klarer:

**1. Die Frage an Baidinger lässt sich in Keyence-Begriffen stellen.** Die Mittelung im Sensor fasst N aufeinanderfolgende Abtastungen zusammen. Bei drehendem Rohr ist das genau der „Fleck“ aus Abschnitt 3.3: Länge = v · N / f, Winkel = 360° · (v / P) · N / f [R].

| Einstellung | N | Zeit | Länge des Flecks | Winkel des Flecks |
|---|---|---|---|---|
| 14,7 mm/s, P 4 mm | 256 | 16 ms | 0,24 mm | 21° |
| 50 mm/s, P 4 mm | 256 | 16 ms | 0,8 mm | 72° (zu breit) |
| 50 mm/s, P 10 mm | 256 | 16 ms | 0,8 mm | 29° |

Für die NiTi-Form braucht der LS-9030 mit σ_e 2,3 µm etwa N = 270 [R], also die Stufe 256. Die Frage an Baidinger lautet damit: „Wie viele Abtastungen darf der Sensor zu einem Messwert mitteln? Bei 256 sind das 0,24 mm Rohrlänge und 21° Umfang.“ Länge und Winkel gehören zur Frage dazu, sonst ist die Zahl N ohne Bedeutung.

**2. Die Steigung P und der Abstand der Messpunkte.** Seit p-191 ist ein Messpunkt eine Abtastung. Zwei Abtastungen liegen v / f auseinander, bei 50 mm/s also 3,1 µm, egal wie groß P ist. P bestimmt etwas anderes: Nach wie viel Millimetern dieselbe Richtung wieder gemessen wird. Bei einer Achse ist das P / 2, bei P = 4 mm also alle 2 mm. Für Baidinger heißt die zweite Frage deshalb: „Über welche Länge darf ein Formwert (Ø max − Ø min) gebildet werden?“ Bestätigt sind 2 mm (T-018). Daraus folgt P = 4 mm.

**3. Ist das Datenblatt pessimistisch, wird es schnell besser.** Vorschub für die NiTi-Form mit dem LS-9030 (2-mm-Fenster, K 8, 30 % Mechanik) [R]:

| σ_e | nötige Mittelung N | v max | Messfahrt 3 m |
|---|---|---|---|
| 2,3 µm (Rückrechnung Datenblatt) | 272 | 14,7 mm/s | 204 s |
| 1,5 µm | 116 | 34,6 mm/s | 87 s |
| 1,25 µm | 80 | 50 mm/s | 60 s |
| 1,0 µm | 51 | 50 mm/s | 60 s |

Ab σ_e ≤ 1,25 µm, also etwa halb so viel wie die Rückrechnung, schafft der LS-9030 die NiTi-Form bei 50 mm/s mit dem bestätigten 2-mm-Fenster. Dann steigen in Szenario 1 alle Konzepte bei K4 auf 3. Ob das zutrifft, zeigt nur die Probemessung.

### Weitere Punkte aus dem Termin (Janek, 11.12.)

- Teilnehmer: Janek, Keyence-Vertreter, Simon Hochstuhl. Paul Baidinger war nicht dabei. Hochstuhl hat zu Mittelung und Toleranzen nichts gesagt. Die Fragen B1 bis B5 und S1, S2 sind damit weiter offen.
- Der Vertreter hat vor Ort ein Rohr einmal gemessen, Ergebnis laut Janek „okay“. Zahlen und Wiederholungen gibt es nicht.
- Zur Streuung bei weniger Mittelung konnte er nur sagen, dass sie schlechter wird, nicht wie stark.
- Die TM-X-Reihe wurde besprochen und aus Kostengründen verworfen: Sie kann mehr als den Ø, gebraucht wird nur der Ø. **Konzept E entfällt damit.**

### Was jetzt noch fehlt

Eine einzelne Messung zeigt, dass der Sensor das Rohr misst. Sie zeigt nicht, wie stark der Wert streut, und genau das verlangt PH 2.6 (%GRR). Die Streuung einer einzelnen Abtastung brauchen wir tatsächlich nicht. Es reicht die Streuung **bei der Mittelung, die wir später einstellen**. Dafür genügt ein einfacher Versuch [R]:

1. Rohr fest einlegen, nicht drehen.
2. Mittelung am LS-9030 auf 256 stellen (und zum Vergleich 64).
3. Dieselbe Stelle 30-mal hintereinander messen und die Werte notieren.
4. Aus den 30 Werten die Standardabweichung σ bilden. Ziel für die NiTi-Form: σ ≤ 0,14 µm bei 256 (mit 30 % Mechanikanteil).

Das kann Keyence beim Angebot oder Hochstuhl mit einem Leihgerät machen. Der Versuch ersetzt die Rückrechnung aus dem Datenblatt.

### Stand im Postfach (11.12., nach Janeks Durchsicht)

KI-Logbuch p-197 übernommen (k-022). Vorkommende Ø p-199 übernommen (t-014). Prüfumfang p-198 und Probemessung p-200 hat Janek verworfen. Die Wiederholmessung oben ist deshalb nur ein Vorschlag in diesem Papier, kein Postfach-Eintrag.
