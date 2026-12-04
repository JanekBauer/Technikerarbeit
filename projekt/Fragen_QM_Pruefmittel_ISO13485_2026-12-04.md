# Fragen an das QM: neues Prüfmittel im Wareneingang (T-006)

Stand 04.12.2026 · KI (Claude Code) · Entwurf, nicht versendet. Ergänzt den Fragenkatalog vom 27.11.2026 (`projekt/Fragenkatalog_QM_Hochstuhl_2026-11-27.docx`). Dort stehen bereits: Bezug der %GRR-Grenze (Frage 9), √2 bei Differenzen (10), Mittelung (12, 13), Nachweise im Konzept (14). Diese Fragen werden hier nicht wiederholt.

Empfänger: Simon Hochstuhl (QM), in Kopie Paul Baidinger.

Grundlage: Recherchebericht `projekt/reports/Helixmessung Rohre Vorbereitung.md`, Abschnitt ISO 13485 und Messsystemanalyse. Normtexte (ISO 13485:2016, AIAG MSA 4, VDA Band 5) wurden nicht im Original eingesehen; die Fundstellen stammen aus Zusammenfassungen und müssen gegen die Normen im Betrieb geprüft werden.

## Hintergrund

ISO 13485:2016 Abschnitt 7.6 verlangt für Überwachungs- und Messmittel eine rückführbare Kalibrierung, Kennzeichnung und Aufzeichnungen. Software, die Messwerte auswertet, muss vor dem ersten Einsatz validiert werden (Abschnitte 4.1.6 und 7.6).

## Fragen

**Verfahren im Betrieb**
1. Gibt es eine Verfahrensanweisung für die Freigabe eines neuen Prüfmittels? Wer gibt frei und unterschreibt?
2. Nach welchem Leitfaden wird die Eignung nachgewiesen: AIAG MSA (4. Auflage), VDA Band 5 (2021), Bosch Heft 10 oder eine Werksnorm?
3. Reicht für eine automatische Anlage ohne Bedienereinfluss ein Verfahren Typ 3 (mindestens 25 Teile, je zweimal gemessen), oder wird Typ 2 mit mehreren Prüfern verlangt, weil das Einlegen von Hand erfolgt (PH Anf. 4.2)?
4. Wird vorher eine Typ-1-Studie am Normal verlangt (Cg, Cgk ≥ 1,33)?

**Einseitige Merkmale**
5. Wie wird die Eignung für die Zylinderform bewertet? Sie hat nur eine Obergrenze (0,010 mm bzw. 0,025 mm). VDA Band 5 (2021) hat dafür eigene Regeln.

**Normale und Kalibrierung**
6. Gibt es kalibrierte Einstellnormale oder Referenzrohre für Ø 1 bis 6,5 mm? Wer kalibriert sie, mit welcher Messunsicherheit und in welchem Abstand?
7. Wie soll die Anlage selbst kalibriert oder überprüft werden, und in welchem Abstand?

**Software**
8. Muss die Auswertesoftware nach einer eigenen Verfahrensanweisung validiert werden? Gibt es Vorlagen (Anforderungsliste, IQ/OQ/PQ)?
9. Wie werden Software-Updates des Sensorherstellers behandelt?

**Betrieb und Aufzeichnungen**
10. Welche Daten müssen je Rohr gespeichert werden (Messwerte, Gerät, Softwarestand, Prüfer), wo und wie lange?
11. Muss die neue Anlage vor der Freigabe mit dem bisherigen Verfahren verglichen werden?
12. Liefert der Betrieb in die USA? Dann gilt seit 02.02.2026 die FDA-Regel QMSR, die auf ISO 13485 verweist.

## Hinweis zur Abgrenzung

PH V0.7, Kap. 4: Die Messmittelfähigkeitsuntersuchung am realen System ist nicht Bestandteil. Die Fragen dienen dazu, die Anlage so zu konzipieren, dass das QM sie später freigeben kann.
