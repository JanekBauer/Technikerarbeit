# Rohr stützen und führen: Recherche

Stand 15.12.2026 · KI (Claude Code) · Arbeitspapier, keine Festlegung.
Kennzeichnung: **[Q]** Quelle · **[R]** eigene Rechnung · **[A]** Annahme · **[M]** meine Einschätzung.

## 0. Was die Führung eigentlich leisten muss

Ein Schattenmikrometer misst die Breite des Schattens. Wo das Rohr im Messfeld liegt, spielt kaum eine Rolle. Es zählen zwei Dinge: Kippung und Bewegung während eines Scans.

- Kippung: Ein um den Winkel α gekipptes Rohr wirft einen Schatten von etwa D / cos α [A]. Für 0,5 µm Fehler darf Ø 6,5 mm um 0,7° kippen, Ø 1 mm um 1,8° [R].
- Keyence gibt für die LS-9000 eine Neigungskorrektur an, die Lage und Kippung des bewegten Rohrs ausgleicht [Q1].
- Gaugeadvisor: Das Rohr führen, ohne ihm eine Form aufzuzwingen. Durchhang, Schwingung und lange freie Längen verschieben Lage und Winkel im Messfeld [Q2].

Folgerung [M]: Die Führung muss nicht genau zentrieren. Sie muss das Rohr direkt am Messfenster ruhig halten und die Richtung vorgeben. Eine kurze, feste Führung vor und hinter dem Strahl ist wirksamer als viele genaue Stützen über 3 m.

## 1. Feste Messstelle mit Führung direkt am Strahl (Prinzip Führungsbuchse)

**Idee:** Die Messstelle steht fest, das Rohr läuft hindurch. Direkt vor und hinter dem Strahl sitzt je eine kurze Führung: offenes V-Prisma oder geschlitzte Buchse aus Kunststoff oder Keramik, oder ein Rollentrio.

**Belege:**
- Langdrehautomaten stützen dünne, lange Stangen mit einer Führungsbuchse direkt am Werkzeug. Ist sie zu eng, klemmt die Stange, ist sie zu weit, flattert sie. Keramikeinsätze halten am längsten. Für schwankende Ø gibt es nachgebende Buchsen mit Luftdruck [Q3].
- Laser-Rohrschneidanlagen für Stents (Aerotech LaserTurn) nehmen Rohre von 0,1 bis 7,9 mm auf, spannen sie in einer Spannzange mit Rundlauf unter 30 µm und haben Führungsbuchsen als Zubehör. Längere Rohre werden mit einem Greifer nachgesetzt [Q4].
- Prüfgeräte für Medizinrohre (LaserLinc BenchLinc V) arbeiten mit V-Prisma oder Durchgangsführung [Q5].

**Grenze:** Rohranfang und -ende bleiben ungemessen, so weit Führung und Greifer reichen. Im Beispiel bei Gaugeadvisor waren es 22 mm und 23 mm [Q2].

## 2. Messkopf dreht oder pendelt, das Rohr nicht

**Idee:** Nicht das 3-m-Rohr dreht, sondern der Kopf. Pendelt er nur um 90°, braucht es keinen Schleifring, das Kabel reicht.

**Belege:**
- Zumbach STEELMASTER gibt es feststehend, pendelnd und drehend [Q6]. Die pendelnde Ausführung (SMO) hat 2 bis 6 Laserachsen und liefert das volle Profil nach 90° oder 30° Drehung [Q7]. Die drehende (SMR) dreht mit 100 U/min [Q8].
- Einschränkung: Das ist für Walzprofile bis etwa 135 mm gebaut [Q8]. Für 750 U/min und Ø 1 mm habe ich kein Serienbeispiel gefunden.

**Rechnung [R]:** Mit einem 2-Achs-Kopf (z. B. LS-9030D) reicht ein Schwenk von 90° je Messfenster. Pendelfrequenz = v / (2 · L_w):
- L_w 2 mm, 50 mm/s: 12,5 Hz (viel)
- L_w 2 mm, 14 mm/s (NiTi, Fall I): 3,5 Hz
- L_w 10 mm, 50 mm/s: 2,5 Hz

Die Messpunkte liegen dann im Zickzack statt auf einer Helix. Ob der Kopf diese Bewegung verträgt, muss Keyence sagen.

## 3. Berührungslose Luftführung an der Messstelle

**Idee:** Direkt am Strahl hält ein Luftpolster das Rohr, ohne es zu berühren.

**Beleg:** Ein Patent von 1991 führt Glasfasern in einem Kanal auf einem Luftpolster. Kommt die Faser einer Wand näher, steigt dort der Druck und schiebt sie zurück zur Mitte [Q9].

**Grenzen [M]:**
- Die Druckluft muss öl- und partikelfrei sein, sonst verletzt die Führung genau die Anforderung, die sie schützen soll (PH Anf. 3.3).
- Der Luftstrom kann ein Rohr Ø 1 mm zum Schwingen bringen.
- Für Rohre in dieser Größe habe ich keinen Einsatz in der Messtechnik gefunden. Das wäre ein Versuch, keine bekannte Lösung.

## 4. Schrägrollen- oder Riemenantrieb (Rohr dreht und fährt in einem)

