# Analyse: Projektstand nach der Freigabe der Helixabtastung

Stand 04.12.2026 · erstellt von KI (Claude Code) · **keine Festlegung**. Janek und der Betrieb entscheiden. Daten im Cockpit wurden nicht geändert.

Kennzeichnung: **[PH]** Pflichtenheft V0.5 (04.12.2026) · **[C]** Cockpit-Daten (`cockpit/daten/`) · **[H]** Herstellerangabe · **[R]** eigene Rechnung (KI) · **[S]** Annahme · **[offen]** Wert fehlt

Gelesen: PH V0.3 bis V0.5, AS V4.3, alle Sammlungen in `cockpit/daten/`, Postfach bis p-068, die Analysen unter `projekt/`, beide Rechercheberichte, die Freitagsvorbereitungen, der Fragenkatalog an das QM und die Seite „Messhelix 3D“.

## 1. Kurzfazit

1. **Die Helix löst die Taktzeit, nicht die Messfähigkeit.** Mit 50 mm/s Vorschub (E-005) ist ein 3-m-Rohr in 60 s gemessen [R]. Ob ein Sensor die NiTi-Zylinderform von 0,010 mm mit %GRR ≤ 10 % schafft, hängt weiter an der Auslegung von „Mittelwerte unzulässig“ (T-007). Nach heutiger Datenlage schafft es kein bekannter Sensor ohne Zusammenfassung von Abtastungen. Das ist das größte Risiko des Projekts.
2. **Die Freigabe klärt nicht, was sich dreht.** Zulässig ist jetzt ein 2-mm-Abschnitt als Querschnitt (T-018). Offen bleibt, ob das Rohr dreht oder der Messkopf. Davon hängen Auflage, Oberflächenschutz (Anf. 3.3) und Bettlänge ab.
3. **Eine halbe Umdrehung je 2 mm genügt**, mit dem LS-9030D (2 Achsen) eine Vierteldrehung. Die Drehzahl sinkt damit von 1500 auf 750 bzw. 375 U/min [R].
4. **Im PH V0.5 stehen zwei Fehler, die die Helix direkt betreffen:** Anf. 2.5 führt die 2 mm als Mindestabstand, und in Anf. 2.1 fehlt der NiTi-Wert wieder.
5. **Für die Variantenauswahl am 11.12.2026 fehlt die Grundlage.** Die Entscheidungen zur Messstrategie (E-009, E-011) stehen auf „entfallen“ ohne Nachfolger. Die Bewertung hat drei leere Konzepte ohne Kriterien. Die Herstellerfragen (T-008) sind nicht versendet.

## 2. Neue Nummerierung der Anforderungen

PH V0.4/V0.5 hat die Anforderungen neu nummeriert. `reqs.json` und alle Aufgabentexte nutzen noch die alten Nummern. Ohne diese Zuordnung sind die Verweise in den Aufgaben missverständlich.

| Inhalt | alt (`reqs.json`, Aufgaben) | neu (PH V0.5) |
|---|---|---|
| Werkstoff NiTi / Edelstahl | 1.1 | 1.1 |
| Tantal (W) | 1.2 | 1.5 |
| Rohrlänge | 1.3 | 1.2 |
| Außendurchmesser | 1.4 | 1.3 |
| Wandstärke | 1.5 | 1.4 |
| Zylinderform NiTi / Edelstahl | 2.1 | 2.1 / 2.2 |
| Ø-Toleranz ± 13 µm (NiTi / Edelstahl) | 2.2 | 2.3 / 2.4 |
| Abstand der Messpunkte | 2.3 | 2.5 |
| %GRR ≤ 10 % | 2.4 | 2.6 |
| Auswertung je Messpunkt, Mittelwerte unzulässig | 2.5 | 2.7 |
| Rauheit (W) | 2.6 | 2.8 |
| Beschädigung, Kontamination (W) | 2.7 | 2.9 |
| Belastung NiTi / Edelstahl | 3.1 | 3.1 / 3.2 |
| sauber, ölfrei | 3.2 | 3.3 |
| Durchbiegung | 3.3 | 3.4 |
| Taktzeit (W), Ablauf, Platzbedarf (W) | 4.1, 4.2, 5.1 | 4.1, 4.2, 5.1 |

