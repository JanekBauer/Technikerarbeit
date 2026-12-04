# Bewertungskriterien nach PH V0.7 (T-014, E-010)

Stand 04.12.2026 (festgelegt, Dateiname aus der Entwurfsphase beibehalten) · Festgelegt von Janek im Chat mit KI (Claude Code). Eingetragen im Cockpit unter Werkzeuge, Bewertung. Entwurf vor der Festlegung: `projekt/_Versionen/Entwurf_Bewertungskriterien_PH-V0.7_2026-12-04_vor-Festlegung.md`.

## 1. K.-o.-Filter

Nicht gewichtet. Eine Variante, die eine dieser Anforderungen nicht erfüllt, wird nicht bewertet: alle Festanforderungen aus PH V0.7 (1.1–1.4, 2.1–2.4, 2.7, 3.1–3.4, 4.2) und die Mindestanforderungen 2.5 (Messpunkt höchstens alle 2 mm) und 2.6 (%GRR ≤ 10 %). Dazu Taktzeit über 5 min.

## 2. Gewichtete Kriterien mit Abstufung

Skala 0–4 nach VDI 2225 (4 = sehr gut, 3 = gut, 2 = ausreichend, 1 = gerade noch tragbar, 0 = unbefriedigend).

| Nr. | Kriterium | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| K1 | Reserve zur %GRR-Grenze 10 % (PH 2.6) | ≤ 5 % | 5–7 % | 7–9 % | 9–10 % | über 10 % = K.-o. |
| K2 | Vollständigkeit der Formerfassung | 100 % (≥ 180° je Messpunkt) | ≥ 90 % | ≥ 75 % | ≥ 50 % | < 50 % |
| K3 | Belastung der Rohroberfläche durch Relativbewegung (PH 3.3) | keine Relativbewegung an Auflagen | axialer Vorschub auf Rollen | axiales Gleiten auf Auflagen | Drehen auf rollenden Stützen | Drehen und Gleiten an allen Stützen |
| K4 | Taktzeit pro Rohr mit Einlegen und Entnehmen (PH 4.1) | ≤ 1,5 min | ≤ 2 min | ≤ 3 min | ≤ 5 min | über 5 min = K.-o. |
| K5 | Platzbedarf, Länge (PH 5.1) | ≤ 4 m | ≤ 5 m | ≤ 6 m | ≤ 7 m | > 7 m |
| K6 | Fehlerrobustes und einfaches Einlegen (PH 4.2) | 1 Person, Rohr findet seine Lage selbst | 1 Person, Anschlag oder Führung | 1 Person, Ausrichten nötig | 2 Personen oder Einfädeln | Einfädeln und Ausrichten, Ergebnis hängt vom Einlegen ab |
| K7 | Eigenentwicklungsanteil (Serienteile, bewegte Achsen) | nur Serienteile, ≤ 1 bewegte Achse | Serienteile, 2 Achsen | eine Sonderbaugruppe oder 3 Achsen | mehrere Sonderbaugruppen | Kernfunktion ohne Vorbild |
| K8 | Wartung und Verschleiß | keine Verschleißteile | Verschleißteile, Tausch ohne Neujustage | Tausch mehrmals im Jahr | nach Tausch Neujustage oder Kalibrierung nötig | laufendes Nachstellen |
| K9 | Kalibrier- und Nachweisaufwand (ISO 13485, 7.6) | Herstellerzertifikat, Anlage mit einem Normal prüfbar | ein externes Normal, kurze Prüfung | mehrere Normale (je Ø) | eigenes Prüfverfahren für Achsen oder Winkel | keine rückführbare Prüfung möglich |
| K10 | Beschädigung oder Kontamination erkennbar (PH 2.9) | ganze Oberfläche, Maßstab 10-fache Vergrößerung (ASTM F2633) | ganze Oberfläche, gröbere Auflösung | nur ein Teil des Umfangs | nur grobe Fehler (Sprung im Schattenbild) | nicht möglich |

Hinweise zur Bewertung:
- K1: Im Konzept nur aus Datenblättern abschätzbar; Punkte vorläufig bis zu den Herstellerantworten (T-008).
- K2: Reiner Oval-Fall (eigene Rechnung): Helix und Schwenkkopf 100 %, fester Kopf mit 3 Achsen ≥ 75 %, mit 4 Achsen ≥ 71 %.
- K5: Stufen vorläufig, bis Paul Baidinger den Platz im Wareneingang nennt (T-011).
- K4: Allein die Messung eines 3-m-Rohrs dauert bei 50 mm/s 1 min (E-005).

## 3. Gewichtung (paarweiser Vergleich)

2 = wichtiger, 1 = gleich wichtig, 0 = weniger wichtig. Gewicht = Punktsumme / 90. Rangfolge: K1 > K2 = K3 > K9 > K6 = K4 > K7 = K8 > K5 = K10.

| Rang | Kriterium | Punkte | Gewicht |
|---|---|---|---|
| 1 | K1 Reserve %GRR | 18 | 20,0 % |
| 2 | K2 Vollständigkeit der Formerfassung | 15 | 16,7 % |
| 2 | K3 Belastung der Oberfläche | 15 | 16,7 % |
| 4 | K9 Kalibrier- und Nachweisaufwand | 12 | 13,3 % |
| 5 | K6 Einlegen | 9 | 10,0 % |
| 5 | K4 Taktzeit | 9 | 10,0 % |
| 7 | K7 Eigenentwicklungsanteil | 5 | 5,6 % |
| 7 | K8 Wartung und Verschleiß | 5 | 5,6 % |
| 9 | K5 Platzbedarf | 1 | 1,1 % |
| 9 | K10 Beschädigung erkennbar | 1 | 1,1 % |

Kosten werden getrennt als wirtschaftliche Wertigkeit bewertet. Nicht gewichtet: Rauheit (PH 2.8), Tantal (PH 1.5), Umrüstaufwand.

## 4. E-012: Rauheit und Beschädigung

Mit der Festlegung oben wird Beschädigung (PH 2.9) als K10 gewichtet bewertet, Rauheit (PH 2.8) nicht. Das entspricht Option a) aus dem Entwurf: beide nicht als eigene Teilfunktion im Morphologischen Kasten. Offen: Rauheit wird in der Bewertung nicht berücksichtigt; bei Bedarf im PH abgrenzen (nur mit Paul Baidinger).

## 5. Offen

1. Varianten bewerten (Punkte je Kriterium), Termin Variantenauswahl 11.12.2026 (d14).
2. Wirtschaftliche Wertigkeit (Kosten) getrennt ermitteln.
3. E-012 als entschieden setzen, falls Option a) gilt.
