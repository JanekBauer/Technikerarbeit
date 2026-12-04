# Stand der Technik: rotierender/oszillierender Messkopf vs. rotierendes Werkstück (Durchmesser/Ovalität von Rohren, Drähten, Stäben)

Rechercheumfang: Websuche, Stand 04.12.2026. Hinweis zur Methode: Direkter Abruf von Herstellerseiten (WebFetch) war in dieser Sitzung durch die Netzwerkfreigabe blockiert (sikora.net, pdf.directindustry.com nicht erreichbar). Alle Angaben stammen aus Suchergebnis-Auszügen von Herstellerdokumenten; Zahlen wurden nicht im Volltext-Datenblatt gegengeprüft. Vor Übernahme in die Arbeit die verlinkten PDFs selbst öffnen.

Kontext der Station: NiTi-/Edelstahlrohre Ø 1–6,5 mm, 1–3 m lang, Wand 0,2–0,5 mm, Toleranz Ø ±0,01 mm, Zylinderform 0,01–0,02 mm, Taktzeit ~1 min, Oberfläche darf nicht beschädigt werden. Optionen (b) Rohr rotiert + Axialvorschub (Helix), (c) fester Mehrachsenkopf, (d) rotierender/oszillierender Kopf, (f) 2D-Schattenbild.

## Frage 1: Welche Produkte nutzen oszillierende/rotierende Köpfe bzw. Mehrachsenköpfe? (Geschwindigkeit, Achsen, Ø-Bereich, Genauigkeit)

### Takeaway
Für kleine Durchmesser (< 13 mm) setzt die Industrie inline durchgehend auf **feste 2-, 3- oder 4-Achsen-Schattenmessköpfe**; oszillierende/rotierende Köpfe (Zumbach DVO/DVW, SMO/SMR, Proton „rotating axes“) sind vor allem für Profile und große Walzprodukte im Stahlwerk vorgesehen. Rotiert wird bei Präzisionsgeräten für Draht eher das **Werkstück offline** (Aeroel Super‑Wirelab.XY mit Drehvorrichtung und Winkelgeber). Drehzahlen der oszillierenden Köpfe sind öffentlich nicht beziffert.

