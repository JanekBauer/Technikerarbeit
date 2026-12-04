# Entwurf: Fragen an Sensorhersteller, Fassung 2 (Helixabtastung)

Stand 04.12.2026 · KI (Claude Code) · **nicht versendet**. Ersetzt `projekt/Entwurf_Herstellerfragen_2026-11-22.md` (T-008). Versand, Inhalt und Formulierung prüft Janek.

Vertraulichkeit: Keine Daten aus den Rohrspezifikationen außer Größenordnungen (PH V0.7, Kap. 5.2: „Einzelne Daten dürfen sinngemäß verwendet werden“). Die Stellen in [eckigen Klammern] vor dem Versand freigeben lassen.

Empfänger und Geräte:
- Keyence: LS-9006(D), LS-9030(D), Steuerung LS-9501
- Aeroel/Marposs: XLS13XY/1500, XLS13XY/480
- Micro-Epsilon: optoCONTROL ODC2700-10
- Mitutoyo: LSM-501S mit LSM-6200
- RIFTEK: RF656
- Bei Bedarf Zumbach (ODAC 13TRIO) und Sikora (LASER 2010 T) als Mehrachsköpfe

Was sich gegenüber Fassung 1 geändert hat:
- Fragen 2 und 3 zur Mittelung entfallen, weil keine Mittelung zulässig ist (T-007).
- Neu sind die Fragen zur Einzelabtastung, zur Messung am drehenden Rohr und zur Auslösung über einen Drehgeber.

## Anschreiben (Kurzfassung)

Im Rahmen einer Technikerarbeit wird eine Messanlage für den Wareneingang konzipiert. Sie misst dünnwandige, blanke Metallrohre (Ø 1 bis 6,5 mm, Länge 1 bis 3 m) berührungslos. Das Rohr dreht sich dabei und wird gleichzeitig vorgeschoben (Helix, Vorschub bis 50 mm/s, bis 1500 U/min). Erfasst werden der Außendurchmesser und die Differenz Ø max − Ø min in Abschnitten von 2 mm Länge. Jede einzelne Abtastung zählt als eigener Messwert, eine Mittelung ist nicht zulässig. Die Formtoleranz liegt im Bereich [von 0,01 mm]. Für die Konzeptauswahl bitten wir um folgende Angaben und um ein unverbindliches Angebot.

## Fragen

**Einzelabtastung**
1. Wie groß ist die Streuung (σ oder ±2σ) einer **einzelnen Abtastung ohne Mittelung** an Ø 1 mm, 3 mm und 6,5 mm? Ihre Datenblattwerte gelten nach Mittelung (Keyence 2048-fach, Mitutoyo 1024-fach).
2. Ist das Rauschen der Einzelabtastungen unkorreliert (Abnahme mit √N)? Gibt es Messreihen dazu?
2a. (Keyence, LS-9030) Wie ändert sich das Einzelabtastrauschen, wenn die Abtastrate statt 16 000 nur 4 000 Abtastungen/s beträgt (längere Belichtungszeit)? Ist 4 000/s einstellbar, und welche Belichtungszeit gehört dazu?
   Hintergrund: Bei 4 000/s liefert der LS-9030 nur 160 Werte je 2 mm bei 50 mm/s. Ob eine Mittelung innerhalb einer Winkelklasse dann überhaupt reicht, hängt von diesem Wert ab (Rechnung: Chat 04.12.2026, Zielwert σ₁ ≤ 0,55 µm für 2 Punkte bei 5°-Klassen).
3. Aeroel: Laut Datenblatt mitteln die 1500-Hz-Geräte fest über mindestens 12 Abtastungen. Lässt sich das abschalten, auch bei Auslösung über den Drehgeber?
4. Gelten die Angaben auch für glänzende Oberflächen (NiTi, Edelstahl, Tantal, Ra < 0,4 µm)?

**Drehendes Rohr**
5. Ist das Gerät für die Messung an einem drehenden Objekt (bis 1500 U/min, Umfangsgeschwindigkeit bis etwa 0,5 m/s) freigegeben? Gibt es Anwendungsbeispiele oder Grenzwerte für Belichtungs- bzw. Abtastzeit?
6. Wie wirkt sich ein seitliches Auswandern des Rohrs von ±0,5 mm im Messfeld und eine Neigung von wenigen Zehntel Grad auf den Messwert aus?

**Auslösung und Zuordnung**
7. Kann jede Einzelabtastung über einen Drehgeber oder Längengeber ausgelöst oder mit dessen Zählerstand gekennzeichnet werden? Welche Eingangsfrequenz ist zulässig?
8. Wie groß sind Verzögerung und zeitliche Schwankung (Jitter) zwischen Auslösesignal und Messwert?
9. Mit welcher Rate lassen sich Einzelwerte mit Zählerstand an eine Steuerung oder einen PC übertragen (Schnittstelle, Werte je Sekunde)?

**Auswertung**
10. Kann die Steuerung je Längenabschnitt (z. B. 2 mm) Ø max und Ø min aus den Einzelwerten selbst bilden, oder geschieht das in eigener Software?

**Kalibrierung und Prüfmittel**
11. Gibt es ein rückführbares Kalibrierzertifikat (DAkkS bzw. ISO/IEC 17025) für Gerät und Einstellnormal? Welche Normale bieten Sie für Ø 1 bis 6,5 mm an?
12. Unterstützen Sie Nachweise zur Messsystemanalyse (Typ-1-Studie, %GRR) für den Einsatz in einem QM-System nach ISO 13485?

**Angebot**
13. Unverbindliches Angebot für Messkopf, Steuerung, Kabel, Software und Kalibriernormal, mit Lieferzeit.

Keyence wird nach den Ergebnissen von E-015 ausgewählt: Der LS-9030 würde ohne Mittelung bei NiTi voraussichtlich nicht reichen (Abschätzung in `projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`). Messbereich des LS-9006 für Ø 6,5 mm prüfen.
