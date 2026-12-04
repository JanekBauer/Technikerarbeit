# Fragenkatalog Sensorhersteller (Helixabtastung), Termin 11.12.2026

Stand 04.12.2026 · KI (Claude Code) · Entwurf, noch nicht versendet. Grundlage: `projekt/Entwurf_Herstellerfragen_V2_Helix_2026-12-04.md`, ergänzt um die Schwellwerte für das Einzelabtastrauschen.

Vertraulichkeit: Keine Daten aus den Rohrspezifikationen außer Größenordnungen (PH V0.7, Kap. 5.2: „Einzelne Daten dürfen sinngemäß verwendet werden“). Stellen in [eckigen Klammern] vor dem Versand freigeben lassen.

Empfänger: Keyence (LS-9006(D), LS-9030(D), Steuerung LS-9501), Aeroel/Marposs (XLS13XY/1500, XLS13XY/480), Micro-Epsilon (optoCONTROL ODC2700-10), Mitutoyo (LSM-501S mit LSM-6200), RIFTEK (RF656).

## Hintergrund

Im Rahmen einer Technikerarbeit wird eine Messanlage für den Wareneingang konzipiert. Sie misst dünnwandige, blanke Metallrohre (Ø 1 bis 6,5 mm, Länge 1 bis 3 m) berührungslos. Das Rohr dreht sich dabei und wird gleichzeitig vorgeschoben (Helix, Vorschub bis 50 mm/s, bis 1500 U/min). Erfasst werden der Außendurchmesser und die Differenz Ø max − Ø min in Abschnitten von 2 mm Länge. Jede einzelne Abtastung zählt als eigener Messwert, eine Mittelung ist nicht zulässig. Die Formtoleranz liegt bei [Edelstahl 0,025 mm, NiTi 0,010 mm].

## Schwellwerte für das Einzelabtastrauschen

Gesucht ist das Rauschen σ einer einzelnen Abtastung (ohne Mittelung), das der Sensor haben darf, damit die Messung eine bestimmte Bewertung erreicht. Die Rechnung nutzt %GRR = 6 · σ / T. Die Schwelle ist die Grenze der Stufe.

| Bewertung | %GRR-Grenze | Edelstahl, Zylinderform (T = 25 µm) | NiTi, Zylinderform (T = 10 µm) |
|---|---|---|---|
| 4 Punkte | ≤ 5 % | σ ≤ 0,21 µm (ohne Mittelung) | σ ≤ 0,08 µm (ohne Mittelung) |
| 3 Punkte | ≤ 7 % | σ ≤ 0,29 µm | σ ≤ 0,12 µm |
| 2 Punkte | ≤ 9 % | σ ≤ 0,38 µm | σ ≤ 0,15 µm |

Mit Mittelung innerhalb einer Winkelklasse (nur wenn der Betrieb das zulässt, Entscheidung E-015) darf σ einer Einzelabtastung um den Faktor √N größer sein:

| Bewertung | Edelstahl, N = 2 | Edelstahl, N = 4 | NiTi, N = 2 | NiTi, N = 4 |
|---|---|---|---|---|
| 4 Punkte | 0,30 µm | 0,42 µm | 0,12 µm | 0,17 µm |
| 3 Punkte | 0,41 µm | 0,58 µm | 0,17 µm | 0,23 µm |
| 2 Punkte | 0,53 µm | 0,75 µm | 0,21 µm | 0,30 µm |

Annahme: unkorreliertes Rauschen. Die Schwellen beziehen sich auf die Einzelabtastung am Ø und müssen am Rohr mit Ø 1 bis 6,5 mm gelten.

Bei der Mittelung über vier Werte je Winkelklasse liefert der LS-9030 bei 4 000 Abtastungen/s nur etwa 4 Werte je 10° (siehe Frage 2a).

## Fragen

**Einzelabtastung**
1. Wie groß ist die Streuung (σ oder ±2σ) einer **einzelnen Abtastung ohne Mittelung** an Ø 1 mm, 3 mm und 6,5 mm? Ihre Datenblattwerte gelten nach Mittelung (Keyence 2048-fach, Mitutoyo 1024-fach).
2. Ist das Rauschen der Einzelabtastungen unkorreliert (Abnahme mit √N)? Gibt es Messreihen dazu?
2a. (Keyence, LS-9030) Wie ändert sich das Einzelabtastrauschen, wenn die Abtastrate statt 16 000 nur 4 000 Abtastungen/s beträgt (längere Belichtungszeit)? Ist 4 000/s einstellbar, und welche Belichtungszeit gehört dazu?
3. Aeroel: Laut Datenblatt mitteln die 1500-Hz-Geräte fest über mindestens 12 Abtastungen. Lässt sich das abschalten, auch bei Auslösung über den Drehgeber?
4. Gelten die Angaben auch für glänzende Oberflächen (NiTi, Edelstahl, Tantal, Ra < 0,4 µm)?
5. Welches Einzelabtastrauschen erreichen Sie bei den Schwellen oben (siehe Tabelle)? Welche Mittelung wäre dafür nötig?

**Drehendes Rohr**
6. Ist das Gerät für die Messung an einem drehenden Objekt (bis 1500 U/min, Umfangsgeschwindigkeit bis etwa 0,5 m/s) freigegeben? Gibt es Anwendungsbeispiele oder Grenzwerte für Belichtungs- bzw. Abtastzeit?
7. Wie wirkt sich ein seitliches Auswandern des Rohrs von ±0,5 mm im Messfeld und eine Neigung von wenigen Zehntel Grad auf den Messwert aus?

**Auslösung und Zuordnung**
8. Kann jede Einzelabtastung über einen Drehgeber oder Längengeber ausgelöst oder mit dessen Zählerstand gekennzeichnet werden? Welche Eingangsfrequenz ist zulässig?
9. Wie groß sind Verzögerung und zeitliche Schwankung (Jitter) zwischen Auslösesignal und Messwert?
10. Mit welcher Rate lassen sich Einzelwerte mit Zählerstand an eine Steuerung oder einen PC übertragen (Schnittstelle, Werte je Sekunde)?

**Auswertung**
11. Kann die Steuerung je Längenabschnitt (z. B. 2 mm) Ø max und Ø min aus den Einzelwerten selbst bilden, oder geschieht das in eigener Software?

**Kalibrierung und Prüfmittel**
12. Gibt es ein rückführbares Kalibrierzertifikat (DAkkS bzw. ISO/IEC 17025) für Gerät und Einstellnormal? Welche Normale bieten Sie für Ø 1 bis 6,5 mm an?
13. Unterstützen Sie Nachweise zur Messsystemanalyse (Typ-1-Studie, %GRR) für den Einsatz in einem QM-System nach ISO 13485?

**Angebot**
14. Unverbindliches Angebot für Messkopf, Steuerung, Kabel, Software und Kalibriernormal, mit Lieferzeit.

## Nach dem Termin

- Antworten zu Frage 1, 2, 2a und 5 in `projekt/` festhalten und mit den Schwellen vergleichen.
- Messbereich des LS-9006 für Ø 6,5 mm prüfen.
- Keyence wird nach den Ergebnissen von E-015 ausgewählt: Der LS-9030 würde ohne Mittelung bei NiTi nicht reichen.