Im Rest dieses Papiers gelten die **neuen** Nummern.

## 3. Was seit dem Statusbericht vom 22.11. neu ist

| Datum | Neu | Quelle |
|---|---|---|
| 27.11. | Bewertung i.O./n.i.O. je Messpunkt | E-007 [C] |
| 27.11. | %GRR bezogen auf die Toleranz je Messpunkt, festgelegt von Paul Baidinger | E-008, r09 [C] |
| 27.11. | Zylinderform je Querschnitt | T-013, Paul Baidinger [C] |
| 27.11. | Termine bestätigt: Variantenauswahl 11.12.2026, Projektabschluss 05.03.2027 | E-004, E-006 [C] |
| bis 04.12. | Keine Mittelung, „jede Messung ist ihr eigener Wert“ | T-007 [C] |
| bis 04.12. | Vorschub max. 3 m/min = 50 mm/s, entschieden von Janek | E-005 [C] |
| 04.12. | Toleranzen laut Spezifikation: Zylinderform (dort „Ovalität“) NiTi max. 0,010 mm, Edelstahl max. 0,025 mm | Mail Simon Hochstuhl, E-008, r06 [C] |
| 04.12. | Helixabtastung erlaubt, Messpunkt mindestens alle 2 mm | T-015, T-018, Paul Baidinger [C] |
| 04.12. | PH V0.3 → V0.4 (KI) → V0.5 (Janek), Projektplan V3 | files.json [C] |
| 04.12. | Seite „Messhelix 3D“ im Cockpit | `cockpit/vorlage.html` |

Damit sind vier der zehn Betriebsentscheidungen aus dem Bericht „Messstrategien Rohr unter einer Minute“ (Abschnitt 6) beantwortet: E2 Toleranz, E3 Mittelung (streng), E4 Querschnitt (2-mm-Abschnitt), E5 Vorschub. Offen sind E1 teilweise (Zahl der Richtungen), E6 Bezug der Fähigkeit, E7 Prüfgrenzen, E8 was dreht, E9 was fährt axial, E10 Winkelzahl.

**Überholt** sind damit alle Rechnungen, die von „keine Helix“ ausgehen: `Analyse_Sensorik_Messprinzip_2026-11-22.md` Nachtrag (2) und (3) mit 9 bis 75 min je Rohr, T-016 in der Fassung „ohne Helix“ und die Stop-and-go-Zeiten in `Analyse_Zylindrizitaet_Messstrategie_2026-11-27.md`. Überholt sind auch die Herstellerfragen 2 und 3 zu 8-, 32- und 128-facher Mittelung.

## 4. Widersprüche und Fehler

### 4.1 Pflichtenheft V0.5

