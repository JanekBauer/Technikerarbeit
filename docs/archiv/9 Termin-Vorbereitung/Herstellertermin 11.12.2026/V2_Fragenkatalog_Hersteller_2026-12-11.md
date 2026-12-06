# Fragenkatalog Sensorhersteller (Helixabtastung), Termin 11.12.2026

Stand 06.12.2026 · KI (Claude Code) · Fassung 2, Entwurf, nicht versendet. Ersetzt Fassung 1 vom 04.12.2026. Grundlage: `projekt/Entwurf_Herstellerfragen_V2_Helix_2026-12-04.md` und `projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`.

Vertraulichkeit: Aus den Rohrspezifikationen nur Größenordnungen nennen (PH V0.7, Kap. 5.2: „Einzelne Daten dürfen sinngemäß verwendet werden“). Werte in [eckigen Klammern] vor dem Versand oder Zeigen freigeben lassen. Die Toleranzen stecken auch in der Schwellentabelle.

Empfänger: Keyence (LS-9006(D), LS-9030(D), Steuerung LS-9501), Aeroel/Marposs (XLS13XY/1500, XLS13XY/480), Micro-Epsilon (optoCONTROL ODC2700-10), Mitutoyo (LSM-501S mit LSM-6200), RIFTEK (RF656).

## Zuerst klären

### Zulässiges Rauschen einer Einzelabtastung

Die Tabelle nennt, wie stark eine einzelne Abtastung ohne Mittelung höchstens streuen darf (Standardabweichung σ). Grundlage ist der Anteil der Messsystemstreuung an der Toleranz, Gage Repeatability and Reproducibility (%GRR) = 6 · σ / T. Die Punkte sind die Stufen des Bewertungskriteriums K1 (`projekt/Entwurf_Bewertungskriterien_PH-V0.7_2026-12-04.md`). Über 10 % %GRR scheidet eine Variante aus (PH 2.6).

| Bewertung K1 | %GRR | Edelstahl, Zylinderform T = [25 µm] | Nitinol (NiTi), Zylinderform T = [10 µm] |
|---|---|---|---|
| 4 Punkte | ≤ 5 % | σ ≤ 0,21 µm | σ ≤ 0,08 µm |
| 3 Punkte | ≤ 7 % | σ ≤ 0,29 µm | σ ≤ 0,12 µm |
| 2 Punkte | ≤ 9 % | σ ≤ 0,38 µm | σ ≤ 0,15 µm |

Toleranzen: Edelstahl 0,025 mm, NiTi 0,010 mm (Spezifikation laut Mail Simon Hochstuhl vom 04.12.2026; NiTi auch PH V0.7 Anf. 2.1). Die Werte müssen am Rohr mit Ø 1 bis 6,5 mm gelten.

Falls der Betrieb eine Mittelung innerhalb einer Winkelklasse zulässt (Entscheidung E-015, offen), darf σ je Einzelabtastung um den Faktor √N größer sein. N ist die Zahl der Werte je Winkelklasse. Annahme: unkorreliertes Rauschen (Frage 2).

| Bewertung K1 | Edelstahl, N = 2 | Edelstahl, N = 4 | NiTi, N = 2 | NiTi, N = 4 |
|---|---|---|---|---|
| 4 Punkte | 0,30 µm | 0,42 µm | 0,12 µm | 0,17 µm |
| 3 Punkte | 0,41 µm | 0,58 µm | 0,17 µm | 0,23 µm |
| 2 Punkte | 0,53 µm | 0,75 µm | 0,21 µm | 0,30 µm |

### Frage 2a (Keyence, LS-9030)

**2a.** Wie ändert sich das Einzelabtastrauschen, wenn die Abtastrate statt 16 000 nur 4 000 Abtastungen/s beträgt (längere Belichtungszeit)? Ist 4 000/s einstellbar, und welche Belichtungszeit gehört dazu?

Grund: Bei 4 000/s und 50 mm/s liefert der LS-9030 160 Werte je 2 mm, also etwa 4 Werte je 10°-Klasse (N = 4 in der Tabelle oben). Ohne Mittelung reicht der LS-9030 bei NiTi voraussichtlich nicht (Abschätzung, `projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`, Abschn. 1).