**Idee:** Schräg gestellte Rollen oder Riemen drehen das Rohr und schieben es zugleich vor. Ein Antrieb erzeugt die Helix.

**Belege:**
- Ultraschall-Prüfanlagen für Rohre fördern so: Das Rohr läuft schraubenförmig an festen Prüfköpfen vorbei, der Rollenwinkel ist einstellbar. Ausgelegt für Ø 25 bis 630 mm [Q11].
- Ein Patent ersetzt Polyurethanrollen durch Riemen, weil eine abgeflachte Rolle das Rohr eindrücken kann [Q12].

**Grenzen [M]:** Schlupf macht die Steigung ungenau, die Länge müsste extra gemessen werden. Das Rohr dreht unter Last über die ganze Länge. Für Ø 1 mm NiTi und 3 m halte ich das für ungeeignet. Es taugt als geprüfte und verworfene Variante in der Auswahl.

## 5. Werkstoffe für Kontaktstellen (sauber und ölfrei)

- Kontaktflächen aus PEEK, POM, PTFE oder Zirkonoxid [M].
- Rollen mit schmierfreien Kunststoff-Kugellagern statt gefetteter Wälzlager. igus bietet solche Führungsrollen schmierfrei und für Reinräume an [Q13].

## 6. Was das für die Konzepte heißt

| Konzept | Passt | Wirkung [M] |
|---|---|---|
| A | 1 nur umgebaut | Das ganze Rohr dreht in rund 20 Stützen. Mit fester Messstelle und Durchschieben (wie beim Stentschneiden) wird A zu „D mit drehendem Rohr“. Schlag und Verdrillung über 3 m bleiben. |
| B | wie A | Halbe Drehzahl hilft, das Grundproblem bleibt. |
| C | 2 | Pendelkopf statt drehendem Ring spart den Schleifring. Die rund 30 abhebenden Stützen bleiben die Schwachstelle, und die Messstelle ist auf 200 mm frei. |
| D | 1, 2, optional 3 | Passt am besten: Die Messstelle steht fest, die Führung vor und hinter dem Ring ist immer gleich, das Rohr dreht nicht. Pendelkopf statt Ring-Drehung nimmt das zweite Risiko heraus. |

**Mein Vorschlag:** D mit Pendelkopf (2 Achsen, ±45°), je einem offenen V-Prisma aus Kunststoff direkt vor und hinter dem Strahl und festen Rollenböcken mit schmierfreien Lagern über die Länge. Die Luftführung (3) nur als Versuch, falls Kontakt am Prisma nicht zulässig ist.

## 7. Offene Fragen

**An Simon Hochstuhl (QM):**
1. Darf das Rohr in Längsrichtung über ein Kunststoff-Prisma gleiten, oder ist nur Rollen zulässig (PH Anf. 3.3)?
2. Welche Werkstoffe dürfen das Rohr berühren (Kunststoff, Keramik, Edelstahl)? Gibt es Vorgaben aus der Rohrspezifikation zu Kontakt und Reinigung?

**An Paul Baidinger:**
3. Wie gerade sind die Rohre im Anlieferzustand (Bogen über 3 m)? Davon hängt ab, ob Drehen (A, B) überhaupt geht.
4. Darf das Rohr gezogen werden, und mit welcher Kraft?
5. Wie lang darf der ungemessene Rand an den Rohrenden sein?
6. Gibt es im Wareneingang öl- und partikelfreie Druckluft?

**An Keyence:**
7. Darf der LS-9030D-Kopf pendeln (±45°, bis 12,5 Hz), und wie lange hält das Kabel?

## Quellen

- Q1 Keyence, Medical tube/catheter OD measurement: https://www.keyence.com/blog/medical-tube-catheter-outer-diameter-measurement.jsp
- Q2 Gaugeadvisor, Measure OD, ID, wall in Nitinol and metallic medical tubing: https://gaugeadvisor.com/measure-nitinol-metallic-medical-tubing/
- Q3 Cutting Tool Engineering, Let precision be your guide: https://www.ctemag.com/articles/let-precision-be-your-guide
- Q4 Aerotech LaserTurn160: https://www.aerotech.com/product/laserturn160-laser-machining-system/
- Q5 LaserLinc Sample Inspection: https://www.laserlinc.com/products/sample-inspection
- Q6 Zumbach STEELMASTER SM: https://directindustry.com/prod/zumbach-electronic-ag/product-15879-1806625.html
- Q7 Zumbach STEELMASTER SMO: https://pdf.directindustry.com/pdf/zumbach-electronic-ag/steelmaster-smo/15879-1024549.html
- Q8 Steel Times International, Rotating in-line laser: https://www.steeltimesint.com/news/rotating-in-line-laser-for-dimension-measurement
- Q9 US5042899A, Air bearing for an optical fiber: https://patents.google.com/patent/US5042899
- Q11 Karl Deutsch ECHOGRAPH RPSR: https://www.karldeutsch.de/wp-content/uploads/2026/07/ECHOGRAPH-RPSR_DE_2026-07-17_web.pdf
- Q12 US4735541A, Tube drive apparatus employing flexible drive belts: https://patents.google.com/patent/US4735541
- Q13 igus, xiros Führungsrollen: https://www.igus.com/Press/13275/clean-and-quick-guiding-new-lightweight-xiros-guide-rollers-from-igus
