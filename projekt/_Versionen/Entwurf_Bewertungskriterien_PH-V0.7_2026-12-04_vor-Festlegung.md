# Entwurf: Bewertungskriterien nach PH V0.7 (T-014, E-010, E-012)

Stand 04.12.2026 · KI (Claude Code) · Vorschlag, keine Festlegung. Löst die Nummern in `projekt/Analyse_Bewertungskriterien_PH-Abgleich_2026-11-22.md` (PH V1.2) durch die Nummern aus PH V0.7 ab. Die Gewichtung legt Janek fest.

## 1. K.-o.-Filter (Festanforderungen und Mindestanforderung 2.5)

Nicht gewichtet. Eine Variante, die eine dieser Anforderungen nicht erfüllt, wird nicht bewertet.

| PH V0.7 | Anforderung |
|---|---|
| 1.1–1.4 | Werkstoff NiTi/Edelstahl, Länge 1000–3000 mm, Ø 1–6,5 mm, Wandstärke n. a. |
| 2.1 / 2.2 | Zylinderform NiTi ≤ 0,010 mm / Edelstahl ≤ 0,025 mm wird erfasst |
| 2.3 / 2.4 | Außendurchmesser ± 13 µm wird erfasst |
| 2.5 | Messpunkt höchstens alle 2 mm (binär) |
| 2.7 | Auswertung je Messpunkt, keine Mittelwerte (Auslegung nach E-015) |
| 3.1 / 3.2 | Spannung unter 380 MPa (NiTi) / 690 MPa (Edelstahl) |
| 3.3 | Keine Beschädigung oder Kontamination, sauber und ölfrei |
| 3.4 | Durchbiegung und Lage verfälschen das Ergebnis nicht |
| 4.2 | Manuell einlegen, Messen und Auswerten automatisch |

## 2. Gewichtete Kriterien

| Nr. | Kriterium | Quelle | Abstufung 0–4 |
|---|---|---|---|
| K1 | Reserve zur %GRR-Grenze 10 % | PH 2.6 (M) | 4 = große Reserve, 0 = Grenze erreicht |
| K2 | Belastung der Rohroberfläche durch Relativbewegung (Gleiten, Rollen, Drehen an Auflagen) | neu, aus PH 3.3 und E-014 | 4 = nur Vorschub, keine Drehung an Auflagen; 0 = Drehen und Gleiten an allen Auflagen über die ganze Länge |
| K3 | Werkstoff Tantal prüfbar | PH 1.5 (W) | 4 = ohne Einschränkung, 0 = nicht prüfbar |
| K4 | Rauheit messbar (Ra < 0,4 µm, Rt < 5 µm) | PH 2.8 (W) | 4 = vollständig, 0 = nicht möglich |
| K5 | Beschädigung oder Kontamination erkennbar | PH 2.9 (W) | 4 = vollständig, 0 = nicht möglich |
| K6 | Taktzeit pro Rohr | PH 4.1 (W) | 4 = 1 min (50 mm/s, E-005), 0 = 5 min |
| K7 | Platzbedarf L × B | PH 5.1 (W) | 4 = kleinster, 0 = größter (Wert offen, T-011) |
| K8 | Kalibrier- und Nachweisaufwand gering | Vorschlag A (22.11.), ISO 13485 Abschn. 7.6 | 4 = Normal und Zertifikat vom Hersteller, 0 = eigenes Verfahren nötig |
| K9 | Umrüstaufwand für Ø 1–6,5 mm gering | Vorschlag B (22.11.) | 4 = ohne Umbau, 0 = Auflagen und Führungen tauschen |

Warum K2 neu ist: Die Helix ist erlaubt (T-015, T-018). Ob sich das Rohr dreht, entscheidet E-014. Dreht das Rohr, rollt oder gleitet es an 10 bis 20 Stützen über die ganze Länge (`projekt/Entscheidungsvorlage_E-014_E-015_2026-12-04.md`). Anf. 3.3 ist eine Festanforderung und deshalb K.-o.; K2 bewertet, wie viel Reserve eine Variante dazu hat. Vorschlag: K2 aufnehmen.

Nicht aufgenommen: Kosten (eigene wirtschaftliche Wertigkeit), Bedienaufwand und Auflösung-Faustregel (Überschneidung mit 4.2 bzw. K1).

## 3. E-012: Rauheit und Beschädigung über die Messsystemwahl festlegen

Frage: Werden Rauheit (PH 2.8) und Beschädigung (PH 2.9) als eigene Prüffunktion im Morphologischen Kasten geführt oder nur über die Bewertung (K4, K5)?

| Option | Wirkung | Folge |
|---|---|---|
| a) Nur in der Bewertung (K4, K5) | Ein Schattenmikrometer erfasst weder Rauheit noch Oberflächenfehler. Varianten mit zusätzlicher Kamera oder Rauheitssensor bekommen Punkte. | Lösungsfindung bleibt auf Ø und Zylinderform ausgerichtet. Wunschanforderungen bleiben sichtbar. |
| b) Eigene Teilfunktion im Morphologischen Kasten | Jede Variante braucht eine Lösung für 2.8 und 2.9. | Mehr Sensoren, mehr Kosten und Taktzeit; widerspricht dem Charakter einer Wunschanforderung. |
| c) Aus dem Projekt abgrenzen | 2.8 und 2.9 im PH als „nicht Bestandteil“ führen. | Nur mit Zustimmung von Paul Baidinger, PH-Änderung. |

Vorschlag: a). Wunschanforderungen gehören in die Bewertung, nicht in den K.-o.-Filter.

## 4. Offen für Janek

1. K2 und die Vorschläge K8, K9 ja oder nein.
2. Gewichte (paarweiser Vergleich) und Skala 0–4 nach VDI 2225.
3. E-012: Option a), b) oder c).
