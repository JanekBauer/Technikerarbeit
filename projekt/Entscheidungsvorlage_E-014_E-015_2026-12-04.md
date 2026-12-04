# Entscheidungsvorlage E-014 und E-015 (Helixabtastung)

Stand 04.12.2026 · KI (Claude Code) · Vorbereitung, keine Festlegung. Entscheiden: Janek mit Paul Baidinger, E-015 zusätzlich mit Simon Hochstuhl (QM).

Grundlagen: PH V0.7 (Anf. 2.1–2.7, 3.3, 3.4), T-007 („Keine Mittelung, jede Messung ist ihr eigener Wert“), T-015 und T-018 (Helix erlaubt, Messpunkt höchstens alle 2 mm), E-005 (Vorschub max. 50 mm/s), `projekt/Analyse_Projektstand_Helix_2026-12-04.md` (Abschnitt 5) und der Recherchebericht `projekt/reports/Helixmessung Rohre Vorbereitung.md`.

Kennzeichnung der Zahlen: **[DB]** Datenblattwert (aus Suchauszügen, gegen das Original noch prüfen), **[R]** eigene Rechnung, **[S]** eigene Simulation.

## 1. E-015: Wie wird ein Messpunkt (eine Steigung P) ausgewertet?

### Ausgangslage

Ein Schattenmikrometer misst je Abtastung einen Zweipunkt-Durchmesser. In einer Steigung P = 2 mm fallen bei 50 mm/s und 16 kHz (Keyence LS-9000) 640 Einzelwerte an **[R]**. Nach T-007 ist jeder Einzelwert ein eigener Messwert. Dann gilt je Messpunkt:

- Ø: jeder Einzelwert liegt in der Toleranz (± 13 µm, Anf. 2.3/2.4).
- Zylinderform: Ø max − Ø min über alle Einzelwerte der Steigung (Anf. 2.1/2.2).

### Rauschanteil in der Spannweite

Die Spannweite von n Werten wächst mit n, auch wenn das Rohr ideal rund ist. Mittlere Spannweite reinen Rauschens **[S]**:

| Werte je Messpunkt n | 5 | 36 | 60 | 640 | 2560 |
|---|---|---|---|---|---|
| Spannweite (Mittel) | 2,3 σ | 4,2 σ | 4,6 σ | 6,2 σ | 7,0 σ |

Streuung σ der Einzelabtastung: Nur Aeroel nennt sie (XLS13XY/1500: ± 0,75 µm (2σ) bei Ø ≤ 3 mm, ± 1,5 µm über 3 mm **[DB]**). Keyence, Mitutoyo und Micro-Epsilon nennen nur Werte nach starker Mittelung. Mit √N zurückgerechnet **[R]**:

| Sensor | σ Einzelabtastung | n je 2 mm bei 50 mm/s | Rauschanteil an Ø max − Ø min |
|---|---|---|---|
| Keyence LS-9030 (16 kHz) | ≈ 2,25 µm **[R]** | 640 | ≈ 14 µm **[R]** |
| Keyence LS-9006D (16 kHz) | ≈ 0,7 µm **[R]** | 640 | ≈ 4,4 µm **[R]** |
| Aeroel XLS13XY/1500, Ø ≤ 3 mm | 0,375 µm **[DB]** | 60 | ≈ 1,7 µm **[R]** |
| Aeroel XLS13XY/1500, Ø > 3 mm | 0,75 µm **[DB]** | 60 | ≈ 3,5 µm **[R]** |

Grenze NiTi: 10 µm (Anf. 2.1). Mit dem LS-9030 wäre ein NiTi-Rohr voraussichtlich allein durch das Rauschen n.i.O. (Abschätzung, nicht gemessen). Ein runder Ø-1-mm-Prüfstift würde mit dem LS-9030 eine „Zylinderform“ von etwa 14 µm zeigen.

Einschränkungen:
- Aeroel-Geräte mit 1500 Hz mitteln laut Datenblatt fest über mindestens 12 Abtastungen **[DB]**. Ob ein echter Einzelwert ausgegeben werden kann, ist offen (Herstellerfrage).
- Die √N-Rückrechnung setzt weißes Rauschen voraus. Das bestätigt nur Aeroel.

### Optionen

a) **Spannweite aller Einzelwerte** (T-007 wörtlich). Braucht einen Sensor mit σ ≤ etwa 0,3 µm je Einzelabtastung oder wenige Werte je Steigung. Folge: Sensorwahl sehr eng.

b) **Spannweite über Winkelklassen** (z. B. 36 Klassen zu 5°, je Klasse ein Wert aus den Einzelwerten dieser Klasse). Das Rauschen sinkt, aber es ist eine Mittelung innerhalb eines Messpunkts. Folge: T-007 müsste für diesen Fall präzisiert werden (mitteln nur innerhalb einer Winkelklasse, nie über Messpunkte).

c) **Ausgleichsrechnung je Steigung** (Ø-Verlauf über dem Winkel als Kurve 2. Ordnung angepasst, Zylinderform aus der Kurve). Rauschfest, aber ebenfalls eine Mittelung und schwerer zu erklären.

