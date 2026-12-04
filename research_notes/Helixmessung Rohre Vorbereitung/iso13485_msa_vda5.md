# Einführung eines neuen Prüfmittels in der Wareneingangsprüfung (ISO 13485:2016, AIAG MSA 4, VDA Band 5 2021)

Stand der Recherche: 04.12.2026. Anwendungsfall: automatische optische Rohrmessstation, Durchmesser ±0,01 mm, Zylinderform 0,01 mm, Rohre Ø 1–6,5 mm, Anforderung im Pflichtenheft %GRR ≤ 10 %.

**Hinweis zur Quellenlage:** ISO 13485:2016, AIAG MSA (4. Auflage, 2010), VDA Band 5 (3. Auflage, 07/2021) und ISO 22514-7:2021 sind kostenpflichtig, keiner dieser Normtexte wurde eingesehen. Direkter Seitenabruf war in dieser Sitzung blockiert (vda-qmc.de, qualitymag.com und keyence.com lassen sich nicht auflösen). Alle Angaben stammen aus Suchergebnissen, also aus Zusammenfassungen von Sekundärquellen (Berater, Softwarehersteller, Foren, TÜV, Bosch). Frei verfügbar und als Primärquelle am wertvollsten ist das Bosch-Heft 10 (assets.bosch.com), das in dieser Sitzung aber nicht abgerufen werden konnte.

## 1. ISO 13485:2016: relevante Abschnitte und Anforderungen (dazu FDA QMSR)

### Takeaway
Für ein neues Prüfmittel gelten vor allem Abschnitt 7.6 (Lenkung der Überwachungs- und Messmittel, einschließlich Validierung der Mess-Software) und für den Wareneingang Abschnitt 7.4.3. Die Software-Validierung steht gleichlautend in 4.1.6, 7.5.6 und 7.6. Seit dem 02.02.2026 verweist die FDA-Regel QMSR direkt auf ISO 13485:2016, sodass 7.6 auch für den US-Markt maßgeblich ist.