| Nr. | Befund | Gegenstelle | Vorschlag |
|---|---|---|---|
| W1 | Anf. 2.5: „2“ steht in der Spalte **min.** Danach müssten die Messpunkte mindestens 2 mm auseinanderliegen, 10 mm wären erlaubt. | T-018: „ein Messpunkt muss min. alle 2 mm kommen“. r08: exakt 2. | Vorschlag: Wert in die Spalte **max.** setzen. Eine Helix liefert viel dichtere Punkte; unter „min.“ verstieße sie gegen die eigene Anforderung. |
| W2 | Anf. 2.1 (Zylinderform NiTi) ohne Wert. V0.4 hatte 0,010 mm. | r06 „bestätigt“ (p-062), Mail Simon Hochstuhl, E-008 „Im PH festgelegt“ | Frage an Janek: Wurde der Wert in V0.5 bewusst entfernt? |
| W3 | Betrieblicher Meilenstein: „11.12.2026 Abstimmung und Freigabe des Pflichtenhefts“ | d04 und E-003: PH-Freigabe 04.12.2026 („04.12. ist i.O“) | Klären, ob die Freigabe heute war oder auf den 11.12. verschoben ist. |
| W4 | Anf. 4.1 Taktzeit ohne Wert | E-005 entschieden: max. 3 m/min | Klären, ob 3 m/min eine Obergrenze für den Vorschub ist oder ein Ziel für die Taktzeit (60 s je 3-m-Rohr). |
| W5 | Anlagen: „Interne Prüfanweisung … Nitinol-Rohren“ | Im Archiv liegt IP021500507, die Prüfanweisung für das **Edelstahl**rohr 6,35 × 0,254 mm | Werkstoff in der Anlagenliste prüfen. |
| W6 | Abgrenzung: Geradheit wird nicht geprüft | Bei einem drehenden Rohr erzeugt Krümmung Schlag im Messfeld (Bericht „Messstrategien“, Abschnitt 3) | Kein Fehler im PH, aber ein Konstruktionsthema für die Helix. |

AS V4.3 nennt die Definition der Zylinderform noch als offen. Seit T-013 und der Mail von Simon Hochstuhl gilt Ø max − Ø min je Querschnitt. Die AS ist daran anzupassen, sofern sie noch geändert werden darf (Frist finale AS laut d07 etwa 08.01.2027).

### 4.2 Aufgaben und Entscheidungen (`tasks.json`)

| Nr. | Eintrag | Befund |
|---|---|---|
| W7 | T-012 (Lieferprüfprotokolle) | Die Antwort lautet „Auf max 3 m/min = 50 mm/s festgelegt“. Das ist der Text von E-005, die Verknüpfung zeigt ebenfalls auf E-005. Die Frage selbst ist nicht beantwortet, der Status steht trotzdem auf „erledigt“. |
| W8 | E-007 (Zylinderform) | Die Begründung ist der Text zu T-005 (Mail Simon Hochstuhl, „übrige Punkte nicht beantwortet“). Die Frage nach der Definition (Ø max − Ø min oder ISO 1101) ist darin nicht beantwortet. Die Antwort steht inhaltlich in T-013. |
| W9 | T-005 (MS 1 nachfragen) | Status „erledigt“, laut eigener Antwort sind Tantal, Rohrlänge, CE, Platzbedarf und Taktzeit offen. Teilweise beantwortet: Tantal (E-002), Taktzeit (E-005). |
| W10 | T-004 (Kontaktstellen) | Verknüpft mit E-008 (Toleranzen). Inhaltlich passt keine bestehende Entscheidung. |
| W11 | E-009, E-011, E-013 | Status „entfallen“ ohne `ersetzt_durch` und ohne `grund_entfallen` (CLAUDE.md, Abschnitt 2a). An E-011 hängen die offenen T-016 und T-019, an E-009 die offenen T-008 und T-017. |
| W12 | E-011 | Die Helix ist erlaubt. Damit ist E-011 eher entschieden als entfallen. Eine offene Entscheidung zur Messstrategie gibt es eine Woche vor der Variantenauswahl nicht mehr. |
| W13 | r08 (Anf. 2.5) | Quelle der Helix-Freigabe: „Janek (Chat)“. T-015 und T-018 nennen Paul Baidinger. |
| W14 | T-007 | Begründung „Keine Mittelung, jede Messung ist ihr eigener Wert“, Feld „Entschieden von“ leer. Bei der Tragweite (Abschnitt 5.3) sollte der Urheber feststehen. |

### 4.3 Veraltete Einträge

