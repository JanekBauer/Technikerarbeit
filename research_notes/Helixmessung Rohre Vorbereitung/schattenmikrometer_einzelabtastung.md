# Single-scan repeatability of optical shadow micrometers and their use on rotating tubes

Research note, 2026-12-04. Method note: direct page/PDF fetches were blocked in this session for keyence.com, marposs.com, micro-epsilon.com and res.cloudinary.com (host not allowed). All values below come from web-search extracts of the cited manufacturer pages/PDFs (or distributor copies). They should be re-checked against the original datasheets before being quoted in the thesis. Values marked "derived" are my own arithmetic, not datasheet values.

Context for interpretation: tube Ø 1–6.5 mm, tolerance ±0.01 mm (= ±10 µm), cylindricity 0.01/0.02 mm; helical scanning at 375–1500 rpm and 50 mm/s feed (1500 rpm = 25 rev/s -> 2 mm pitch; 375 rpm -> 8 mm pitch).

## Keyence LS-9000 series (LS-9006, LS-9030, LS-9006D/LS-9030D, controller LS-9501)

### Takeaway
Keyence states repeatability only as averaged values: ±2σ with the average count set to 2,048 (LS-9030/LS-9030D: ±0.1 µm on a Ø10 mm rod; LS-9006D: ±0.03 µm on a Ø1.0 mm rod). No single-scan value is published. Sampling is 16,000 samples/s, and the LS-9501 controller has an encoder input (open collector, 5/12/24 V voltage output, line driver) and two synchronous inputs.

