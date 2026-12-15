# Konzepte A bis C mit Steigung P ≥ 2 mm neu gerechnet

Stand 15.12.2026 · KI (Claude Code) · Arbeitspapier, keine Festlegung. Gerechnet ohne √2.

Kennzeichnung: **[R]** eigene Rechnung · **[S]** Schätzung · **[A]** Annahme · **[B]** Aussage Betrieb.

## 1. Screenshot nachgerechnet

Eingaben: LS-9030, σ_e 2,3 µm [S], f 16 000/s, T 10 µm (NiTi-Form), P 10 mm, v 50 mm/s, K 10, Grenze 10 %, Sensoranteil 100 %.

- k = f · P / (v · K) = 16 000 · 10 / (50 · 10) = **320** Abtastungen je Winkelklasse
- %GRR = 6 · 2,3 / (10 · √320) = **7,7 %**
- nötig: k = (6 · 2,3 / (0,1 · 10))² = **190,4**, Reserve 320 / 190,4 = **1,68**
- v max = 16 000 · 10 / (190,4 · 10) = **84 mm/s**

Der Rechner rechnet richtig. Alle vier Werte stimmen mit dem Screenshot überein [R].

## 2. Worauf es ankommt: P und Formwert-Länge L_w

Der Rechner zählt alle Abtastungen einer ganzen Umdrehung zu einem Formwert. Mit P = 10 mm heißt das: Ein Wert der Zylinderform (Ø max − Ø min) wird über **10 mm Rohrlänge** gebildet.

Die %GRR hängt nicht an P, sondern an dieser Länge L_w (Neubewertung 11.12., Abschn. 3.1):

    %GRR = 6 · σ_e / (T · √k)      k = z · f · L_w / (v · K)

P darf größer als 2 mm sein (p-191). Damit ein Fenster alle Richtungen sieht, muss aber gelten: P ≤ 2 · L_w · z.

- Bestätigt ist L_w = 2 mm (T-018 [B]). Dann ist bei einer Achse P höchstens 4 mm. Ein größeres P lässt Richtungen aus (K2 sinkt) und verbessert die %GRR nicht.
- 10 mm sind nicht bestätigt. Das ist die offene Aufgabe T-013 „Formwert-Länge bei Paul Baidinger nachfragen“.
- Ein Mittel über 10 mm Länge ist Lesart L3 aus der Neubewertung (Abschn. 3.3): Es mittelt über verschiedene Messorte. Genau das könnte „Mittelwerte unzulässig“ (PH 2.7) verbieten.

Im Rechner gilt deshalb: Für P den Wert L_w eintragen, nicht die echte Steigung. Mit P = 2 zeigt er den bestätigten Stand.

## 3. Ergebnis je Konzept

LS-9030, σ_e 2,3 µm [S], K 10, wie im Screenshot. Taktzeit = Messfahrt 3 m + 40 s Einlegen und Entnehmen [A]. B mit LS-9030D (2 Achsen, volle Rate je Achse [A]). C mit einem Sensor auf dem Ring.

### Fall I: Formwert über 2 mm (bestätigter Stand)

| Konzept | %GRR bei 50 mm/s | Vorschub für 9 % | Reserve dabei | Taktzeit | 10 % erfüllt | K1 | K4 | Erfüllung (heute) |
|---|---|---|---|---|---|---|---|---|
| A (1 Achse) | 17,3 % | 13,6 mm/s | 1,23 | 4,3 min | nur langsam | 2 | 1 | 46 % (46 %) |
| B (2 Achsen) | 12,2 % | 27,2 mm/s | 1,23 | 2,5 min | nur langsam | 2 | 2 | 49 % (46 %) |
| C (1 Sensor) | 17,3 % | 13,6 mm/s | 1,23 | 4,3 min | nur langsam | 2 | 1 | 69 % (69 %) |

Bei 50 mm/s erreicht kein Konzept die 10 %. Grenze 10 % genau: A und C 16,8 mm/s, B 33,6 mm/s [R].

### Fall II: Formwert über 10 mm (nur wenn Baidinger zustimmt)

| Konzept | %GRR bei 50 mm/s | v max | Reserve | Taktzeit | 10 % erfüllt | K1 | K4 | Erfüllung (heute) |
|---|---|---|---|---|---|---|---|---|
| A (1 Achse) | 7,7 % | 84 mm/s | 1,68 | 1,7 min | ja | 2 | 3 | 51 % (46 %) |
| B (2 Achsen) | 5,5 % | 168 mm/s | 3,36 | 1,7 min | ja | 3 | 3 | 56 % (46 %) |
| C (1 Sensor) | 7,7 % | 84 mm/s | 1,68 | 1,7 min | ja | 2 | 3 | 74 % (69 %) |

Übrige Punkte wie im Cockpit (A und B je 46 %, C 69 %). Gewichte: K1 20 %, K4 10 %.

Drehzahl bei 50 mm/s mit 10-mm-Fenster: 150 U/min (1 Achse) statt 750 U/min mit 2 mm. Das entlastet Stützen und Ring, steckt aber in keiner Bewertungsstufe.

## 4. Was das heißt

1. **Die Rangfolge bleibt:** C vor B vor A. P ändert K1 und K4 bei allen Konzepten gleich. Nur B gewinnt etwas, weil zwei Achsen k verdoppeln.
2. **Die 7,7 % gelten nur mit 10-mm-Fenster.** Ohne Zustimmung von Baidinger (T-013) bleibt es bei Fall I: NiTi mit etwa 14 bis 17 mm/s, Edelstahl mit 50 mm/s.
3. **Mechanik:** Die 7,7 % sind der Sensor allein. Nimmt die Mechanik ihre 30 % der Varianz [A] voll in Anspruch, steigt die Gesamt-%GRR auf etwa 9,5 % (K1 = 1). Mit Sensoranteil 70 % zeigt der Rechner die Grenze 8,4 %.
4. **σ_e 2,3 µm ist eine Rückrechnung aus dem Datenblatt [S].** Keyence nennt das Datenblatt „pessimistisch“, ohne Zahl. Ab σ_e ≤ 1,25 µm reicht schon das 2-mm-Fenster bei 50 mm/s (K 8).

Vorschlag: Die Cockpit-Punkte erst ändern, wenn T-013 beantwortet ist. Bis dahin gilt Fall I. Im Gespräch mit Baidinger (Vorlage f-014) beide Fragen zusammen stellen: Fensterlänge (2, 5 oder 10 mm) und Mittelung im Fenster.

## 5. Annahmen prüfen

| Annahme | Stand | Wo klären |
|---|---|---|
| Formwert über 10 mm zulässig | offen | T-013, Paul Baidinger |
| Mittel über das Fenster zulässig (PH 2.7) | offen | Gespräch Baidinger und Hochstuhl (f-014) |
| σ_e LS-9030 = 2,3 µm | Schätzung | Wiederholmessung 30× an einer Stelle mit Mittelung 256 |
| LS-9030D liefert 16 000/s je Achse | Annahme | Keyence |
| K = 10 Winkelklassen reichen | selbst gesetzt | Neubewertung nutzte K 8 |
| 30 % der Varianz für die Mechanik | Annahme | nach Aufbau messen |
| 40 s Einlegen und Entnehmen | Annahme | Ablauf am Muster |