- `packages.json`: Stand 06.11. („PH V8.7“, „Projektplan seit 16.10. unverändert“, „MS 1 nicht angefragt“, „nur Keyence betrachtet“). Die Ampeln passen nicht mehr zum Projekt.
- Checkliste MS 2: Hinweis „Ca. Mitte Feb. 2027“, Termin d08 ist der 15.01.2027.
- Zwei Checklisten „PH-Freigabe + Unterschrift im Betrieb“, eine davon leer.
- `reqs.json` 4.1 und 5.1: Status „offen“ ohne Wert, r06 mit dem Hinweis „Im PH V1.2 noch [?]“.
- Freitagsvorbereitung 04.12.: Sie wurde um 06:08 Uhr erzeugt und nennt noch PH V0.2 (Datei V1.2) als gültige Fassung.

## 5. Was die Helix für die weitere Bearbeitung bedeutet

### 5.1 Was jetzt zulässig ist

Ein „Querschnitt“ darf aus einem Längenfenster von bis zu 2 mm zusammengesetzt werden (T-018). Damit sind aus dem Bericht „Messstrategien Rohr unter einer Minute“ die Strategien (b) Helix mit drehendem Rohr und (d) rotierender Messkopf um das axial laufende Rohr zulässig. Stop-and-go (a) bleibt als langsames Referenzverfahren sinnvoll.

### 5.2 Kinematik: halbe Umdrehung je 2 mm [R]

Ein Schattenmikrometer misst in Richtung φ zugleich die Richtung φ + 180°. Für alle Durchmesserrichtungen genügen deshalb 180° je 2-mm-Fenster. Beim LS-9030D mit zwei um 90° versetzten Achsen genügen 90°.

    n = 60 · v / P_eff      P_eff = 2 mm · 2 · M   (M = Zahl der Messachsen)

| Vorschub v | Taktzeit 3 m | 1 Achse, 360° je 2 mm (Seite „Messhelix 3D“) | 1 Achse, 180° je 2 mm | 2 Achsen (LS-9030D) |
|---|---|---|---|---|
| 50 mm/s (3 m/min) | 60 s | 1500 U/min | 750 U/min | 375 U/min |
| 25 mm/s | 120 s | 750 U/min | 375 U/min | 188 U/min |
| 10 mm/s | 300 s | 300 U/min | 150 U/min | 75 U/min |

Die Seite „Messhelix 3D“ begrenzt die Steigung auf 2 mm je Umdrehung. Damit zeigt sie die doppelte nötige Drehzahl. Das ist hier nur festgehalten. Eine Änderung an der Seite braucht einen Auftrag im Chat.

Für Ø max − Ø min je Fenster muss der Winkel nicht genau bekannt sein. Es reicht, dass jedes Fenster mindestens 180° überdeckt. Eine Winkelreserve (z. B. 200° je Fenster) fängt Torsion und Schlupf zwischen Antrieb und Messstelle ab. Ein Drehgeber am Antrieb genügt dann für die Zuordnung, ein Winkelmesssystem an der Messstelle ist nicht nötig [R]. Für Rundheit oder Zylindrizität nach ISO 1101 gälte das nicht; diese Messgröße ist aber nicht gefordert (T-013, Spezifikation).

### 5.3 Messfähigkeit [R]