### Cited Findings
- LS-9006: repeatability ±0.03 µm, sampling cycle 16,000 samples/s, measurement accuracy ±0.5 µm — [Keyence LS-9006](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9006/); [Keyence LS-9000 specs](https://www.keyence.com/products/measure/micrometer/ls-9000/specs/)
- LS-9006D (2-axis): ±0.03 µm defined as "±2σ margin of error" measuring a Ø1.0 mm rod at the centre of the measurement area, average measurement number set to 2,048 — [Keyence EU LS-9006D](https://www.keyence.eu/products/measure/micrometer/ls-9000/models/ls-9006d/). The footnote text of the single-axis LS-9006 itself was not visible in the search extracts (likely the same, not confirmed).
- LS-9006 family: separate position-detection repeatability ±0.02 mm (±2σ, Ø1.0 mm rod, average 512) — [Keyence LS-9006](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9006/)
- LS-9030 and LS-9030D: repeatability ±0.1 µm = "±2σ margin of error when measuring a Ø10 mm rod in the centre of the measurement area using outer diameter mode with the average measurement number set as 2,048 times"; sampling 16,000 samples/s — [Keyence LS-9030](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9030/); [Keyence CA LS-9030D](https://www.keyence.ca/products/measure/micrometer/ls-9000/models/ls-9030d/)
- LS-9030 position detection: ±0.2 mm (±2σ, Ø10 mm, average 512), position sampling 4,000 samples/s — [Keyence LS-9030](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9030/)
- 16,000 samples/s "is changed by the number of OUT set, and by the use of the mutual interference prevention function" — [Keyence LS-9006](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9006/); [LS-9000 brochure (distributor copy)](https://www.atecorp.com/getmedia/9f4815ac-651b-4e73-b7b6-91ba7c16916d/keyence-ls-9000m-series-brochure_1.pdf)
- LS-9501 controller: encoder input accepts NPN/PNP open-collector, voltage output (5 V/12 V/24 V) and line-driver encoders; "Synchronous 1, 2 input" (non-voltage input on NPN type, voltage input on PNP type LS-9501P; PNP input max. 26.4 V, min. ON 10.8 V, OFF current 0.6 mA max.) — [Keyence LS-9501](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9501/); [Keyence LS-9501P](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9501p/)

### Inferences
- Derived, assuming white (uncorrelated) noise and σ_N = σ_1/√N: single-scan ±2σ ≈ ±0.1 µm × √2048 ≈ ±4.5 µm (LS-9030, Ø10 mm) and ≈ ±0.03 µm × √2048 ≈ ±1.4 µm (LS-9006D, Ø1 mm). These are not Keyence values; real single-scan scatter can differ (non-white noise, diameter dependence).
- At 16 kHz: 640 samples per revolution at 1500 rpm, 2,560 at 375 rpm. Averaging inside one 2 mm pitch (1 rev at 1500 rpm) would allow e.g. 8–16 averaged points per revolution with N = 40–80 each.
- The ±4.5 µm (derived) single-scan figure of the LS-9030 is about 45 % of the ±10 µm tolerance; for a Ø1–6.5 mm tube the LS-9006 (range presumably up to 6 mm, not confirmed here) or LS-9030 must be chosen by range; Ø6.5 mm may exceed the LS-9006 range.

### Gaps
- LS-9006 measuring range and LS-9030 range/accuracy: not visible in extracts (keyence.com blocked).
- Encoder input max. frequency, trigger latency/jitter and whether each 16 kHz sample can be encoder-tagged: not found.
- No single-scan (N = 1) repeatability published by Keyence.

## Aeroel (Marposs group) XLS / XLS13XY

### Takeaway
Aeroel is the only maker found that publishes an explicit single-shot repeatability (±2σ): XLS13XY/1500 ±0.75 µm for Ø ≤ 3 mm and ±1.5 µm for Ø > 3 mm; XLS13XY/480 ±1 µm. It also states the √N rule explicitly and offers quadrature encoder inputs and fast digital trigger inputs.

### Cited Findings
- Single-shot repeatability (±2σ): ±0.75 µm (XLS13XY/1500, Ø ≤ 3 mm), ±1.5 µm (XLS13XY/1500, Ø > 3 mm) — [Aeroel XLS XY datasheet (Marposs)](https://www.marposs.com/media/9655/d-1/t-file/AEROEL_xls_xy_en.pdf); [Quadraline.XY datasheet](https://www.marposs.com/media/14728/d-1/t-file/AEROEL_quadraline_xy_en.pdf)
- Single-shot repeatability (±2σ) ±1 µm for XLS13XY/480 — [Quadraline.XY datasheet](https://www.marposs.com/media/14728/d-1/t-file/AEROEL_quadraline_xy_en.pdf)
- Scan rate of /1500 variants: 1500 (X) × 1500 (Y) Hz — [Quadraline.XY datasheet](https://www.marposs.com/media/14728/d-1/t-file/AEROEL_quadraline_xy_en.pdf)
- Separate "T = 1 s" repeatability values (e.g. ±0.02 … ±0.15 µm; 480 Hz /A model ±0.15 µm with footnote for Ø 0.5 mm) — different metric from single-shot — [Quadraline.XY datasheet](https://www.marposs.com/media/14728/d-1/t-file/AEROEL_quadraline_xy_en.pdf)
- "The measuring repeatability can be computed by dividing the single shot repeatability by the square root of the averaging scan number"; 1500 Hz gauges have a minimum averaging scan number preset to 12 — [Aeroel XLS XY datasheet](https://www.marposs.com/media/9655/d-1/t-file/AEROEL_xls_xy_en.pdf)
- Inputs "for reading and synchronizing quadrature encoders" and "two fast digital inputs for triggering signals, metre counting, etc." — [Aeroel XLS XY datasheet](https://www.marposs.com/media/9655/d-1/t-file/AEROEL_xls_xy_en.pdf)
- Source conflict: an Aeroel product page lists figures "up to ±0.2 µm" for XLS13XY 1500 (probably averaged), and a Marposs brochure gives single-shot ±1 µm with a different value above 0.5 mm — [Aeroel products](https://www2.aeroel.it/en/home/37-inglese/prodotti.html); [Marposs dual-axis micrometers](https://www.marposs.com/eng/product/laser-micrometers-for-dual-axis-measurement)

### Inferences
- Because the minimum averaging is preset to 12 on 1500 Hz gauges, the true N = 1 value may not be user-accessible; the effective output would be ≈ ±1.5 µm/√12 ≈ ±0.43 µm at 125 values/s per axis (derived).
- At 1500 Hz: 60 scans/rev at 1500 rpm, 240 at 375 rpm. With the forced N = 12 this gives only 5 resp. 20 output points per revolution, which limits angular resolution for cylindricity.

### Gaps
- XLS20 and single-axis XLS values; measuring range of XLS13XY (presumably 13 mm, not confirmed in extracts).
- Encoder input frequency and whether the minimum averaging of 12 can be lowered with encoder triggering.

## Micro-Epsilon optoCONTROL ODC2700 / ODC2500 / ODC2600

### Takeaway
ODC2700-10: repeatability ≤ 0.03 µm, 15 kHz sampling, 5 kHz measuring/output rate, inputs optionally usable for encoder/trigger. ODC2500/2600 are slower (2.3 kHz) and much coarser (≤ 3 µm and ≤ ±1 µm). The averaging condition for the repeatability values was not visible.

### Cited Findings
- ODC2700-10: repeatability ≤ 0.03 µm; ODC2700-40: ≤ 0.1 µm; sampling rate 15.0 kHz, measuring rate 5.0 kHz; video averaging uses 3 × 8.5 µs exposures per measurement — [ODC2700 datasheet](https://www.micro-epsilon.com/fileadmin/download/products/dat--optoCONTROL-2700--en.pdf); [Micro-Epsilon ODC2700 page](https://www.micro-epsilon.com/2d-3d-measurement/optical-micrometer/optocontrol-2700/)
- Trade press: 10 nm resolution, 10 mm range, "sampling rate of 15 kHz and measurement output rate of 5 kHz" — [Process and Control Today](https://www.pandct.com/news/micro-epsilon-introduces-its-best-optical-led-micrometer-yet-with-10-nm-resolution-and-a-10-mm-measuring-range/)
- Conflict: a catalog table labels 15 kHz as the measuring rate — [optoCONTROL catalog](https://www.micro-epsilon.com/fileadmin/download/products/cat--optoCONTROL-ODC--en.pdf)
- ODC2700 inputs: "3x inputs (for both axes) optionally for encoder, zero point, reset, trigger" — [optoCONTROL catalog](https://www.micro-epsilon.com/fileadmin/download/products/cat--optoCONTROL-ODC--en.pdf)
- Averaging and measuring rate set via web interface over Ethernet — [optoCONTROL catalog](https://www.micro-epsilon.com/fileadmin/download/products/cat--optoCONTROL-ODC--en.pdf)
- ODC2600 (40 mm): 2.3 kHz; repeatability ≤ ±1 µm (standard), ≤ ±1.5 µm (Option 209) — [ODC2600 data sheet (distributor copy)](https://www.luchsinger.it/contents/products/data-sheet-optocontrol-2600.pdf); [ODC2600 manual](https://www.micro-epsilon.fr/fileadmin/download/manuals/man--optoCONTROL-2600--en.pdf)
- ODC2500-35: 2.3 kHz, repeatability ≤ 3 µm, resolution 1 µm — [ODC2500 datasheet](http://www.micro-epsilon.pl/download/dat--optoCONTROL-2500--en.pdf)

### Inferences
- ODC2700-10 at 5 kHz output: 200 values/rev at 1500 rpm, 800 at 375 rpm; LED/CCD (no rotating mirror) gives a short exposure (8.5 µs) per image, which favours moving targets.

### Gaps
- Averaging count and sigma convention behind ≤ 0.03 µm (ODC2700) were not visible; single-shot value not found.
- ODC2700 encoder input max. frequency not found.

## Mitutoyo LSM-501S / LSM-503S / LSM-512S with LSM-6200

### Takeaway
Mitutoyo states ±2σ repeatability after long averaging (brochure footnote: 1024-scan average, 1.28 s interval); LSM-501S ±0.04 µm, LSM-503S ±0.11 µm (±0.1 µm on UK shop), LSM-512S ±0.8 µm (some ±0.85 µm). Scan rate 3200 scans/s. Mitutoyo documents runout measurement on revolving workpieces. No single-scan value and no LSM-6200 trigger spec found.

### Cited Findings
- LSM-501S: range 0.05–10 mm; repeatability ±0.04 µm (±2σ per Mitutoyo Europe listing); linearity ±0.5 µm full range, narrow range ±(0.3 + 0.1ΔD) µm; 3200 scans/s — [Mitutoyo laser scan micrometer brochure](https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic.pdf); [Mitutoyo Europe LSM-501S (aeroexpo)](https://www.aeroexpo.online/prod/mitutoyo-europe/product-172092-24251.html)
- Mitutoyo America press release: repeatability ±0.03 µm (LSM-500S), ±0.04 µm (LSM-501S), ±0.11 µm (LSM-503S); 3200 scans/s — [Thomasnet press release](https://news.thomasnet.com/fullstory/laser-scan-micrometers-provide-3-200-scans-sec-474664)
- Footnote: "determined by the value for ±2σ at the measurement of ø25mm workpiece with 1.28sec. interval (1024-time average)"; a related Mitutoyo document uses "1.28 seconds (2048 scans on average)" — [Mitutoyo brochure](https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic-1.pdf). Note: a Ø25 mm workpiece does not fit the LSM-501S range (0.05–10 mm), so this footnote probably refers to the LSM-503S; the exact LSM-501S condition was not visible. 1024 scans in 1.28 s also does not match 3200 scans/s (= 0.32 s) — inconsistency unresolved.
- LSM-503S: 0.3–30 mm, ±0.1 µm (Mitutoyo UK), 3200 scans/s — [Mitutoyo UK shop](https://shop.mitutoyo.co.uk/web/mitutoyo/en_GB/mitutoyo/1299074579504/Laser%20Scan%20Micrometer%20Measuring%20Unit/index.xhtml); ±0.11 µm — [ITM](https://www.itm.com/product/mitutoyo-lsm-503s-laser-scan-micrometer)
- LSM-512S: 1–120 mm, repeatability ±0.8 µm, linearity ±6 µm — [Mitutoyo UK shop](https://shop.mitutoyo.co.uk/web/mitutoyo/en_GB/mitutoyo/1299074579504/Laser%20Scan%20Micrometer%20Measuring%20Unit/index.xhtml); ±0.85 µm — [MRM Metrology](https://mrmmetrology.com/product/lsm-512s-mitutoyo-laser-scan-micrometer/)
- Mitutoyo literature: outside diameter and runout of a rotating bar can be captured simultaneously; "runout measurements on a revolving workpiece and simplified cylindricity measurements" — [Mitutoyo LSM bulletin 1859-544](https://www.cdiweb.com/datasheets/mitutoyo/lsm-laserscanmicrometer.pdf); [Mitutoyo brochure](https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic.pdf)

### Inferences
- Derived (white noise): LSM-501S single-scan ≈ ±0.04 µm × √1024 ≈ ±1.3 µm (if 1024 averages apply); LSM-503S ≈ ±0.11 × 32 ≈ ±3.5 µm.
- 3200 scans/s gives 128 scans/rev at 1500 rpm, 512 at 375 rpm.

### Gaps
- LSM-6200 external trigger/synchronisation input: not found (the 1859-544 bulletin and display unit manual should be checked).
- Explicit LSM-501S footnote condition not confirmed.

## Others (brief): RIFTEK, Zumbach, Sikora, Beta LaserMike, Takikawa, Opto Engineering

### Takeaway
RIFTEK RF656: repeatability 0.1–2 µm depending on version, up to 10 kHz scan, CMOS/TTL sync input with divider. Zumbach ODAC 14XY: 0.16 µm (3σ) at 0.1 s averaging, 2 × 500 scans/s. Sikora LASER 2005 XY (Ø 0.05–5 mm): ±0.1 µm repeatability, 1,200 measurements/s/axis. These are cable/wire in-line gauges; none state single-scan values.

### Cited Findings
- RIFTEK RF656: repeatability options 0.1/0.2/0.5/1/1.5/2 µm; max. scanning frequency up to 10,000 Hz; update rate 500–2000 Hz by option; RF656XY-35: 0.5 µm, 10 kHz; synchronisation input 2.4–5 V (CMOS, TTL); in Trigger Sampling mode the "sampling period" is the division factor for the external sync input; sampling settings "control only the transmission of data" (measurement runs at max. rate) — [RIFTEK RF656 datasheet](https://riftek.com/upload/iblock/400/p16c2ekx7exojkau3tt4l2hp02v6rhyh/Optical_Micrometer_RF656_Series_eng.pdf). No encoder input found for RF656.
- RIFTEK offers an RF800 shaft geometry measurement machine (rotating shafts) — [RIFTEK RF800](https://riftek.com/upload/iblock/045/tlues4q40kp30eli1l9t7e91f022hi07/Shafts_Geometry_Measurement_Machine_RF800_Series_eng.pdf)
- Zumbach ODAC 14XY: repeatability (3σ) 0.16 µm at averaging time 0.1 s; 2 × 500 scans/s; output up to 125 data packages/s — [Zumbach ODAC 14XY datasheet](https://zumbach.com/app/uploads/odac14xy-odac.007.2014.en-1-1.pdf); [Zumbach ODAC](https://zumbach.com/products/odac/)
- Sikora LASER Series 2000 XY: repeatability ±0.1 µm to ±4.0 µm across models; LASER 2005 XY: Ø 0.05–5 mm, accuracy ±0.25 µm, repeatability ±0.1 µm, 1,200/s/axis; other models 500/s/axis; LASER 51 XY 5,000/s/axis — [Sikora LASER Series 2000](https://sikora.net/en/produkt/laserseries2000/); [Sikora catalog](https://sikora.net/wp-content/uploads/Catalog_Insulating_and_Sheathing.pdf). Sigma convention/averaging not stated in extracts; Sikora catalogs disagree on accuracy values.
- Beta LaserMike, Takikawa, Opto Engineering: not researched (tool-call limit).

### Inferences
- Derived: Zumbach 0.1 s at 500 scans/s = 50 scans -> single-scan ≈ 0.16 × √50 ≈ 1.1 µm (3σ) ≈ 0.75 µm (2σ), comparable to Aeroel's explicit single-shot figure.
- 500 scans/s gives only 20 scans/rev at 1500 rpm: too slow for helical cylindricity at that speed.

### Gaps
- Beta LaserMike AccuScan, Takikawa, Opto Engineering: no data collected.

## Rotating parts with encoder/angle-triggered sampling; motion blur

### Takeaway
Use on rotating parts is documented by manufacturers (Mitutoyo: runout and "simplified cylindricity" on revolving workpieces) and in recent literature/patents, and the controllers of Keyence, Aeroel and Micro-Epsilon have encoder inputs. No manufacturer statement on motion blur limits (scan duration vs. surface speed) was found.

### Cited Findings
- Mitutoyo: OD and runout of a rotating bar simultaneously; "runout measurements on a revolving workpiece and simplified cylindricity measurements" — [Mitutoyo LSM bulletin](https://www.cdiweb.com/datasheets/mitutoyo/lsm-laserscanmicrometer.pdf)
- Aeroengine rotor shaft multisensor system: laser triangulation + optical micrometer with synchronized data acquisition; expanded uncertainty 1.2 µm (macro contour), ±1 µm runout — [ScienceDirect, Measurement 2025](https://www.sciencedirect.com/science/article/abs/pii/S0263224125025709)
- Rotation scanning on-machine measurement with optical micrometer subsystem and eccentricity compensation, error < 3 µm — [ScienceDirect, Measurement 2025](https://www.sciencedirect.com/science/article/abs/pii/S0263224125007134)
- Patent US 6549293: thickness and out-of-roundness of elongate workpieces with laser scanners; synchronising the scanners to a trigger signal prevents radial workpiece motion from corrupting results — [US 6549293](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6549293)
- Micro-Epsilon ODC2700 exposure 8.5 µs per image (3 per measurement with video averaging) — [ODC2700 datasheet](https://www.micro-epsilon.com/fileadmin/download/products/dat--optoCONTROL-2700--en.pdf)

### Inferences
- Derived: surface speed at Ø6.5 mm, 1500 rpm = π·6.5 mm·25/s ≈ 510 mm/s. During one 8.5 µs exposure the surface moves ≈ 4.3 µm tangentially, but the shadow edge (tangent point) changes only by the radial change of the profile over that arc, i.e. negligible for a near-round tube. Axial feed 50 mm/s × 8.5 µs ≈ 0.4 µm. So blur is a minor effect; the bigger effect is wobble/runout of a 1–3 m long tube (lateral displacement does not change diameter in a telecentric beam, but bending changes the measured section).
- A shadow micrometer measures a two-point diameter (caliper width) per angle, not radius; with angle-tagged diameters one gets the "width function", which cannot detect odd-lobed out-of-roundness (e.g. 3-lobe). Cylindricity per ISO needs radius data; this is a known limitation (not sourced here, standard metrology).

### Gaps
- No application note quantifying scan-time vs. surface-speed limits for laser scan (rotating mirror) micrometers was found.
- No published encoder-input frequency limits for any of the controllers.

## Repeatability vs. averaging (√N) and explicit single-scan values

### Takeaway
Only Aeroel publishes an explicit single-shot (±2σ) value and the √N rule. Keyence (2,048 averages), Mitutoyo (1024 averages / 1.28 s) and Zumbach (0.1 s averaging, 3σ) state averaged values only; Micro-Epsilon's conditions were not visible.

### Cited Findings
- Aeroel: repeatability = single-shot repeatability / √(averaging scan number) — [Aeroel XLS XY datasheet](https://www.marposs.com/media/9655/d-1/t-file/AEROEL_xls_xy_en.pdf)
- Keyence: 2σ, average 2,048 — [Keyence LS-9030](https://www.keyence.com/products/measure/micrometer/ls-9000/models/ls-9030/)
- Mitutoyo: ±2σ, 1024-time average, 1.28 s — [Mitutoyo brochure](https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic-1.pdf)
- Zumbach: 3σ, averaging time 0.1 s — [Zumbach ODAC 14XY](https://zumbach.com/app/uploads/odac14xy-odac.007.2014.en-1-1.pdf)

### Inferences (derived single-scan ±2σ estimates, white-noise assumption, not datasheet values)
| Product | Stated value | Condition | Derived single scan (±2σ) |
|---|---|---|---|
| Aeroel XLS13XY/1500 | ±0.75 / ±1.5 µm | single shot, Ø ≤ 3 / > 3 mm | (explicit) |
| Aeroel XLS13XY/480 | ±1 µm | single shot | (explicit) |
| Keyence LS-9006D | ±0.03 µm | 2σ, N = 2048, Ø1 mm | ≈ ±1.4 µm |
| Keyence LS-9030(D) | ±0.1 µm | 2σ, N = 2048, Ø10 mm | ≈ ±4.5 µm |
| Mitutoyo LSM-501S | ±0.04 µm | 2σ, N = 1024 (condition not confirmed for 501S) | ≈ ±1.3 µm |
| Mitutoyo LSM-503S | ±0.11 µm | 2σ, N = 1024 (?) | ≈ ±3.5 µm |
| Zumbach ODAC 14XY | 0.16 µm (3σ) | 0.1 s = 50 scans | ≈ ±0.75 µm |
- Against ±10 µm tolerance, all are below ~0.5 × tolerance even as single scans; for the cylindricity of 10 µm (NiTi) the LS-9030 estimate (±4.5 µm) is marginal, while 1–1.5 µm devices leave margin. Averaging within one 2 mm pitch (N ≈ 10–80) would bring all into the sub-µm range, if the noise is white.
- Real gauges also have systematic errors (linearity e.g. LS-9006 ±0.5 µm, LSM-501S ±0.5 µm) that do not average out.

### Gaps
- Whether averaging noise is really white (√N) is not demonstrated by any manufacturer except Aeroel's statement; single-scan measurement on the real device (repeat test with static gauge pin, N = 1) is recommended before relying on derived values.