### Cited Findings
**Zumbach (CH)**
- DVO 2: mechanische Oszilliereinrichtung für ODAC-Messköpfe; Kopf auf einer Scheibe montiert, oszilliert kontinuierlich um das Produkt, Winkel einstellbar −50° bis +50°; Einsatzzweck laut Hersteller „in-line height and width measurement of profiles“, „independent of position and twist“ — [Zumbach DVO 2 Produktblatt](https://zumbach.com/app/uploads/pr-dvo-2-en-zumbach-electronic.pdf); [Zumbach DVW/DVO Produktseite](https://zumbach.com/products/dvw-dvo/)
- DVO 2: Antrieb Schrittmotor, Zykluszeit per Potentiometer einstellbar; **keine Zahlenangabe zu °/s oder Zyklen/min gefunden** — [Zumbach DVO 2 / wire 2026 Paper](https://www.wire.de/vis-content/event-wire2026/exh-wire2026.3044713/wire-2026-Zumbach-Electronic-AG-Paper-wire2026.3044713-N0FcSGz3RPKQ239Sq0jIQw.pdf)
- DVO 2 kompatibel u. a. mit ODAC 34XY, 64XY, 110XY, 2× ODAC 160 (also große Messfelder) — [Zumbach DVO 2 Produktblatt](https://zumbach.com/app/uploads/pr-dvo-2-en-zumbach-electronic.pdf)
- DVW 1 (Schwenkhalter): Winkelstellungen ±10°, +67,5°/−22,5°, ±45° laut Datenblattauszug — [Zumbach DVW 1](https://zumbach.com/app/uploads/pr-dvw-1-en-zumbach-electronic.pdf)
- STEELMASTER: 1 bis 6 ODAC-Scanner in Messeinheiten SMS (statisch), SMO (oszillierend), SMR (rotierend), für Warm-/Kaltwalzwerke — [Zumbach via DirectIndustry-Katalog](https://pdf.directindustry.com/pdf/zumbach-electronic-ag/zumbach-electronic-ag-general/15879-830759.html)
- ODAC 13TRIO (3 Achsen, fest): Objekt-Ø max. 13 mm, min. 0,06 mm; Messfeld 16 × 16 × 16 mm; Wiederholbarkeit (3σ) 0,12 µm (Standard/F) bzw. 0,30 µm (FF), bei 0,1 s Mittelungszeit; erkennt laut Hersteller Abweichungen von der Rundheit „of oval and out-of-round with polygonal shape (multi-lobe)“; **Genauigkeit nicht als Zahl angegeben** — [Zumbach ODAC 13TRIO Datenblatt](https://zumbach.com/app/uploads/odac13trio-odac.007.0313.en-.pdf); [Zumbach ODAC Produktseite](https://zumbach.com/products/odac/)

**Sikora (DE)**
- LASER Series 2000 T = 3-Achsen-Köpfe (6 Tangenten), CCD-Zeilensensor, Laserdioden; liefern Min/Max-Durchmesser und Lage des Ovals — [Sikora Ovalitätsmessung](https://sikora.net/en/ovality-measurement/)
- LASER 2010 T: Produkt-Ø 0,2–10 mm, Genauigkeit ±0,5 µm, Wiederholbarkeit ±0,1 µm (ein Katalog); spätere Kataloge lassen diese Felder leer — [Sikora LASER Series 2000 (wc)](https://sikora.net/wp-content/uploads/LASER_Series_2000_wc.pdf); [Sikora Catalog Hose and Tube](https://sikora.net/wp-content/uploads/Catalog_Hose_and_Tube.pdf)
- T-Serie gesamt: 0,05–300 mm laut einem Dokument, 0,05–500 mm laut anderem (Widerspruch in Herstellerunterlagen) — [Sikora LASER Series 2000 (ht)](https://sikora.net/wp-content/uploads/LASER_Series_2000_ht.pdf)
- LASER Series 6000: nur qualitative Aussage „naturally able to determine precisely the roundness“, **keine Zahlen gefunden** — [Sikora Ovalitätsmessung](https://sikora.net/en/ovality-measurement/)

**Nordson / Beta LaserMike (NDC) AccuScan (US)**
- AccuScan 6012: 4 Achsen, Ø 0,1–12 mm, Messfeld 16 mm, Genauigkeit ±0,0005 mm (0,5 µm), Wiederholbarkeit Einzelscan ±1 µm ±0,025 % — [AccuScan 6012 Broschüre (ingras)](https://ingras.net/wp-content/uploads/2024/12/CT-BROC-SENS-AccuScan-6012-EN-2024NOV07.pdf); [AccuScan 6012 (tic.co.th)](https://www.tic.co.th/storages/products/attachments/file_1170_5955.pdf)
- AccuScan 6000-Serie: 4 Achsen bis 50 mm; AccuScan 6050: 9 600 Scans/s (Fachartikel 2016) — [Nordson AccuScan 6000](https://www.nordson.com/en/Products/Measurement-and-Control-Products/AccuScan-6000); [Plastics Machinery Manufacturing](https://plasticsmachinerymanufacturing.com/thermoforming/article/13001709/ndc-ovality-gauge-accurate-measures-larger-products)
- Herstelleraussage zur 6012: 42 % bessere Erkennung „true ovality“ gegenüber 3-Achsen-Geräten (Marketingclaim, nur im Suchauszug gesehen, Primärquelle nicht verifiziert) — [Plastics Machinery Manufacturing, AccuScan 6012](https://www.plasticsmachinerymanufacturing.com/thermoforming/article/13000341/ndc-accuscan-6012-gauge-zeros-in-on-medical-tubing)
- Oszillierendes Gerät im Programm ist ActiveScan, aber für Flach-/Sektorkabel (Höhe/Breite), nicht für runde Produkte — [NDC ActiveScan](https://www.ndc.com/cable-tube/products/diameter-ovality-gauges/activescan)

**Aeroel / Marposs (IT)**
- XLS13XY / XLS35XY: 2 Achsen (90°), Inline-Draht 0,03–32 mm, Auflösung bis 0,01 µm, nach Hersteller unabhängig von Drahtgeschwindigkeit und Vibration; pneumatischer Luftschutz gegen Ziehstaub — [Aeroel wire 2026 Paper](https://www.wire.de/vis-content/event-wire2026/exh-wire2026.3046132/wire-2026-Aeroel-S.r.l.-Paper-wire2026.3046132-KovNmjUwTDeBNm9nAE1rtA.pdf); [Aeroel Dual Axis](https://www.aeroel.it/products/dual-axis-laser-micrometers-for-diameter-and-ovality-measurements/38-inglese/tecnologia.html)
- Offline: Wirelab.XY misst in 2 orthogonalen Richtungen; für Ovalität über den vollen Umfang wird das Teil manuell über 360° gedreht. Super‑Wirelab.XY hat eine handbetriebene Drehvorrichtung mit pneumatischer Klemmung und Winkelgeber — [Marposs Super‑Wirelab.XY](https://www.marposs.com/media/20626/d-1/t-file/AEROEL_superwirelab_xy_en.pdf); [Today's Medical Developments](https://www.todaysmedicaldevelopments.com/product/marposs-wirelab-xy-laser-micrometer/)
- **Ein Produkt „Aeroel XLS oszillierend“ oder „XLR rotierend“ wurde nicht gefunden.**

**Proton Products (UK)**
- InteliSENS DGS: Ø 0,5–45 mm, Genauigkeit ±(10 µm + 0,01 % Ø), 3 Achsen, Ausgaben u. a. Ovalität — [Proton DGS Series](https://protonproducts.com/products/dg-series/intelisens-dgs-series/)
- DG-K (alt): nicht zentriertes Objekt +0,05 % Zusatzfehler — [Proton DG-K Datenblatt](https://protonproducts.com/wp-content/uploads/2013/08/DGK-WebPDF-R48.pdf)
- Metallbranche: „Measurement in up to 6 rotating axes“ (keine Drehzahl genannt) — [Proton Steel/Metals](https://protonproducts.com/applications/steel-and-metals/)

**Varco (Patent, Ölfeldrohre)**
- Rotierender Kopf um durchlaufendes Rohr, Spiralbahn; Dezentrierung hebt sich rechnerisch auf, Ovalität aus Abstandsänderung — [US 6862099 Tubular ovality testing](https://www.freepatentsonline.com/6862099.html)

**Roder (IT)**
- Rotierende Laserscanner rekonstruieren das komplette Querschnittsprofil; Mehrsensor-Triangulation mit Köpfen bei 90° oder 120° — [Roder Diameter/Ovality](https://roder.it/en/inspection/diameter-ovality-profile-and-form/)

### Inferences
- Für Ø 1–6,5 mm gibt es kein gefundenes Serienprodukt mit rotierendem Kopf; das Marktangebot sind feste Mehrachsenköpfe (Zumbach 13TRIO, Sikora 2010 T, AccuScan 6012, Proton DGS). Option (d) wäre damit eine Eigenkonstruktion.
- Die Genauigkeitsangaben (0,5 µm bei 2010 T/6012) liegen weit unter ±0,01 mm; der begrenzende Faktor bei der Station dürfte Führung/Lage des Rohrs sein, nicht der Sensor (vgl. Proton +0,05 % bei Dezentrierung).

### Gaps
- Oszillationsgeschwindigkeit DVO 2 (°/s, Zyklen/min): nicht veröffentlicht.
- Drehzahl Zumbach SMR, Proton „rotating axes“: nicht gefunden.
- Keyence (LS-9000, 2 Achsen) und LAP: nicht recherchiert/keine Treffer; Datenblätter fehlen.
- Genauigkeit ODAC 13TRIO als Zahl: nicht gefunden.

## Frage 2: Wie schätzen feste 2-, 3-, 4-Achsen-Köpfe die Ovalität, und wo liegt die Grenze?

### Takeaway
Jede Achse eines Schattenmesskopfs misst eine **Breite zwischen zwei parallelen Tangenten** (Zweipunktmessung). Ovalität = Max − Min der n gemessenen Breiten. Ungerade Formfehler (3, 5, 7 Bögen) sind in einer Breitenmessung prinzipbedingt unsichtbar, **auch wenn Kopf oder Rohr gedreht werden**; gerade Formfehler werden nur bei ausreichend vielen Winkeln erfasst.

### Cited Findings
- Zweiachsige Geräte messen in zwei senkrechten Richtungen; das ist eine „basic directional ovality estimate“; ein Einachsgerät liefert allein keine Ovalität — [GaugeAdvisor, Single/Dual/Triple Axis](https://gaugeadvisor.com/how-to-choose-between-single-dual-and-triple-axis-laser-micrometers/)
- Sikora 3-Achsen: 3 Achsen = 6 Tangenten, Ausgabe Min, Max und Lage des Ovals — [Sikora Ovalitätsmessung](https://sikora.net/en/ovality-measurement/)
- Zweipunktmessungen erkennen den Einfluss ungerader oder unregelmäßiger Bögen auf das Maß nicht und erfassen Ovalität und gerade Bögen nur teilweise (ASME B89.1.6) — [ASME B89.1.6 Auszug (Scribd)](https://www.scribd.com/document/482444446/B89-1-6-Edtn-2002)
- Ein dreibogiges (spitzenlos geschliffenes) Teil ergibt bei jeder Zweipunktmessung denselben Durchmesser, obwohl der umhüllende Durchmesser größer ist; für ungerade Bögen ist eine Messung mit ungerader Kontaktzahl (meist 3, 120°) oder ein V-Block nötig — [MMS Online, Approximating Geometry Measurement](https://www.mmsonline.com/columns/approximating-geometry-measurement); [gagesite Geometry.PDF](https://www.gagesite.com/documents/Metrology%20Toolbox/Geometry.PDF)
- Mathematisch: ein Oval hat konstante Breite genau dann, wenn alle Fourierkoeffizienten gerader Ordnung seiner Stützfunktion null sind → ungerade Harmonische tragen nichts zur Breite bei — [arXiv 1605.02930](https://arxiv.org/pdf/1605.02930)
- Patent für Walzwerke: drei oder mehr Laserscanner, um Gleichdickfehler zu erkennen, die zwei Scanner nicht sehen (laut Suchauszug; Mechanismus im Volltext nicht geprüft) — [US-Patent 8243284](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8243284)
- AccuScan: 4 Achsen liefern laut Hersteller höhere mittlere Ovalitätsgenauigkeit als 2 Achsen und 100 % bei Ausrichtung des Ovals auf eine Messachse — [AccuScan 6012 Broschüre](https://ingras.net/wp-content/uploads/2024/12/CT-BROC-SENS-AccuScan-6012-EN-2024NOV07.pdf)
- Zumbach 13TRIO: Herstelleraussage, auch polygonale (mehrbogige) Unrundheit wird erkannt — [Zumbach ODAC Produktseite](https://zumbach.com/products/odac/)

### Inferences
- Ableitung (eigene, nicht belegt): Mit n Achsen im Abstand 180°/n wird die Breitenfunktion w(θ) an n Stellen abgetastet. w(θ) enthält nur gerade Harmonische (2, 4, 6 …). Ein Oval (2. Harmonische) wird mit 2 Achsen je nach Lage zwischen 0 % und 100 % erfasst, mit 3 Achsen (60°) mind. 75 %, mit 4 Achsen (45°) mind. ~71 % der wahren Breitendifferenz (gilt nur für ein reines Oval; bei 3 Achsen ist der ungünstigste Fall für die 2. Harmonische besser als bei 4, dafür ist die 6. Harmonische bei 3 Achsen unsichtbar, wenn sie zur Achsteilung passt). Mehrachsige Köpfe können also nur gerade Harmonische unterabtasten, nicht ungerade sehen.
- Die Zumbach-Aussage zur „multi-lobe“-Erkennung widerspricht dem Prinzip nur scheinbar: Schattenkanten-Lage (nicht nur Breite) kann bei 3 Achsen ungerade Bögen verraten, wenn die Rohrachse fixiert ist. Ob ODAC das auswertet, ist nicht belegt.
- Für die Station: Ein rotierender Kopf (d) oder ein rotierendes Rohr (b) mit **Breiten**messung beseitigt die Unterabtastung der geraden Harmonischen, aber nicht die Blindheit für 3-, 5-bogige Fehler. Dazu wäre eine Messung gegen eine feste Achse (Radius statt Breite, z. B. Kantenlage gegen Drehachse oder Triangulation) nötig. Bei gezogenen Rohren ist das relevant, weil Ziehen dreibogige Formen erzeugen kann (Herkunft dieser Annahme: nicht belegt, prüfen).

### Gaps
- Kein unabhängiger Vergleich (Paper) von 2/3/4-Achsen-Köpfen bei Rohren Ø < 10 mm gefunden.
- Ob Sikora/Zumbach die Kantenlage (Mittelpunkt) für Formauswertung nutzen: offen.

## Frage 3: Offline-Rundheit/Zylinderform bei kleinen Präzisionsteilen (Spindeldrehzahl, Aufnahme schlanker Teile)

### Takeaway
Formmessgeräte drehen das Werkstück langsam (Mahr MarForm: 5–6 U/min, bis 15 U/min) und messen taktil gegen eine Präzisionsachse; optische Wellenmessmaschinen (Vicivision Techno) beginnen erst bei Ø 40 mm. Für 1–3 m lange, dünnwandige Rohre ist keine dieser Klassen ausgelegt.

### Cited Findings
- Mahr MarForm MMQ 100: Drehzahl 5 U/min (50 Hz) bzw. 6 U/min (60 Hz); Rundheitsangaben gelten bei 5 U/min mit 3-mm-Tastkugel, Bezug DIN ISO 1101 — [Mahr MMQ 100 Datenblatt](https://metrology.mahr.com/fileadmin/assets/files/MarForm--MMQ%20100--3758513--FL--EasyForm--EN--2015-12-03.pdf)
- Mahr MMQ 400: Drehtisch 0,2–15 U/min; ältere Broschüre: 1,66 / 5 / 10 U/min bzw. 0,1–15 U/min je Variante — [Obsnap MMQ 400](https://www.obsnap.com/product/mahr-metrology-marform-mmq-400-2/); [Mahr MarForm Broschüre](http://www.tqscorp.com/docs/products/mahr/17_MarForm.pdf)
- Vicivision Techno: Ø 40–180 mm, Länge 300–1 250 mm; Genauigkeit (M304–M318) X: 1,5 + D/200 µm, Y: 4 + L/200 µm; misst Rundheit, Koaxialität, Rundlauf, Zylinderform; Werkstück wird zwischen Spitzen gedreht — [Vicivision America Techno](https://vicivisionamerica.com/products/techno-series/); [Vicivision Katalog 2026](https://vicivision-uk.com/wp-content/uploads/2026/07/vicivision_catalog_en_2026-1.pdf)
- Vicivision M625 Techno: 1,5 + D/200 µm, Wiederholbarkeit bis 0,8 µm — [Vicivision M625](https://www.vicivision.com/en/insights/vicivision-m625-techno-the-latest-innovation-for-measuring-large-and-heavy-components/)
- Aeroel Super‑Wirelab.XY: Drahtprobe pneumatisch geklemmt, von Hand gedreht, Winkelgeber — [Marposs Super‑Wirelab.XY](https://www.marposs.com/media/20626/d-1/t-file/AEROEL_superwirelab_xy_en.pdf)
- Taylor Hobson Talyrond, Jenoptik Hommel-Etamic Opticline: **keine Daten gefunden**.

### Inferences
- 5 U/min bei Formmessgeräten zeigt die Größenordnung: Präzisionsrundheit wird langsam gemessen. Für Option (b) mit 1 min Takt: bei z. B. 60 U/min und 3 m in 60 s wären es 50 mm Vorschub je Umdrehung (Rechnung, keine Quelle) — für Zylinderform eine grobe Helix.

### Gaps
- Talyrond-Drehzahlen, Jenoptik Opticline/Hommel-Daten, Messung schlanker Teile (Durchbiegungskompensation, Lünetten) bei Formmessgeräten: nicht gefunden.

## Frage 4: Berichtete Vor- und Nachteile (Mechanik, Schleifringe, Wuchten, Oberflächenschäden, Schlagen langer dünner Rohre)

### Takeaway
Herstellerunterlagen nennen fast nur Vorteile; belastbare Nachteilsaussagen fehlen. Belegt sind: Dezentrierung kostet Genauigkeit, dünne flexible Rohre hängen durch, wandern seitlich oder flachen an Auflagen ab.

### Cited Findings
- Laser-Mikrometer messen nur die Außenkontur; kleine flexible Rohre können unter die Messmitte durchhängen, seitlich wandern oder bei Kontakt mit der Aufnahme abflachen; Stützen empfohlen, wenn Durchhang, Wandern, Neigung, Drehung oder Vibration eine fähige Messung verhindern — [GaugeAdvisor, Catheter/Cannula/Guidewire](https://gaugeadvisor.com/catheter-cannula-and-guidewire-measurement-choosing-the-right-laser-micrometer-setup/)
- Führungen: Rollenführungen, Durchlaufführungen, V-Blöcke halten flexible Produkte im Messfeld — [GaugeAdvisor Laser Micrometers](https://gaugeadvisor.com/laser-micrometers/)
- Proton: Objekt nicht im Messfeld zentriert → +0,05 % Fehler; 3 Achsen verringern Fehler aus Ovalität und Lage — [Proton DG-K Datenblatt](https://protonproducts.com/wp-content/uploads/2013/08/DGK-WebPDF-R48.pdf); [Proton DGS](https://protonproducts.com/products/dg-series/intelisens-dgs-series/)
- Aeroel: 2-Achsen-Messung unbeeinflusst von Drahtgeschwindigkeit und Vibration (Herstelleraussage) — [Aeroel wire 2026 Paper](https://www.wire.de/vis-content/event-wire2026/exh-wire2026.3046132/wire-2026-Aeroel-S.r.l.-Paper-wire2026.3046132-KovNmjUwTDeBNm9nAE1rtA.pdf)
- Zumbach DVO 2: oszillieren statt rotieren, ±50° (kein Endlosdrehen → vermutlich keine Schleifringe nötig, eigene Schlussfolgerung), Schrittmotorantrieb — [Zumbach DVO 2](https://zumbach.com/app/uploads/pr-dvo-2-en-zumbach-electronic.pdf)
- Hypotube-Laserschneiden: Durchhang als Parabel s = w·d²/(8·F_t) (w Streckenlast, d Stützabstand, F_t Zugkraft); Buchsen/Spannzangen begrenzen den Durchhang — laut Patent-Suchauszug, Patentnummer im Auszug nicht eindeutig — [USPTO-Suchtreffer, z. B. US 8728116](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8728116)
- „Whipping“ bei Hypotubes wird in der Literatur als Problem der Drehmomentübertragung im Medizinprodukt beschrieben, nicht als Messproblem — [Freudenberg Hypotube Whitepaper](http://www.freudenbergmedical.com/fileadmin/04-Documents/Whitepapers/Freudenberg_Hypotube_design_Whitepaper.pdf)

### Inferences
- Oszillieren (±50°) statt Rotieren umgeht Schleifring/Kabeldrehung; ±50° deckt 100° Kopfdrehung ab, was bei einem Zweiachskopf (90° Versatz) für den vollen Breitenverlauf über 180° reicht (eigene Schlussfolgerung).
- Das Schlagverhalten (Whipping) eines rotierenden 3-m-Rohrs aus NiTi bei Drehzahl ist in keiner Quelle beziffert; bei Option (b) sind Stützen nötig, und jede Stütze ist ein Kontakt mit der Oberfläche.

### Gaps
- Keine Quelle zu Schleifringen, Wuchten oder Kosten rotierender Messköpfe gefunden.
- Keine Angabe zu Oberflächenschäden durch Drehung in Rollen/V-Blöcken bei NiTi/Edelstahl gefunden.

## Frage 5: Veröffentlichte Konzepte für lange dünne Medizinrohre inline mit Rotation

### Takeaway
Gefunden wurden nur Mehrachsenmessung ohne Rotation (AccuScan 6012 für Medizinschläuche, 4-Achsen-Messung bei Katheterextrusion) und ein Offline-System, das Ganzlängenprofile ohne Drehung erzeugt. Ein veröffentlichtes Konzept mit Rotation für Hypotubes wurde nicht gefunden.

### Cited Findings
- AccuScan 6012 wird für Medizinschläuche beworben — [Plastics Machinery Manufacturing](https://www.plasticsmachinerymanufacturing.com/thermoforming/article/13000341/ndc-accuscan-6012-gauge-zeros-in-on-medical-tubing)
- Studie Katheterextrusion (TPE, dünnwandig) nutzte einen 4-Achsen-Laser für Ø und Ovalität online — [ResearchGate, Extrusion Characteristics of Thin Walled Tubes for Catheters](https://www.researchgate.net/publication/343178230_Extrusion_Characteristics_of_Thin_Walled_Tubes_for_Catheters_Using_Thermoplastic_Elastomer)
- Metron-Offline-System (laut Vendor-Tabelle) erzeugt Ganzlängenprofile für Außendurchmesser und Ovalität ohne manuelles Zuführen oder Drehen — [GaugeAdvisor Medical](https://gaugeadvisor.com/medical-device-measurement-inspection/)
- Patent zu gewendelten Rohrstrukturen: Außendurchmesser/Ovalität mit Starrett Profile360 (Laser) — [US-Patent 12366310](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12366310)

### Inferences
- Der Stand der Technik für Medizinrohre ist „fester Mehrachsenkopf, Rohr wird axial durchgezogen“ (entspricht Option c). Option (b) und (d) wären neu, die Begründung müsste die Grenze aus Frage 2 (Unterabtastung gerader Harmonischer, Blindheit für ungerade) und die Zylinderform-Anforderung liefern.

### Gaps
- Keine wissenschaftliche Arbeit zu Inline-Rundheit von Hypotubes mit Rotation gefunden; VDI-Richtlinien zu Inline-Rundheit nicht gefunden.
- Netzwerkbeschränkung: sikora.net und pdf.directindustry.com waren nicht abrufbar; Volltextprüfung der Datenblätter steht aus.