Vorschlag: Paul Baidinger und Simon Hochstuhl fragen, ob b) mit T-007 vereinbar ist. Falls nein, gilt a), und die Sensorauswahl muss die Einzelabtastung prüfen (Herstellerfrage 1 in `projekt/Entwurf_Herstellerfragen_V2_Helix_2026-12-04.md`).

### Fragen an Paul Baidinger und Simon Hochstuhl

1. Gilt „jede Messung ist ihr eigener Wert“ (T-007) auch für die Einzelabtastungen innerhalb einer Steigung P, oder darf innerhalb einer Winkelklasse eines Messpunkts gemittelt werden?
2. Wird die Zylinderform je Messpunkt (Steigung P) gebildet oder über mehrere Messpunkte? Bisher: je Querschnitt (T-013), Messpunkt = Steigung P (Janek, 04.12.2026).
3. Darf ein bekannter Rauschanteil bei der Bewertung berücksichtigt werden (Messunsicherheit nach VDA 5), oder zählt der gemessene Wert ohne Abzug?

## 2. E-014: Was dreht sich bei der Helix?

### Optionen

| | b) Rohr dreht, Kopf steht | c) Fester Mehrachskopf (2–4 Achsen), keine Drehung | d) Kopf schwenkt ±90°, Rohr dreht nicht |
|---|---|---|---|
| Winkelabdeckung je Messpunkt | volle 180° | 2–4 feste Richtungen | volle 180° |
| Erfasst Ovalität vollständig | ja | 2 Achsen 0–100 %, 3 Achsen ≥ 75 %, 4 Achsen ≥ 71 % **[R]** | ja |
| Drehzahl bei 50 mm/s, P = 2 mm | 750 U/min (180°) bzw. 1500 U/min (360°) **[R]** | entfällt | 12,5 Schwenks/s (6,25 Hz) **[R]** |
| Stützabstand für Durchhang ≤ 0,1 mm | Ø 1 mm: etwa 150 mm, also rund 20 Stützen bei 3 m **[R]** | wie b), aber ohne Drehung | wie c) |
| Belastung der Oberfläche (Anf. 3.3) | Gleiten oder Rollen an jeder Stütze, über die ganze Länge | nur Vorschub | nur Vorschub |
| Marktangebot für Ø 1–6,5 mm | Drehantrieb Eigenbau, Sensor Standard | Serie: Zumbach ODAC 13TRIO, Sikora LASER 2010 T, Beta LaserMike AccuScan 6012 **[DB]** | keine Serie gefunden, Eigenbau |
| Risiken | Schlagen des langen Rohrs, Mitnahme, Verdrehen über 3 m | Ovalität wird unterschätzt | Masse und Dynamik des Kopfs, Kabelführung |

Hinweise aus der Recherche:
- Stand der Technik für Medizinrohre ist ein fester 4-Achsen-Kopf mit Durchlauf (Option c). Er erfüllt eine Zylinderform-Toleranz von 10 µm nur mit Abschlag (≥ 71 % der wahren Ovalität **[R]**).
- Ungerade Oberwellen (Dreieck, 5 Bögen) sind für jede Zweipunktmessung unsichtbar, auch mit Drehung. Für Anf. 2.1 ist das unkritisch, weil die Spezifikation die Zylinderform als Ø max − Ø min definiert (E-007).
- Für Ø max − Ø min reichen 180° Drehung je Messpunkt. Ein Schwenkkopf mit ±90° braucht deshalb keinen Schleifring.

### Fragen an Paul Baidinger

1. Darf das Rohr während der Messung gedreht werden, obwohl es dabei an 10 bis 20 Stützen über die ganze Länge rollt oder gleitet (Anf. 3.3)?
2. Ist ein Ausweichen auf einen festen Mehrachskopf (Option c) zulässig, wenn der Nachweis der Ovalität mit Abschlag erfolgt?
3. Darf der Vorschub für eine Schwenklösung (Option d) unter 50 mm/s liegen? Die Taktzeit ist Wunschanforderung (Anf. 4.1).

Vorschlag: Erst E-015 klären, weil die Sensorwahl die Drehzahl mitbestimmt. Für die Variantenauswahl am 11.12. alle drei Optionen bewerten, mit dem Kriterium „Belastung der Rohroberfläche durch Relativbewegung“ (`projekt/Entwurf_Bewertungskriterien_PH-V0.7_2026-12-04.md`).

## 3. Platzbedarf je Option (für T-011)

Grobe Länge der Anlage, ohne Bedienraum **[R]**:

| Option | Ablauf | Länge |
|---|---|---|
| Rohr läuft durch festen Kopf (b, c, d mit Vorschub des Rohrs) | Rohr muss vollständig vor und hinter dem Kopf Platz haben | etwa 2 × 3 m + Kopf ≈ 6,5 m |
| Kopf fährt am liegenden Rohr entlang (c, d) | Rohr liegt, Kopf fährt 3 m | etwa 3 m + Kopf und Überlauf ≈ 3,5 m |

Bei „Kopf fährt“ müssen die Stützen beim Vorbeifahren ausweichen. Das ist bei 10 bis 20 Stützen eine eigene Konstruktionsaufgabe.