- Zulässige Streuung je Einzelwert bei %GRR = 6 · σ / T ≤ 10 %: Ø (T = 26 µm) σ ≤ 0,43 µm. Zylinderform, gerechnet ohne √2 (Festlegung Janek, 10.12.2026): NiTi (T = 10 µm) σ ≤ 0,17 µm, Edelstahl (T = 25 µm) σ ≤ 0,42 µm. Hinweis: Am 04.12. stand hier die Variante mit √2 (σ_Diff = √2 · σ: 0,12 / 0,29 µm); sie ist keine Rechenbasis mehr.
- Der einzige geprüfte Herstellerwert für eine Einzelabtastung: Aeroel XLS13XY/1500, ±0,75 µm (2σ) bis Ø 3 mm, also σ ≈ 0,38 µm [H]. Für Keyence LS-9030 gibt es nur ±0,1 µm bei 2048-facher Mittelung [H]; die Schätzung ohne Mittelung liegt bei etwa 2,3 µm [S].
- Nach T-007 gilt die strenge Lesart: Jede Messung ist ihr eigener Wert. Dann erfüllt nach heutiger Datenlage **kein** Sensor die NiTi-Zylinderform, auch nicht bei Stop-and-go. Die Helix ändert daran nichts.
- **Mehr Abtastungen machen es unter der strengen Lesart schlechter.** Bei 16 kHz und 50 mm/s fallen je 2-mm-Fenster rund 640 Abtastungen je Achse an. Die Spannweite reinen Rauschens beträgt dann etwa 6,2 σ, bei 18 Winkeln nur 3,6 σ (Simulation, Normalverteilung). Mit σ = 0,38 µm ergibt das 2,4 µm Scheinform bei einem runden Rohr, mit σ = 2,3 µm etwa 14 µm, also mehr als die NiTi-Toleranz.
- Ohne Mittelung lässt sich der Sensor über den Drehgeber an festen Winkeln auslösen, z. B. an 18 Winkeln je 180°, statt mit voller Rate zu messen. Das ist eine Auswahl von Werten, keine Mittelung. Es senkt die Scheinform, reicht für NiTi aber auch nicht.
- Für NiTi bleibt die Frage an den Betrieb: Darf ein Messwert die Zusammenfassung der Abtastungen in einem Winkelfach sein (Lesart 3 im Bericht, z. B. 10°-Fach, rund 0,2 mm lang)? Bei 18 Fächern und 640 Abtastungen wären das etwa 35 Abtastungen je Fach, σ sinkt um den Faktor √35 ≈ 6 [R, Annahme weißes Rauschen]. Die Anforderung „Mittelwerte unzulässig“ stammt aus der Rohrspezifikation. Dort ist sehr wahrscheinlich gemeint, dass nicht über mehrere Messpunkte gemittelt wird [S]. Das muss der Betrieb bestätigen, die KI legt es nicht fest.
- Außerdem offen: Prüfgrenzen (Guard Band). Bei rund 27 000 Einzelwerten je Rohr liegt der größte Rauschausschlag bei etwa 4 σ. Ohne engere Prüfgrenzen werden gute Rohre nahe der Toleranzgrenze verworfen (Bericht, Abschnitt 5).

### 5.4 Drehendes Rohr oder drehender Kopf [R, S]

| | Rohr dreht, Kopf steht (b) | Kopf dreht oder schwenkt, Rohr dreht nicht (d) |
|---|---|---|
| Oberfläche (Anf. 3.3, F) | Rohr gleitet 60 s lang in 15 bis 25 Stützen; Kratz- und Abriebrisiko, vor allem bei NiTi | keine Relativbewegung am Umfang, nur axial |
| Krümmung | Schlag im Messfeld bei jeder Umdrehung | keine Rohrdrehung, kein Schlag |
| Antrieb | Drehantrieb am Rohrende, Torsion über 3 m | Schleifring oder Schwenkbetrieb, Kabel |
| Drehzahl bei 50 mm/s | 750 U/min (1 Achse), 375 U/min (2 Achsen) | dieselben Werte für den Kopf; Schwenken ±90° bzw. ±45° statt Drehen ist möglich |
| Herstellerlage | Sensor steht, Standardaufbau | keine Herstellerangabe zu drehenden Köpfen gefunden |

Stützabstand für ein drehendes Rohr (Drehfrequenz ≤ 25 % der ersten Biegeeigenfrequenz, gelenkig je Feld) und für 0,1 mm Durchhang. Wandstärken aus den Spezifikationen, beim Ø-1-mm-Rohr angenommen [S]:

