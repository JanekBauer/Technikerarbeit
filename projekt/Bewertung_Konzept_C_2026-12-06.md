# Bewertung Konzept C (Rohr steht, Messkopf-Ring dreht)

Stand 06.12.2026 · KI (Claude Code) · Vorschlag, keine Festlegung. Aufgabe T-012 („Konzept C mit Punkten bewerten“).

Grundlagen: Kriterien, Stufen und Gewichte aus `projekt/Entwurf_Bewertungskriterien_PH-V0.7_2026-12-04.md` (eingetragen unter Werkzeuge, Bewertung). Beschreibung von Konzept C in `cockpit/daten/tools.json` (Variantenauswahl). Rauschschwellen aus dem Fragenkatalog für den Herstellertermin (V1 f-010 vom 04.12., V2 vom 06.12.2026 mit denselben Schwellen). Rauschwerte aus `projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`.

Kennzeichnung: **[DB]** Datenblattwert, **[R]** eigene Rechnung, **[A]** Annahme.

## 1. Punkte

Janek hat am 04.12.2026 im Cockpit schon Punkte für Konzept C eingetragen. Die Tabelle stellt sie neben den Vorschlag.

| Nr. | Kriterium | Gewicht | Cockpit (Janek) | Vorschlag KI | Begründung |
|---|---|---|---|---|---|
| K1 | Reserve %GRR | 20,0 % | 1 | 1 (vorläufig) | Hängt am Sensor, nicht am Konzept. Mit dem LS-9030 bei 4 000/s wäre es 0 = K.-o. (Abschnitt 2). Die 1 gilt wie bei A und B als gemeinsame Annahme bis zu den Herstellerantworten am 11.12. |
| K2 | Vollständigkeit der Formerfassung | 16,7 % | 4 | 4 | Ring dreht 180° je Messpunkt, damit 100 % (Hinweis zu K2). |
| K3 | Belastung der Oberfläche | 16,7 % | 4 | 4 | Rohr steht, keine Relativbewegung an den Auflagen. Gilt nur, wenn die Stützen vor dem Ring senkrecht abheben und nicht gleiten (Abschnitt 3). |
| K4 | Taktzeit | 10,0 % | 3 | 3 | Messung 60 s bei 50 mm/s (E-005), dazu Einlegen, Spannen, Entnehmen. ≤ 2 min erreichbar [A]. |
| K5 | Platzbedarf | 1,1 % | 4 | 4 | Kopf fährt am liegenden Rohr, etwa 3,5 m (Entscheidungsvorlage, Abschn. 3) [R]. |
| K6 | Einlegen | 10,0 % | 3 | 3 | V-Prisma führt das Rohr. Der Ring muss dafür am Ende geparkt sein, das Rohrende fährt dann in den Ring. |
| K7 | Eigenentwicklungsanteil | 5,6 % | 2 | **1** | Zwei Sonderbaugruppen: der drehende Ring mit Sensor (Kabel oder Schleifring bei 750 U/min) und die Stützen, die vor dem Ring ausweichen. Bei Ø 1 mm sind das rund 20 Stützen über 3 m [R]. |
| K8 | Wartung und Verschleiß | 5,6 % | 3 | **2** | Ringlager, Schleifring oder bewegtes Kabel und die Stützenantriebe sind Verschleißteile, die laufend bewegt werden. Ob nach einem Tausch neu justiert werden muss, ist offen. |
| K9 | Kalibrier- und Nachweisaufwand | 13,3 % | 3 | 3 | Ein Stufendorn ist ein Normal mit mehreren Ø. Für Ø max − Ø min ist kein Winkelnormal nötig (Analyse Helix, Abschn. 5.2). |
| K10 | Beschädigung erkennbar | 1,1 % | 1 | 1 | Ein Schattenmikrometer erkennt nur grobe Fehler. |

Ergebnis [R]:

| | A | B | C (Cockpit) | C (Vorschlag) | C mit K1 = 0 |
|---|---|---|---|---|---|
| Nutzwert (0–4) | 2,08 | 1,80 | 2,87 | 2,76 | 2,56 |
| Erfüllung | 52 % | 45 % | 72 % | 69 % | 64 %, aber K.-o. |

Konzept C bleibt auch mit dem Vorschlag klar vor A und B. Den Ausschlag geben K3 (Oberfläche) und K9.

## 2. K1 und die Rauschschwellen

### Schwellen

Aus dem Fragenkatalog, Rechnung %GRR = 6 · σ / T für die Zylinderform:

| Grenze | Edelstahl (T = 25 µm) | NiTi (T = 10 µm) |
|---|---|---|
| 4 Punkte (≤ 5 %) | σ ≤ 0,21 µm | σ ≤ 0,08 µm |
| 3 Punkte (≤ 7 %) | σ ≤ 0,29 µm | σ ≤ 0,12 µm |
| 2 Punkte (≤ 9 %) | σ ≤ 0,38 µm | σ ≤ 0,15 µm |
| 1 Punkt (≤ 10 %) | σ ≤ 0,42 µm | σ ≤ 0,17 µm |

Mit einem Mittelwert aus N Abtastungen je Winkelklasse (nur wenn E-015 Option b gilt) darf σ einer Einzelabtastung um √N größer sein.