## Hintergrund für die Hersteller

Im Rahmen einer Technikerarbeit wird eine Messanlage für den Wareneingang konzipiert. Sie misst dünnwandige, blanke Metallrohre (Ø 1 bis 6,5 mm, Länge 1 bis 3 m) berührungslos. Das Rohr dreht sich und wird gleichzeitig vorgeschoben (Helix, Vorschub bis 50 mm/s, bis 1500 U/min). Erfasst werden der Außendurchmesser und die Differenz Ø max − Ø min in Abschnitten von 2 mm Länge. Jede einzelne Abtastung zählt als eigener Messwert, eine Mittelung ist nicht zulässig. Die Formtoleranz liegt bei [Edelstahl 0,025 mm, NiTi 0,010 mm].

## Fragen

**Einzelabtastung**
1. Wie groß ist die Streuung (σ oder ±2σ) einer **einzelnen Abtastung ohne Mittelung** an Ø 1 mm, 3 mm und 6,5 mm? Ihre Datenblattwerte gelten nach Mittelung (Keyence 2048-fach, Mitutoyo 1024-fach).
2. Ist das Rauschen der Einzelabtastungen unkorreliert, sinkt es also mit √N? Gibt es Messreihen dazu?
2a. Siehe „Zuerst klären“.
3. Aeroel: Laut Datenblatt mitteln die 1500-Hz-Geräte fest über mindestens 12 Abtastungen. Lässt sich das abschalten, auch bei Auslösung über den Drehgeber?
4. Gelten die Angaben auch für glänzende Oberflächen (NiTi, Edelstahl, Tantal, Ra < 0,4 µm)?
5. Erreicht Ihr Gerät die Werte aus der Tabelle „Zulässiges Rauschen“ ohne Mittelung? Falls nicht: Über wie viele Abtastungen müsste gemittelt werden?

**Drehendes Rohr**
6. Ist das Gerät für die Messung an einem drehenden Objekt freigegeben (bis 1500 U/min, Umfangsgeschwindigkeit bis etwa 0,5 m/s)? Gibt es Anwendungsbeispiele oder Grenzwerte für Belichtungs- oder Abtastzeit?
7. Wie wirken sich ein seitliches Auswandern des Rohrs um ±0,5 mm im Messfeld und eine Neigung von wenigen Zehntel Grad auf den Messwert aus?

**Auslösung und Zuordnung**
8. Kann jede Einzelabtastung über einen Dreh- oder Längengeber ausgelöst oder mit dessen Zählerstand gekennzeichnet werden? Welche Eingangsfrequenz ist zulässig?
9. Wie groß sind Verzögerung und zeitliche Schwankung (Jitter) zwischen Auslösesignal und Messwert?
10. Mit welcher Rate lassen sich Einzelwerte mit Zählerstand an eine Steuerung oder einen PC übertragen (Schnittstelle, Werte je Sekunde)?

**Auswertung**
11. Kann die Steuerung je Längenabschnitt (z. B. 2 mm) Ø max und Ø min aus den Einzelwerten selbst bilden, oder geschieht das in eigener Software?

**Kalibrierung und Prüfmittel**
12. Gibt es ein rückführbares Kalibrierzertifikat (DAkkS oder ISO/IEC 17025) für Gerät und Einstellnormal? Welche Normale bieten Sie für Ø 1 bis 6,5 mm an?
13. Unterstützen Sie Nachweise zur Messsystemanalyse (Typ-1-Studie, %GRR) für den Einsatz in einem Qualitätsmanagementsystem nach ISO 13485?

**Angebot**
14. Unverbindliches Angebot für Messkopf, Steuerung, Kabel, Software und Kalibriernormal, mit Lieferzeit.

## Nach dem Termin

- Antworten zu Frage 1, 2, 2a und 5 in `projekt/` festhalten und mit den Schwellen vergleichen.
- Messbereich des LS-9006 für Ø 6,5 mm prüfen.
- Keyence-Gerät erst nach E-015 auswählen, weil der LS-9030 ohne Mittelung bei NiTi voraussichtlich nicht reicht.