### Cited Findings
- 7.6 verlangt laut Sekundärquellen: Kalibrierung oder Verifizierung in festgelegten Abständen gegen Normale, die auf internationale oder nationale Normale rückgeführt sind; Justierung bei Bedarf; Kennzeichnung des Kalibrierstatus; Bewertung und Aufzeichnung der Gültigkeit früherer Messergebnisse, wenn ein Messmittel als nicht konform erkannt wird; Aufzeichnungen (Gerätekennung, Datum, Prüfer, nächster Termin). Der wörtlich gefundene Text stammt allerdings aus ISO 13485:2003 und nicht aus der Ausgabe 2016. — [Advisera: Calibration requirements in ISO 13485](https://advisera.com/13485academy/blog/2019/03/08/calibration-requirements-in-iso-13485/); [microprecision.com](https://microprecision.com/blog/medical-device-calibration-iso-13485-requirements/); [IAEA-Spiegel des Normtexts](https://www-pub.iaea.org/mtcd/publications/pdf/tcs-33_cd_web/hmtl/_pur/content/41.html)
- 7.6 (2016) verlangt ein dokumentiertes Verfahren zur Validierung von Computersoftware, die zur Überwachung und Messung von Anforderungen eingesetzt wird. Die Validierung erfolgt vor dem ersten Einsatz und nach Änderungen, soweit angemessen. — [Zusammenfassung der Suchergebnisse u. a. BSI Webinar](https://www.bsigroup.com/globalassets/meddev/localfiles/en-gb/webinars/bsi-md-validation-and-verification-webinar.pdf); [BSI ISO 13485 Expert Commentary](https://www.bsigroup.com/LocalFiles/EN-AU/ISO%2013485%20Medical%20Devices/ISO_13485_Expert_Commentary.pdf)
- ISO/TR 80002-2:2017 behandelt die Validierung von Software für das QM-System, für Produktion und Dienstleistung sowie für Überwachung und Messung. Es nennt ausdrücklich ISO 13485:2016, Abschnitte 4.1.6, 7.5.6 und 7.6. Software, die selbst ein Medizinprodukt oder Teil davon ist, ist ausgenommen. — [ISO/TR 80002-2:2017, Leseprobe iTeh](https://cdn.standards.iteh.ai/samples/60044/b47e65ef109549eab8fa2d728bb591b4/ISO-TR-80002-2-2017.pdf); [iTeh Katalog](https://standards.iteh.ai/catalog/standards/iso/cb31740e-55ba-4cd2-95e3-0b8018096b31/iso-tr-80002-2-2017)
- 7.4.3 (Verifizierung beschaffter Produkte) gehört zum Abschnitt Beschaffung, 8.2.6 (Überwachung und Messung des Produkts) zum Abschnitt Messung. Nach einer Forenantwort richtet sich der Umfang der Eingangsprüfung nach der Lieferantenbewertung und dem Risiko des Produkts. ISO 13485 regelt die Stichprobenprüfung im Wareneingang nicht direkt, viele Hersteller nutzen dafür ISO 2859-1. Ein zweiter Forenexperte meint, 8.2.6 beziehe sich auf das Endprodukt und nicht auf den Wareneingang. Beides sind Forenmeinungen, nicht der Normtext. — [Advisera Community](https://community.advisera.com/?p=12660)
- FDA QMSR: Endgültige Regel veröffentlicht am 02.02.2024 (89 FR 7496), in Kraft seit 02.02.2026. 21 CFR 820 heißt jetzt Quality Management System Regulation und übernimmt ISO 13485:2016 per Verweis (§ 820.7). § 820.10 ergänzt US-spezifische Pflichten (UDI, Meldungen, Tracking u. a.). — [AAMI zu § 820.10](https://aami.org/news/qmsr-understanding-part-820-10-requirements-for-a-quality-management-system-and-the-applicable-regulatory-requirements/); [FDA-Präsentation QMSR](https://www.fda.gov/media/181434/download); [Greenlight Guru](https://www.greenlight.guru/blog/21-cfr-part-820)
- Der alte § 820.72 (Inspection, measuring and test equipment) gehört zur bis 01.02.2026 geltenden QSR. — [Cornell LII, 21 CFR 820.72](https://www.law.cornell.edu/cfr/text/21/820.72)
- FDA-Leitfaden „Computer Software Assurance for Production and Quality System Software“: endgültig bekanntgegeben am 24.09.2025. Er ergänzt „General Principles of Software Validation“ und ersetzt dessen Abschnitt 6 (Software für automatisierte Prozessanlagen und QM-Systeme). Der Ansatz ist risikobasiert, auch unstrukturiertes Testen (ad hoc, exploratives Testen) ist zulässig, wenn es dokumentiert wird. — [Federal Register 2025-18468](https://www.federalregister.gov/documents/2025/09/24/2025-18468/computer-software-assurance-for-production-and-quality-system-software-guidance-for-industry-and); [Jama Software](https://www.jamasoftware.com/requirements-management-guide/medical-devices/computer-software-assurance/)
- Angeblich hat die FDA den Leitfaden am 03.02.2026 an die QMSR angepasst und umbenannt („… Production and Quality Management System Software“). Auf der FDA-Seite ließ sich das nicht bestätigen. — [rookqs.com](https://rookqs.com/blog-rqs/fda-computer-software-assurance-2025-guidance)

### Inferences
- Für die Messstation gelten in der Praxis drei Nachweise: (1) Kalibrierung bzw. Rückführung (7.6), (2) Eignungsnachweis des Messprozesses (MSA/VDA 5, von der Norm nicht verlangt, aber über „gültige Ergebnisse“ in 7.6 begründbar), (3) Validierung der Mess- und Auswertesoftware (7.6 bzw. 4.1.6, Vorgehen nach ISO/TR 80002-2).
- ISO 13485 schreibt kein MSA-Verfahren und keine %GRR-Grenze vor. Die 10 % im Pflichtenheft sind eine Festlegung des Betriebs bzw. eine Übernahme aus AIAG MSA.
- QMSR und CSA-Leitfaden zählen nur, wenn der Betrieb in die USA liefert. Das ist beim QM zu erfragen.

### Gaps
- Wortlaut von 7.6, 4.1.6, 7.4.3 und 8.2.6 in der Ausgabe 2016 (bzw. DIN EN ISO 13485:2021) nicht eingesehen (kostenpflichtig). Insbesondere nicht geprüft: die Formulierungen zu Schutz vor Justierung, die ungültig machen würde, und zu Schutz vor Beschädigung bei Handhabung und Lagerung.
- Abschnitt 7.5.6 (Prozessvalidierung): Ob die Wareneingangsprüfung als Prozess gilt, dessen Ergebnis nicht verifiziert werden kann, wurde nicht recherchiert.
- Ob 7.6 unter der QMSR durch FDA-Zusatzanforderungen ergänzt wird: nicht gefunden.

## 2. Software-Validierung der Messgeräte-Software (IEC 62304, GAMP 5, ISO/TR 80002-2, IQ/OQ/PQ)

### Takeaway
Maßgeblich ist ISO/TR 80002-2:2017 mit einem risikobasierten Validierungsaufwand je nach Verwendungszweck der Software. IEC 62304 gilt nur für Software, die selbst ein Medizinprodukt oder dessen Bestandteil ist, und damit nicht für Messstations-Software. IQ/OQ/PQ ist gängige Praxis, steht aber nicht als Begriff in ISO/TR 80002-2.

### Cited Findings
- ISO/TR 80002-2 beschreibt einen risikobasierten Ansatz mit „critical thinking“. Der Validierungsaufwand wird nach dem Verwendungszweck der Software im Prozess geplant. — [ISO/TR 80002-2:2017, Leseprobe](https://cdn.standards.iteh.ai/samples/60044/b47e65ef109549eab8fa2d728bb591b4/ISO-TR-80002-2-2017.pdf); [SIS Katalog](https://www.sis.se/en/produkter/health-care-technology/medical-equipment/general/isotr-80002-22017/)
- Software als Komponente eines Medizinprodukts oder als Medizinprodukt ist vom TR ausgenommen. Dafür gilt IEC 62304. — [iTeh Katalog ISO/TR 80002-2](https://standards.iteh.ai/catalog/standards/iso/cb31740e-55ba-4cd2-95e3-0b8018096b31/iso-tr-80002-2-2017)
- Die Risikobewertung betrachtet, wie schwer sich ein Ausfall des Werkzeugs auf die Sicherheit des Produkts oder auf das QM-System auswirken würde (Angabe eines Anbieters, nicht Normtext). — [CASRAI Guide](https://casrai.org/guides/iso-13485-software-validation)
- IQ/OQ/PQ wird in Anbieter-Blogs auf ISO/TR 80002-2 abgebildet. Der Begriff kommt im TR selbst nicht nachweisbar vor. — [Oriel STAT A MATRIX](https://www.orielstat.com/blog/medical-device-process-validation/); [Operon Strategist](https://operonstrategist.com/medical-device-process-validation-iq-oq-and-pq-explained/)
- FDA CSA (09/2025): risikobasiert, dokumentierte Tests (was, wer, Ergebnis). — [Jama Software](https://www.jamasoftware.com/requirements-management-guide/medical-devices/computer-software-assurance/)

### Inferences
- Für eine optische Messstation kommt typischerweise in Frage: Lastenheft/Spezifikation der Messaufgabe (URS); IQ = Aufstellung, Umgebung, Software-Version, Kalibrierung; OQ = Funktionen der Software (Auswertealgorithmus Durchmesser, Zylinderform, Grenzwertentscheidung, Datenablage, Benutzerrechte) mit Referenzteilen; PQ = Eignungsnachweis Messprozess (Typ 1, Typ 3 bzw. VDA 5) unter Serienbedingungen. Diese Zuordnung ist branchenüblich, aber nicht durch eine Quelle in dieser Recherche belegt.
- Der Auswertealgorithmus für die Zylinderform (Bezug, Filter, Zahl der Messpunkte) ist ein Software-Merkmal, das bei der Validierung zu prüfen ist, weil er das Ergebnis direkt bestimmt.

### Gaps
- GAMP 5 (2. Ausgabe, ISPE 2022): Keine Quelle gefunden, die die Software-Kategorien auf Messgeräte im Medizinprodukte-Umfeld anwendet.
- Aussagen von Benannten Stellen oder Behörden, wie umfangreich die Validierung bei konfigurierbarer Standard-Messsoftware sein muss: nicht gefunden.

## 3. AIAG MSA 4. Auflage: Verfahren, Grenzwerte, Stichprobenumfang

### Takeaway
Nach AIAG MSA 4 ist ein Messsystem bei %GRR < 10 % annehmbar, bei 10–30 % bedingt annehmbar und bei > 30 % nicht annehmbar. Die Zahl unterscheidbarer Kategorien (number of distinct categories, ndc) soll ≥ 5 sein. Typ 1 (Cg/Cgk) und Typ 3 (ohne Bedienereinfluss) stammen aus Bosch Heft 10, VDA 5 und Q-DAS-Praxis, nicht aus AIAG.

### Cited Findings
- %GRR < 10 % annehmbar, 10–30 % bedingt annehmbar (abhängig von Bedeutung des Merkmals, Kosten, Kundenfreigabe), > 30 % nicht annehmbar. ndc ≥ 5. Die Werte stammen aus Sekundärquellen. Der Tabellentext des Handbuchs selbst wurde nicht eingesehen. — [Minitab Support: Is my measurement system acceptable?](https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/); [SPC for Excel: Acceptance Criteria for MSA](https://www.spcforexcel.com/Downloads/pdf/Acceptance-Criteria-for-Measurement-Systems-Analysis.pdf)
- Kritik: Eine Begründung für die Grenzen 10 % und 30 % ist nach BPI Consulting nicht erkennbar. — [SPC for Excel](https://www.spcforexcel.com/Downloads/pdf/Acceptance-Criteria-for-Measurement-Systems-Analysis.pdf)
- MSA 4 vergleicht Standardabweichungen, was dem historischen Multiplikator 6 entspricht (statt früher 5,15). — [Zeiss Quality Forum, Kopie des Handbuchs](https://qualityforum.zeiss.com/migration/images/120_ba79c797a45141486194f307d166ac8c.pdf)
- %GRR lässt sich auf die Gesamtstreuung (Total Variation) oder auf die Toleranz beziehen. Die Bewertung auf Gesamtstreuung setzt voraus, dass die Teile die Prozessstreuung abdecken. — [SPC for Excel Knowledge](https://www.spcforexcel.com/knowledge/measurement-systems-analysis-gage-rr/acceptance-criteria-for-msa/); [Lean Six Sigma Experts](https://leansixsigmaexperts.com/aiag-measurement-systems-analysis-reference-manual/)
- Bias = Abweichung vom Referenzwert, Linearität = Änderung des Bias über den Messbereich, Stabilität = Änderung des Bias über die Zeit. Eine Linearitätsstudie entfällt oft bei Messmitteln für genau ein Merkmal. — [Accendo Reliability: MSA 4 Gage Linearity](https://accendoreliability.com/msa-4-gage-linearity/); [jiahon.com.tw](https://jiahon.com.tw/en/gauge-rr-repeatability-reproducibility-guide/)
- ANOVA-Methode: Eine Quelle nennt sie die in MSA 4 bevorzugte Methode, eine andere ein zulässiges Alternativverfahren zur Mittelwert-Spannweiten-Methode. **Widerspruch, nicht aufgelöst.** — [Lean Six Sigma Experts](https://leansixsigmaexperts.com/aiag-measurement-systems-analysis-reference-manual/); [EngiCalcsHub](https://engicalchub.com/guides/gage-rr-guide/)
- Typ 1 nach Bosch Heft 10 (Ausgabe 11.2019): wiederholte Messung eines kalibrierten Normals unter Serienbedingungen, in der Regel 50-mal, mindestens 25-mal; Cg ≥ 1,33 und Cgk ≥ 1,33. — [Bosch Heft 10 (DE)](https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-faehigkeit-von-mess-und-pruefprozessen_de.pdf); [Bosch Booklet 10 (EN)](https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-capability-of-measurement-and-test-processes_en.pdf)
- Cg-Formel: Symestic gibt Cg = 0,2·T / (6·s) und Cgk = (0,1·T − |x̄ − x_m|) / (3·s) an. Eine TU-Graz-Arbeit nutzt dagegen 4·s im Nenner, und Bosch formuliert die Annahmekriterien laut Zusammenfassung ebenfalls mit 4s. **Widerspruch, nicht aufgelöst. Die Variante muss mit dem QM abgestimmt werden.** — [Symestic](https://www.symestic.com/de-de/was-ist/messsystemanalyse); [TU Graz, Lukas](https://diglib.tugraz.at/download.php?id=5f588c5cd5b93&location=browse)
- %GRR-Grenzen nach Bosch Heft 10: Laut einer Zusammenfassung „fähig: %GRR ≤ 15 %, bedingt fähig: 15–25 %“. Alle anderen Quellen nennen 10 %/30 %. **Widerspruch, im Original prüfen.** — [Bosch Heft 10 (DE)](https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no10-faehigkeit-von-mess-und-pruefprozessen_de.pdf)
- Typ 3 (Verfahren 3): für Messsysteme ohne Bedienereinfluss (mechanisierte Messeinrichtungen, Prüfautomaten, auch Kamera-Messsysteme). Mindestens 25 Teile, je zweimal gemessen. Grenzwerte wie Verfahren 2 (%GRR < 10 % fähig, 10–30 % bedingt). Ob nur die Wiederholpräzision (EV) oder das volle GRR ausgewertet wird, beschreiben die Quellen uneinheitlich. — [Symestic](https://www.symestic.com/de-de/was-ist/messsystemanalyse); [GEOVISION](https://www.geovision.de/academy/fertigungs-abc/messsystemanalyse); [tercero](https://www.tercero.de/infocenter/messsystemanalyse-msa/); [msa24.net](https://msa24.net/)
- Stand 2026: Das erste gemeinsame AIAG-&-VDA-SPC-Handbuch gilt ab 01.07.2026. MSA soll als nächstes Kernwerkzeug harmonisiert werden. Ein Erscheinungsdatum war nicht zu finden. AIAG führt weiterhin MSA-4. — [DQS](https://www.dqsglobal.com/en/explore/blog/release-of-aiag-vda-spc-manual-1st-edition); [leoardent.com](https://leoardent.com/2026/07/what-is-new-in-the-aiag-vda-spc-manual-key-changes-explained/); [AIAG Manuals](https://www.aiag.org/training-and-resources/manuals)

### Inferences
- **Eigene Rechnung (nicht aus einer Quelle, Annahme 6σ-Basis):** Durchmesser T = 0,02 mm. %GRR ≤ 10 % bezogen auf die Toleranz bedeutet 6·σ_GRR ≤ 0,002 mm, also σ_GRR ≤ 0,33 µm. Auf der alten 5,15-Basis wären es ≤ 0,39 µm.
- **Eigene Rechnung Typ 1 (Symestic-Formel 0,2·T/(6s)):** Cg ≥ 1,33 verlangt s ≤ 0,2·0,02/(6·1,33) ≈ 0,50 µm. Cgk ≥ 1,33 verlangt |Bias| ≤ 0,1·T − 3·1,33·s = 2 µm − 4·s. Mit der 4s-Variante liegen die zulässigen Werte höher. Die Variante muss mit dem QM abgestimmt werden.
- **Kernfrage an das QM:** Bezieht sich „%GRR ≤ 10 %“ im Pflichtenheft auf die Toleranz oder auf die Prozessstreuung? Wareneingangslose eines Lieferanten streuen oft wenig. Bezogen auf die Prozessstreuung und mit ndc ≥ 5 kann dann auch ein gutes Messsystem durchfallen, wenn die Teile nicht die Toleranz abdecken.
- Die Station ist automatisch, daher ist Typ 3 naheliegend. Bedienereinfluss kann aber bei Einlegen/Ausrichten der Rohre bestehen. Dann wäre Typ 2 mit mehreren Bedienern angebracht. Das muss vor Ort geklärt werden.

### Gaps
- Standardaufbau Typ 2 (10 Teile × 3 Prüfer × 2–3 Wiederholungen) und Stichprobenumfang für Bias-, Linearitäts- und Stabilitätsstudie in MSA 4: aus Fachwissen bekannt, in dieser Recherche aber **nicht belegt**. Im Handbuch nachschlagen.
- Wie MSA 4 automatische Messmittel ohne Bediener genau behandelt (zweifaktorielle Auswertung Teile × Wiederholung): nicht belegt.
- Originaltabellen von AIAG MSA 4 nicht eingesehen (kostenpflichtig).

## 4. VDA Band 5 (3. Auflage, 07/2021): Messunsicherheit, Q_MS/Q_MP, Unterschied zu MSA

### Takeaway
VDA 5 bewertet die Eignung über die erweiterte Messunsicherheit statt über die Streuungsanteile wie MSA: Q_MS ≤ 15 % für das Messsystem, Q_MP ≤ 30 % für den Messprozess, beides als Empfehlung. Die Auflage 2021 ist risikobasiert. Neu sind Regeln für einseitige Grenzen (Abschnitt 7.1.3), kleine Stichproben (8.3) und kleine Toleranzen.

### Cited Findings
- Q_MS_max = 15 % und Q_MP_max = 30 % gelten als vorgeschlagene Grenzwerte (Empfehlungen). Bei Q_MS ≤ 15 % ist das Messsystem geeignet. Q_MP wird aus der erweiterten Messunsicherheit U_MP berechnet, die zu erwartenden Unsicherheitskomponenten des Messprozesses sind zu benennen. Quellen beziehen sich meist auf die Ausgaben 2010/2011. — [Q-DAS PIQ 2/2012 „Sind Grenzwerte sinnvoll?“](https://training.q-das.de/fileadmin/mediamanager/PIQ-Artikel/Grenzwerte_Pruefprozesseignung_2-12.pdf); [Q-DAS Eignungsnachweise](https://training.q-das.de/fileadmin/mediamanager/PIQ-Artikel/Eignungsnachweise.pdf); [Hanser Leseprobe „Prüfprozesseignung nach VDA 5 und ISO 22514-7“](https://beckassets.blob.core.windows.net/product/readingsample/14608254/9783446443327_excerpt_001.pdf)
- Typische Problemfälle: Merkmale mit kleinen Toleranzen und Normale/Referenzteile mit relativ großen Kalibrierunsicherheiten. Im Einzelfall ist abzuwägen, ob die Grenzwerte sinnvoll sind. — [Q-DAS PIQ 2/2012](https://training.q-das.de/fileadmin/mediamanager/PIQ-Artikel/Grenzwerte_Pruefprozesseignung_2-12.pdf)
- Auflösung: Erst ist zu prüfen, ob die Auflösung unter 5 % der Toleranz liegt. Eine zu grobe Auflösung führt zu unterschätzter Streuung, oft sogar null. **Beleg nur für die Ausgabe 2010.** — [VDA QMC Pressebericht 2011, QZ](https://vda-qmc.de/wp-content/uploads/2024/02/Pressebericht-2011-QZ-Messsystem-und-Messprozess-sind-zweierlei-Ueberarbeiteter-VDA-Band-5-–-Pruefprozesseignung.pdf)
- 3. Auflage 07/2021, Titel „Mess- und Prüfprozesse – Eignung, Planung und Management“, über 200 Seiten, neue Kapitel zu Prüfprozessplanung und -management, erstmals nach Risikoklassen abgestufte Anforderungen, Begriffe nach VIM und ISO 3534-1. Neu sind außerdem: Umgang mit kleinen Toleranzen („Fine Tolerances“), Eignungskennwert bei einseitigen Grenzen (7.1.3), Eignung bei kleinen Stichproben (8.3), Messunsicherheit in der Entwicklung (8.4), laufende Eignung über Messbeständigkeitskarten. Konform zu ISO 22514-7. — [TÜV Media QMB „Der VDA-Band 5“](https://qmb.tuev-media.de/docs/vda_band_5.html); [TÜV Rheinland Consulting](https://consulting.tuv.com/aktuelles/trc-insights/trc-insight-vda-band-5); [testotis Fachartikel](https://www.testotis.at/ueber-uns/news-presse/news-detail/neuer-fachartikel-vda-band-5-auflage-3-07-21); [VDA QMC White Paper VDA 5](https://vda-qmc.de/wp-content/uploads/2023/01/VDA-QMC-White-Paper-VDA-5.pdf); [VDA Webshop](https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021)
- VDA 5 ist Referenzhandbuch zur IATF 16949. — [testotis Seminar](https://www.testotis.de/seminare/details/messunsicherheit-und-eignungsnachweis-nach-vda-band-5)
- Ergänzend: Praxishandbuch VDA 5 (04/2022) und VDA 5.1 (2. Auflage 2023, rückgeführte Inline-Messtechnik). — [VDA Webshop Practical Guide](https://webshop.vda.de/QMC/de/volume-05-practical-guide_042022_en); [VDA 5.1 Gelbband 2023](https://vda-qmc.de/wp-content/uploads/2023/08/Gelbband-VDA-5.1-2023_FINAL_VOe.pdf)
- ISO 22514-7:2021 (Grundlage der VDA-Rechnung, GUM-Ansatz): Symbole u. a. u_OBJ = Standardunsicherheit aus der Inhomogenität des Prüfteils, u_RE = aus der Auflösung, u_EVR = Wiederholpräzision am Normal, u_AV = Bedienereinfluss, u_T = Temperatur. Neu in der Ausgabe 2021 sind u_MPE, u_LIN, u_STAB. — [ISO 22514-7:2021 Leseprobe](https://cdn.standards.iteh.ai/samples/80624/ed989be381ba4237a54cd4e75f8fac10/ISO-22514-7-2021.pdf); [ISO 22514-7:2012 Leseprobe](https://cdn.standards.iteh.ai/samples/54077/afce4a88c7c9439e891f35d7d06a45e7/ISO-22514-7-2012.pdf)
- Vergleich MSA und VDA 5 (Hintergrund): [VDA QMC Pressebericht 2011 „Vergleich von MSA und VDA Band 5“](https://vda-qmc.de/wp-content/uploads/2024/02/Pressebericht-2011-QZ-Wo-liegen-die-Unterschiede-Vergleich-von-MSA-und-VDA-Band-5.pdf); [sixsigmablackbelt.de](https://www.sixsigmablackbelt.de/vergleichende-analyse-msa-und-vda-band-5-in-der-messtechnik/)

### Inferences
- **Der Formeinfluss wirkt über u_OBJ:** Beim Durchmesser eines Rohrs mit Form- und Zylinderabweichung hängt der Messwert davon ab, wo und wie oft gemessen wird. Diese Inhomogenität geht in VDA 5 als eigene Komponente ins Unsicherheitsbudget ein. In der MSA steckt sie verdeckt im Teile- bzw. Wiederholanteil. Für die Station heißt das: Messposition und -strategie festlegen und die Referenzteile auf geringe Formabweichung auswählen.
- **Eigene Rechnung (Formel Q_MS = 2·U_MS/T·100 % aus Fachwissen, nicht belegt):** Durchmesser T = 0,02 mm, Q_MS ≤ 15 % ergibt U_MS ≤ 1,5 µm (k = 2), also u_MS ≤ 0,75 µm. Q_MP ≤ 30 % ergibt U_MP ≤ 3 µm. Auflösung ≤ 5 % von T ergibt ≤ 1 µm, für die Zylinderform (T = 0,01 mm) ≤ 0,5 µm.
- Die Kalibrierunsicherheit der Referenzteile (Einstellnormale) geht direkt in u_MS ein. Bei T = 20 µm kann ein Normal mit z. B. 0,5 µm Unsicherheit bereits einen großen Teil des Budgets verbrauchen. Das passt zu dem Hinweis von Q-DAS auf Problemfälle bei kleinen Toleranzen.
- Unterschied zu MSA: MSA bewertet die beobachtete Streuung (Wiederholpräzision, Vergleichspräzision) im Verhältnis zur Toleranz oder Prozessstreuung. VDA 5 baut ein Unsicherheitsbudget aus allen Einflüssen (Normal, Auflösung, Linearität, Temperatur, Werkstück) auf. Ein System kann %GRR ≤ 10 % erfüllen und trotzdem Q_MP überschreiten.

### Gaps
- Exakte Formeln und Grenzwerte der Ausgabe 2021 (Q_MS, Q_MP, Auflösung, Cg im VDA-Kontext) nicht im Original eingesehen. Ob die 5-%-Auflösungsregel und Cg ≥ 1,33 in der Ausgabe 2021 unverändert gelten, ist nicht belegt.
- Wie VDA 5 2021 Form- und Lagetoleranzen bzw. u_OBJ konkret behandelt: keine Quelle gefunden.

## 5. Form- und Zylinderformmerkmale: GRR bei einseitigen Toleranzen mit natürlicher Grenze null

### Takeaway
Zylinderform ist ein einseitig begrenztes Merkmal (obere Grenze 0,01 mm, natürliche Untergrenze 0). VDA 5 2021 hat dafür ein eigenes Verfahren (Abschnitt 7.1.3). Minitab bezieht %Toleranz auf den Abstand Mittelwert bis Grenze und halbiert die Streuung. Die Verteilung nahe null ist nicht normal.

### Cited Findings
- VDA 5 2021 enthält neu die Berechnung des Eignungskennwerts bei einseitigen Grenzen (Abschnitt 7.1.3). — [TÜV Media QMB](https://qmb.tuev-media.de/docs/vda_band_5.html); [testotis Fachartikel](https://www.testotis.at/ueber-uns/news-presse/news-detail/neuer-fachartikel-vda-band-5-auflage-3-07-21)
- Minitab: Bei einseitiger Toleranz wird die Studienstreuung (6σ) durch 2 geteilt und auf den Abstand zwischen Grenzwert und Mittelwert bezogen. Null gilt als natürliche Untergrenze (Beispiel: völlig gerader Träger). — [Minitab Support: Calculation of percent tolerance with a one-sided tolerance](https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/calculation-of-percent-tolerance-with-a-one-sided-tolerance/)
- Fachaufsatz zur MSA bei einseitiger Toleranz: %GRR bezogen auf den Grenzwert mit 0,5·k·GRR. Das Annahmekriterium %GRR < 10 % wird auf MSA 4 gestützt. — [ITM Web of Conferences 2017](https://www.itm-conferences.org/articles/itmconf/pdf/2017/07/itmconf_cmes-17_05011.pdf)
- Forenmeinungen: Null als Untergrenze ist bei Ebenheit vertretbar, wird aber unrealistischer, je weiter der Grenzwert von null entfernt ist. Formmerkmale folgen oft einer Beta- oder Weibull-Verteilung, der Messfehler ist dagegen meist normalverteilt. Bei Mittelwerten nahe null ergeben ±3σ negative Werte. — [Elsmar Forum: Statistics of Gage R&R & Boundary Specifications](https://elsmar.com/elsmarqualityforum/threads/statistics-of-gage-r-r-boundary-specifications.39972/); [Elsmar: %GRR/TV or /TW one-sided](https://elsmar.com/elsmarqualityforum/threads/grr-tv-or-tw-for-grr-of-one-sided-specification-gage-r-r.40265/)

### Inferences
- **Eigene Rechnung Zylinderform (Minitab-Ansatz):** %Tol = 3·σ_GRR / (OSG − x̄). Angenommen x̄ = 4 µm (Annahme, keine Messdaten): OSG − x̄ = 6 µm, %GRR ≤ 10 % ergibt σ_GRR ≤ 0,2 µm. Bei voller Toleranz als Bezug (T = 10 µm, 6σ) wären es σ_GRR ≤ 0,17 µm. Beides ist für eine optische Messung an Ø 1–6,5 mm anspruchsvoll. Das sollte beim Lieferanten der Station mit Herstellerangaben abgeglichen werden.
- Weil die Zylinderform nahe null liegt, systematisch positiv verzerrt ist (Rauschen erhöht den Formwert immer) und vom Auswerteverfahren abhängt (Bezugselement, Filter, Punktdichte), sollte mit dem QM vorab festgelegt werden, welches Verfahren und welcher Bezug gelten.

### Gaps
- Keine Norm- oder Herstellerquelle, die GRR speziell für Zylinderform behandelt (Ebenheit/Rundheit nur in Foren). ISO 1101/ISO 12180 (Definition und Kenngrößen Zylinderform) nicht recherchiert.
- Inhalt von VDA 5 2021, Abschnitt 7.1.3 (Formel) nicht eingesehen.

## 6. Fragen an die QM-Abteilung vor Einführung eines neuen Prüfmittels

### Takeaway
Die folgenden Fragen ergeben sich aus den Anforderungen oben. Sie sind eine Ableitung, keine Liste aus einer Quelle. Jede Frage verweist auf die Stelle, aus der sie folgt.

### Cited Findings
- Grundlage Rückführung, Kalibrierintervalle, Kennzeichnung, Bewertung früherer Ergebnisse bei Abweichung — [Advisera](https://advisera.com/13485academy/blog/2019/03/08/calibration-requirements-in-iso-13485/)
- Grundlage Software-Validierung vor erstem Einsatz und nach Änderung, risikobasiert — [ISO/TR 80002-2 Leseprobe](https://cdn.standards.iteh.ai/samples/60044/b47e65ef109549eab8fa2d728bb591b4/ISO-TR-80002-2-2017.pdf)
- Grundlage Problem der Kalibrierunsicherheit von Normalen bei kleinen Toleranzen — [Q-DAS PIQ 2/2012](https://training.q-das.de/fileadmin/mediamanager/PIQ-Artikel/Grenzwerte_Pruefprozesseignung_2-12.pdf)
- Grundlage Prüfumfang im Wareneingang abhängig von Lieferantenbewertung und Risiko, oft ISO 2859-1 — [Advisera Community](https://community.advisera.com/?p=12660)

### Inferences
Fragenkatalog (Ableitung):
1. **Verfahrensanweisung:** Gibt es eine Verfahrensanweisung zur Prüfmittelfreigabe und Prüfmittelüberwachung (7.6)? Welche Schritte und Formulare sind vorgegeben, wer gibt frei und unterschreibt (QM-Leitung, Messtechnik, Fertigung)?
2. **Bewertungsgrundlage:** Nach welchem Leitfaden wird die Eignung nachgewiesen: AIAG MSA 4, VDA 5 (2021), Bosch Heft 10 oder eine Werksnorm? Welche Version der Cg-Formel (6s oder 4s) gilt?
3. **Bezug der 10 %:** Bezieht sich %GRR ≤ 10 % auf die Toleranz oder auf die Prozessstreuung? Wird ndc ≥ 5 verlangt?
4. **Verfahren:** Wird für die automatische Station Typ 3 (ohne Bediener) akzeptiert, oder ist Typ 2 nötig, weil Einlegen und Ausrichten bedienerabhängig sind? Ist Typ 1 mit Normal vorgeschaltet?
5. **Einseitige Merkmale:** Wie wird die Zylinderform bewertet (einseitig nach VDA 5, 7.1.3, Minitab-Ansatz oder als zweiseitig 0…0,01 mm)? Welches Auswerteverfahren (Bezugselement, Filter) gilt als verbindlich?
6. **Referenzteile:** Gibt es kalibrierte Einstellnormale/Referenzrohre (Ring, Lehrdorn, Meisterrohr) für Ø 1–6,5 mm? Wer kalibriert sie (DAkkS-akkreditiertes Labor nach ISO/IEC 17025?), mit welcher Unsicherheit und in welchem Intervall? Ist die Unsicherheit klein genug für T = 0,02 mm?
7. **Rückführung der Station:** Wie wird die Station selbst kalibriert oder verifiziert, mit welchem Intervall, und wie wird der Kalibrierstatus gekennzeichnet?
8. **Software:** Muss die Mess- und Auswertesoftware nach einer Validierungs-Verfahrensanweisung (4.1.6/7.6, ISO/TR 80002-2) validiert werden? Gibt es Vorlagen für URS/IQ/OQ/PQ? Wie werden Updates des Herstellers behandelt (Revalidierung)?
9. **Laufende Eignung:** Sind Stabilitätsprüfungen (Messbeständigkeitskarten) vorgesehen, und in welchem Abstand?
10. **Altverfahren:** Muss ein Vergleich mit dem bisherigen Prüfmittel (Methodenvergleich) gemacht werden, bevor die Station freigegeben wird?
11. **Wareneingangsprüfung:** Wie sind Stichprobenumfang und Prüfumfang festgelegt (ISO 2859-1, Lieferantenbewertung)? Ändert sich das mit der neuen Station?
12. **Aufzeichnungen:** Welche Daten müssen gespeichert werden (Messwerte, Prüfer, Gerät, Software-Version), wo und wie lange?
13. **US-Markt:** Liefert der Betrieb in die USA? Dann gelten die QMSR (seit 02.02.2026) und der FDA-Leitfaden CSA für die Software-Validierung.
14. **Abweichung:** Wie wird vorgegangen, wenn bei einer Kalibrierung eine Abweichung festgestellt wird (Bewertung früherer Ergebnisse, Rückverfolgung der Lose)?

### Gaps
- Keine Quelle gefunden, die eine solche Checkliste für Medizinprodukte-Hersteller (z. B. DGQ) veröffentlicht. Die Liste ist eine eigene Ableitung.
- DGQ-Veröffentlichungen und Hexagon-/Q-DAS-Leitfäden konnten nicht abgerufen werden.