### LS-9030 bei 4 000 Abtastungen/s in Konzept C

- σ der Einzelabtastung bei 16 000/s: etwa 2,26 µm (±0,1 µm als ±2σ bei 2048-facher Mittelung [DB], mit √2048 zurückgerechnet [R]).
- Bei 4 000/s: etwa 1,13 µm, wenn das Rauschen mit der vierfachen Belichtungszeit um √4 sinkt [A]. Ob das stimmt, ist Herstellerfrage 2a.
- Konzept C dreht 180° je 2 mm, also 750 U/min bei 50 mm/s. Je 2 mm fallen 160 Abtastungen an, je 5°-Klasse etwa 4,4 [R]. (Der Fragenkatalog nennt „etwa 4 Werte je 10°-Klasse“; das gilt für 360° je 2 mm, bei 180° sind es etwa 9.)

| Auswertung | σ des Werts | Edelstahl %GRR | NiTi %GRR | K1 |
|---|---|---|---|---|
| ohne Mittelung (T-007 wörtlich) | 1,13 µm | ≈ 27 % | ≈ 68 % | 0 = K.-o. |
| Winkelklassen 5°, N ≈ 4,4 (E-015 b) | 0,54 µm | ≈ 13 % | ≈ 32 % | 0 = K.-o. |

Bei 16 000/s und 5°-Klassen kommt derselbe Wert heraus (0,54 µm), weil dann 18 Werte je Klasse anfallen [R]. Die Abtastrate ändert am Ergebnis nichts, solange das Rauschen weiß ist.

Damit Konzept C mit 1 Punkt besteht, braucht der Sensor bei 5°-Klassen (N = 4) ein Einzelabtastrauschen von höchstens 0,83 µm für Edelstahl und 0,33 µm für NiTi [R]. Für 2 Punkte: 0,75 µm bzw. 0,30 µm (Fragenkatalog). Der LS-9030 liegt nach der Rückrechnung bei 1,13 µm und reicht für keinen der beiden Werkstoffe.

Das gilt für A und B genauso, weil alle drei Konzepte denselben Sensor voraussetzen. K1 trennt die Konzepte deshalb erst, wenn ein Sensor feststeht. Konzeptbedingt hat C bei K1 einen Vorteil: Das Rohr dreht nicht, es gibt keinen Schlag durch Krümmung im Messfeld, und das Längenmesssystem misst ohne Schlupf. Nachteil: Der drehende Ring kann schwingen, und das Rohr liegt je Umdrehung an einer anderen Stelle im Messfeld, wenn Ringachse und Rohrachse nicht genau fluchten.

### Abweichung zwischen zwei Rechnungen

Die Analyse zur Helix (`projekt/Analyse_Projektstand_Helix_2026-12-04.md`, Abschn. 5.3) rechnet die Zylinderform als Differenz zweier Werte mit σ_Diff = √2 · σ. Der Fragenkatalog rechnet ohne √2. Mit √2 sind alle Schwellen um den Faktor 1,41 strenger (NiTi 10 %: 0,12 µm statt 0,17 µm). Die Spannweite vieler Werte wächst zudem mit n (Entscheidungsvorlage E-015). Vorschlag: vor dem 11.12. eine der beiden Rechnungen festlegen, damit die Herstellerantworten an einer Schwelle gemessen werden. **Nachtrag 10.12.2026:** Janek hat festgelegt, dass ohne √2 gerechnet wird (NiTi 0,17 µm, Edelstahl 0,42 µm).

## 3. Neuer Punkt: Ring und feste Stützen

Die Beschreibung von Konzept C nennt „feste Stützstellen im berechneten Abstand“ und einen Ring, der das Rohr umschließt und die Länge abfährt. Beides zusammen geht nicht: Der Ring stößt an jede Stütze. Die Stützen müssen vor dem Ring abheben und hinter ihm wieder anlegen (Entscheidungsvorlage, Abschn. 3). Folgen:

- K3 bleibt nur bei 4, wenn die Stützen senkrecht abheben und das Rohr nicht verschieben.
- Während eine Stütze offen ist, verdoppelt sich die freie Länge neben dem Ring. Durchhang und Lage im Messfeld ändern sich genau an der Messstelle.
- Das ist eine eigene Sonderbaugruppe (K7, K8).

Alternative zum Prüfen: ein offener Ring (C-Form), der um die Stützen herumgreift, oder ein Kopf, der ±90° schwenkt statt dreht. Der Schwenkkopf bräuchte keinen Schleifring (Entscheidungsvorlage, Abschn. 2).

## 4. Offen

1. Herstellerantwort zu Frage 1, 2 und 2a (11.12.): Einzelabtastrauschen des LS-9030 bei 4 000/s. Danach K1 für alle Konzepte neu setzen.
2. E-015: ob Winkelklassen zulässig sind. Ohne das ist K1 mit allen bisher bekannten Sensoren 0.
3. Rechnung mit oder ohne √2 festlegen (Abschnitt 2). Erledigt 10.12.2026: ohne √2.
4. Stützen und Ring: Ausweichen der Stützen in die Beschreibung von Konzept C aufnehmen (Feld „Offene Punkte und Risiken“).