| Rohr | Durchhang ≤ 0,1 mm | 750 U/min | 375 U/min |
|---|---|---|---|
| Ø 1,0 × 0,2 NiTi (E = 40 GPa) [S] | 143 mm | 151 mm | 214 mm |
| Ø 1,729 × 0,24 NiTi | 193 mm | 204 mm | 289 mm |
| Ø 3,0 × 0,5 NiTi | 251 mm | 266 mm | 376 mm |
| Ø 6,35 × 0,25 Edelstahl (E = 193 GPa) | 545 mm | 577 mm | 816 mm |

Ab 750 U/min abwärts bestimmt der Durchhang den Stützabstand, nicht die Drehzahl. Ein Ø-1-mm-Rohr braucht über 3 m also ohnehin rund 20 Stützen. Mit zwei Achsen (375 U/min) entsteht durch die Drehung keine zusätzliche Einschränkung. Die Werte sind eine Rechnung ohne Dämpfung und ohne Krümmung des Rohres.

### 5.5 Folgen für die Lösungsfindung

1. Morph. Kasten: In TF3 und „Zustand des Messmittels“ ist die durchgehende Drehung jetzt zulässig. Die Einzelideen für „Rohr steht, Kopf schwenkt, Kopf fährt entlang“ stehen schon im Kasten, eine Variante daraus gibt es noch nicht. Die drei Konzepte in der Bewertung haben noch keine Beschreibung.
2. Bewertungskriterien: Ein Kriterium „Belastung der Rohroberfläche durch Relativbewegung“ trennt (b) von (d). Es folgt aus Anf. 3.3.
3. T-016 (Formoberwellen): Für Ø max − Ø min heben sich ungerade Ordnungen auf. Gefragt sind nur gerade Ordnungen (2, 4, 6 …). Die Frage wird damit kleiner.
4. T-019 (Drehzahl): Mit 375 bis 750 U/min ist der Wert jetzt bezifferbar. Die Frage an Paul Baidinger lautet: Ist eine Rohrdrehung in dieser Größe zulässig, oder soll der Kopf drehen?
5. T-008 (Herstellerfragen): nicht mehr blockiert, weil E-007 und E-008 entschieden sind. Neu zu fragen: Streuung der **Einzelabtastung** am glänzenden Rohr Ø 1 bis 6,5 mm, Messung am **rotierenden** Rohr, Auslösung über Drehgeber, Ausgaberate mit Zeit- oder Encoderstempel. Die Fragen 2 und 3 (Mittelung) entfallen.
6. Messplan Achse (27.11.): Bei durchgehender Fahrt fällt die Beruhigung je Punkt weg. Der Messplan bleibt für die Rohrschwingung beim Anfahren und für Stop-and-go als Referenz nützlich.

## 6. Vorschlag für die Woche bis zur Variantenauswahl (11.12.2026)

1. Mit Paul Baidinger und Simon Hochstuhl klären: (a) Darf ein Messwert die Abtastungen eines Winkelfachs zusammenfassen? (b) Dreht das Rohr oder der Kopf? (c) Bleibt die PH-Freigabe am 04.12. oder am 11.12.?
2. PH V0.5 korrigieren: Anf. 2.5 auf max. 2 mm, Anf. 2.1 NiTi-Wert (nach Janeks Antwort zu W2), Anf. 4.1 nach E-005.
3. Herstellerfragen anpassen und an Keyence, Aeroel/Marposs und Micro-Epsilon senden. Ziel: Einzelabtastungswert am Rohr.
4. Messstrategie als neue offene Entscheidung anlegen (Nachfolger von E-011) und T-016, T-019, T-008, T-017 daran hängen.
5. Drei Konzepte für die Bewertung beschreiben, z. B. A Helix mit drehendem Rohr und LS-9030D, B fahrender Schwenkkopf am stehenden Rohr, C fester Mehrachskopf mit Vorschub. Die Auswahl trifft Janek.

## 7. Offene Frage an Janek

Sollen die Befunde aus Abschnitt 4 als Vorschläge ins Postfach? Es wären mehr als zehn Einträge, deshalb laut CLAUDE.md Abschnitt 14 erst nach Abstimmung.
