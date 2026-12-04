# Form deviations of cold-drawn precision tubes (thin-walled medical tubes, Ø 1–6.5 mm) and consequences for measurement with few probing directions

Research note, 2026-12-04. Method limits: web search snippets only. Full-text fetches of all primary sources (ISO previews on standards.iteh.ai, Zeiss, MDPI, MM Science, mmsonline) failed because those hosts are blocked in this session's network settings. Every number below is therefore taken from search-result excerpts and should be verified against the original before it goes into the thesis. Statements labelled "Inference" are my own derivation (mostly geometry), not sourced.

## 1. Which manufacturing steps produce which form errors?

### Takeaway
Drawing mainly produces 2nd-order shape (ovality/ellipticity) and wall-thickness eccentricity (1st-order shift of bore against OD); final annealing and straightening are named as the main sources of ovality in thin-wall tubes. Odd lobing (3, 5, 7 lobes) is classically attributed to centerless grinding and 3-jaw clamping. No source was found that quantifies form errors specific to NiTi shape setting or helix patterns from rotary straightening.

### Cited Findings
- Cold drawing: a 3D-FE model was developed "to calculate the change in wall thickness, eccentricity, ovality and residual macro-stress state" of cold-drawn tubes; the plug-drawn tube showed greater eccentricity than a tube drawn without plug (sinking). — [MDPI Materials 2013, 6(11), 5118](https://www.doi.org/10.3390/MA6115118)
- Eccentricity of the pre-tube (hollow) influences circumferential material flow during cold drawing and creates a complex residual stress pattern. — [PMC5452786](https://pmc.ncbi.nlm.nih.gov/articles/PMC5452786)
- A fixed mandrel "will not appreciably change tube eccentricity", while a universally pivotal (swivel) mandrel corrects eccentricity by self-centering. — [US3167176A](https://patents.google.com/patent/US3167176)
- Study on mass-produced cold-drawn seamless precision steel tubes: "Cross-sectional ellipticity and thickness unevenness were prevalent, particularly in cold-drawn tubes"; single-pass drawing may be insufficient without close control of tooling, lubrication and process history. (Numbers not retrievable.) — [MM Science Journal, Oct 2025](https://www.mmscience.eu/journal/issues/october-2025/articles/accuracy-of-drawn-seamless-steel-tubes-manufactured-under-real-mass-production-conditions/download)
- Thin-wall tubes "usually develop significant ovality (out-of-roundness) during final annealing, or straightening, or both"; ovality is typically observed at or near the tube end; trimming the end rarely helps because residual stress is fairly uniform along the tube. — [CSI/United Industries: Ovality of Thin Wall Tubing](https://www.csidesigns.com/uploads/resources/Ovality-of-Thin-Wall-Tubing-CSI.pdf)
- Rotary straighteners were developed to reduce ovality and improve straightness; the tube rotates while passing the rolls; "pressure straightening" can round the tube and remove some or all ovality, "bend (offset) straightening" is the main straightening action; six-roll design is standard. — [The Fabricator / Tube & Pipe Journal](https://www.thefabricator.com/tubepipejournal/article/tubepipeproduction/rotary-straighteners-for-tube-and-pipe)
- Cross-roll straightening patent: crush between opposing rolls is set slightly below the tube OD, deforming the tube into an oval, so ovality and bend are corrected in the same pass. — [US8783085 (Method for straightening tube and straightening roll)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8783085)
- Cross-roll straightener: stock advances in rotary motion through a curved pass and is flexed through at least one pitch of its surface. — [US3187536A](https://patents.google.com/patent/US3187536A)
- Centerless grinding: "a classic example of an induced 3rd harmonic"; process dynamics "typically impose an odd number of undulations per revolution". — [Zeiss roundness presentation](https://qualityforum.zeiss.com/migration/images/137_4d259755121e565ba523c94e67af1ccb.pdf); [MMS: How to get form measurements right, Part 2](https://mmsonline.com/articles/steps-for-getting-form-measurement-right-part-ii)
- Centerless grinding lobe count depends on set-up: with low work-center height odd polygons dominate, most frequent triangle, then pentagon and heptagon; larger blade angle and higher moment of inertia favour odd polygons; higher work support makes even polygons more frequent. — [J-STAGE, J. Japan Soc. Precision Eng. vol. 24 no. 276](https://www.jstage.jst.go.jp/browse/jjspe1933/24/276/_contents/-char/en); [PMPA "pseudo-round"](https://www.pmpa.org/tag/pseudoround/)
- A steady rest set too low has a direct impact on tri-lobing (centerless). — [Quality Magazine: Controlling roundness](https://www.qualitymag.com/articles/85460-quality-101-controlling-roundness)
- 3-jaw chuck produces 3-lobed parts; centerless grinder may produce 5 lobes. — [MMS: A pragmatic approach to form measurement](https://www.mmsonline.com/columns/a-pragmatic-approach-to-form-measurement)
- High-order lobing is "often caused by chatter, vibration and processing marks" and matters more for function than fit. — [Taylor Hobson roundness booklet (Scribd copy)](https://www.scribd.com/doc/266373500/Brochure-Roundness-Booklet)
- NiTi shape setting: part is constrained on a mandrel/fixture and heated; typical about 500 °C and > 5 min (400 °C / 1–2 min possible), followed by water quench or rapid air cooling; parameters found experimentally per part. — [Johnson Matthey: Nitinol shape setting](https://matthey.com/en/products-and-services/medical-components/resource-library/nitinol-shape-setting)
- Seamless NiTi tube: optimal OD and wall control with a hard mandrel (harder than the NiTi); hollows often show 99+ % concentricity. — [ASTM F2633 preview (via iteh)](https://cdn.standards.iteh.ai/samples/105051/0f9b5114bf3c4225adc361b919ce78e6/ASTM-F2633-19.pdf)

### Inferences
- For a drawn and straightened tube (no grinding) the expected dominant shape term is the 2nd harmonic (ovality); for an OD-ground hypotube, odd lobing (3, 5, 7) is plausible in addition. Whether the tubes in this project are OD-ground is a question for the supplier.
- Rotary straightening rotates the tube while it advances, so any ovality imprinted by the rolls would be expected to have its major axis rotating along the length (a helix-like orientation pattern). This is a mechanism-based inference; no source quantifying it was found.

### Gaps
- No source quantifies helix/twist form patterns from rotary straightening, or the pitch of such patterns.
- No data on form changes (ovality) caused by NiTi shape setting / straight annealing of tubing.
- No published harmonic spectra for medical hypotubes (Ø 1–6.5 mm).

## 2. Published measurements and typical ovality values

### Takeaway
Hard published ovality values for small medical tubes were not found. Standards and suppliers specify OD tolerance, wall tolerance and concentricity, but (in the excerpts found) no ovality limit for NiTi. General ASTM stainless tubing (A1016 language) gives a thin-wall ovality allowance of 0.5 mm for OD ≤ 25.4 mm, which is far looser than medical OD tolerances.

### Cited Findings
- ASTM F2063 covers NiTi material (chemistry, trace elements); dimensional and concentricity requirements for NiTi tube are in ASTM F2633, which applies to tube ≤ 10 mm nominal OD and ≤ 2 mm wall. Concentricity is calculated from max. and min. wall thickness on a transverse cross-section; max. wall is the largest of no fewer than four individual wall measurements. — [ASTM F2633-19 preview](https://cdn.standards.iteh.ai/samples/105051/0f9b5114bf3c4225adc361b919ce78e6/ASTM-F2633-19.pdf); [ASTM F2633-19 catalogue](https://standards.iteh.ai/catalog/standards/astm/5924420d-43ef-42e6-9273-5f1655a8a98c/astm-f2633-19)
- Viant NiTi tubing: concentricity 10 % max (of wall thickness) per ASTM F2633 method; wall tolerance ± 8 % for stent-grade tube; OD tolerance may be larger for high OD/wall ratio. — [Viant Nitinol Tubing](https://viantmedical.com/wp-content/uploads/2025/02/Viant-Nitinol-Tubing-CB.pdf); [Viant Nitinol Tubes](https://viantmedical.com/wp-content/uploads/2023/08/Viant-Nitinol-Tubes.pdf)
- Resonetics NiTi tubing: OD tolerances roughly ± 0.0003" to ± 0.001" (≈ ± 7.6 µm to ± 25.4 µm) depending on size, concentricity targets > 90–95 %, OD/ID ratio 1.11–2.67; no ovality figure. — [Resonetics Nitinol Tubing](https://resonetics.com/?p=1088)
- Thin-wall ovality allowance (A1016 general requirements, used by A269): OD ≤ 1 in. [25.4 mm]: 0.020 in. [0.5 mm]; over 1 in.: 2.0 % of specified OD. (Secondary source, Scribd copy; verify.) — [ASTM A1016 (Scribd copy)](https://www.scribd.com/document/536831816/A1016A1016M)
- ASTM "thin wall" definition: wall ≤ 3 % of OD or ≤ 0.020 in.; rule of thumb for thin-wall ovality: ≈ 0.010 in. per inch of OD for OD ≤ 1.5 in. (≈ 1 % of OD). — [CSI: Ovality of Thin Wall Tubing](https://www.csidesigns.com/uploads/resources/Ovality-of-Thin-Wall-Tubing-CSI.pdf)
- ASTM A632 scope: small-diameter austenitic stainless tubing, OD < 12.7 mm down to 1.27 mm, wall < 0.065 in. (No ovality table found in excerpt.) — [ASTM A632](https://store.astm.org/a0632-19r25.html)
- Ovality definition in trade practice: difference between max. and min. OD at one cross-section, a "total spread". — [Fine Tubes: Tube definitions and tolerances](https://www.finetubes.co.uk/resources/technical-reference-library/tube-definitions-and-tolerances)
- Görög & Görögová (2020) decomposed measured roundness profiles of drawn tubes into harmonic components and tracked mean amplitude and standard deviation of each harmonic as a stability measure (values not retrieved). — [Manufacturing Technology 2020, 20(3):307-312](https://mt.ujep.cz/artkey/mft-202003-0015_stability-analysis-of-roundness-profiles-of-drawn-tubes.php); Fourier method paper: [Görög et al. (yadda)](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-6187a6bb-ba9d-4edc-aed9-ede80aad4115/c/gorog.pdf)
- Ovality is a classic low-order harmonic; the 2nd harmonic is used to characterise ovality-type shapes. — [Taylor Hobson booklet (Scribd)](https://www.scribd.com/doc/266373500/Brochure-Roundness-Booklet); [euspen ICE18136](https://www.euspen.eu/knowledge-base/ICE18136.pdf)

### Inferences
- For medical tubes the OD tolerance band (about ± 8–25 µm per Resonetics) effectively bounds ovality if the OD tolerance is applied to every two-point diameter (ISO 14405 default 2-point size). Then Dmax − Dmin ≤ tolerance width. This depends on how the drawing specifies the size; check the project's drawing/specification.

### Gaps
- No ovality limit found in ASTM F2063/F2633 excerpts; full text needed.
- No manufacturer ovality spec from Fort Wayne Metals, Confluent, Minitubes, Accu-Tube or K-Tube found; must be requested from suppliers.
- No published harmonic amplitude data (µm per harmonic order) for drawn or ground hypotubes.
- No data on axial waviness wavelengths of drawn tubes.

## 3. Two-point (diameter) vs. radial (roundness) measurement

### Takeaway
A two-point diameter measurement sees only even harmonics; odd lobes (3, 5, 7 …) are invisible because each lobe sits opposite a flat. For a pure even harmonic of radial amplitude A the diameter varies by 4A, i.e. Dmax − Dmin = 2 × RONt (inference, see derivation). A shadow micrometer measures caliper width (distance between two parallel tangents), which also stays constant for odd-lobed constant-width shapes.

### Cited Findings
- On a three-lobed part any two-point measurement gives a constant diameter because each lobe is geometrically opposed by a flat; the effective (clearance) diameter is larger than the gauge reading. — [MMS: A pragmatic approach to form measurement](https://www.mmsonline.com/columns/a-pragmatic-approach-to-form-measurement)
- A two-point contact system measures diameter variation whenever there is an even number of lobes, regardless of number. — [MMS: Determining out-of-roundness at the point of manufacture](https://www.mmsonline.com:443/articles/determining-out-of-roundness-at-the-point-of-manufacture)
- Pseudo-rounds have odd numbered crests and, because high spots are exactly opposite low spots, "always have a constant 'Miked' dimension". — [PMPA pseudo-round](https://www.pmpa.org/tag/pseudoround/)
- Odd lobes require an odd number of contacts (usually three); 3-jet air plugs at 120° cover 3, 5 and 7 lobes for most bores; for ODs a V-block reveals the effective diameter. V-block included angle for N lobes: 2A = 180° − 360°/N; for N = 3: 60°. A 90° V-block does not reveal 3-lobing. Asymmetric lobing cannot be measured this way. — [MMS](https://www.mmsonline.com/columns/a-pragmatic-approach-to-form-measurement); [PMPA centerless grinding](https://pmpa.org/tag/centerless-grinding)
- Rotating-spindle or least-squares methods with four or more points are more accurate for a roundness value; averaging two-point measurements limits accuracy. — [Keyence: Measuring roundness](https://www.keyence.com/ss/products/measure-sys/gd-and-t/form-tolerance/roundness.jsp)
- Shadow optical micrometers measure the edges of the shadow of a collimated beam; dual-axis micrometers give average diameter and ovality and detect defects that do not encircle the product. — [Keyence measurement library](https://www.keyence.com/ss/products/measure/library/type/optical.jsp); [LaserLinc laser micrometers](https://www.laserlinc.com/laser_micrometers.html)

### Inferences (geometry, own derivation)
- Radius profile r(θ) = R + Σ Aₙ cos(nθ + φₙ). Two-point diameter D(θ) = r(θ) + r(θ+π) = 2R + Σ Aₙ[1 + (−1)ⁿ] cos(nθ + φₙ). Odd n cancel completely, even n appear doubled (2Aₙ).
- Pure ovality (n = 2, amplitude A): RONt (peak-to-valley about the centre) = 2A; Dmax − Dmin = 4A = 2·RONt. Conversely RONt ≈ (Dmax − Dmin)/2 holds only if the even harmonics are the whole profile; any odd content adds to RONt without showing in D.
- D(θ) has period 180° (D(θ+π) = D(θ)). So one fixed two-point direction sees the complete diameter function after 180° of rotation; more rotation adds no new information about D in that section.
- A shadow micrometer measures caliper (Feret) width, not strictly opposite surface points. For small form deviations (amplitudes ≪ R) the caliper width equals r(θ)+r(θ+π) to first order, so the same harmonic rule applies. Exact constant-width curves (Reuleaux-type) give constant width in every direction.
- The 1st harmonic (eccentricity/centre offset) also cancels in D. In a shadow measurement on a rotating tube, runout of the tube axis therefore does not change D, as long as the tube stays inside the measuring field and focus depth (inference; check instrument specs).
- Two probing directions at 90° (dual-axis micrometer) sampled while the tube rotates give the same information as one direction, just twice as fast in angle; they still cannot see odd harmonics. Seeing odd harmonics needs either a radial measurement against a fixed reference (rotation axis, V-block, three contacts) or ≥ 3 non-opposed probes.

### Gaps
- No source quantifying how much odd lobing typical drawn (not ground) medical tubes carry. If small, a 2-point measurement loses little; this cannot be confirmed from the found sources.

## 4. ISO 12181-2 filter (UPR), sampling, ISO 12180 cylindricity, ISO 1101

### Takeaway
Standard UPR cut-offs are 15, 50, 150, 500 (and 1500) UPR with Gaussian filtering in current practice; required sampling is about 7 points per UPR (e.g. 50 UPR → ≥ 350 points). ISO 12181-2:2011 and ISO 12180-2:2011 do not set default values for UPR, tip radius or association method, so the drawing must state them. For small diameters (< 8 mm) 15 UPR is recommended for consideration instead of 50 UPR.

### Cited Findings
- ISO 12181-2:2011 defines the complete specification operator for roundness of complete roundness profiles; it does not specify defaults for filter UPR, probe tip radius and association method, so a specification must state them. A longwave-pass filter is needed because stylus filtering alone can create spurious high-frequency content. — [ISO 12181-2:2011 (iteh catalogue)](https://standards.iteh.ai/catalog/standards/iso/d81c0b69-2634-41fa-8213-05652b7375f0/iso-12181-2-2011); [ANSI preview](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+12181-2-2011.pdf)
- Minimum sampling and tip-to-radius values (secondary summary of EN ISO 12181-2): 15 UPR → ≥ 105 points, d:r ≥ 5; 50 UPR → ≥ 350, d:r ≥ 15; 150 UPR → ≥ 1050, d:r ≥ 50; 500 UPR → ≥ 3500, d:r ≥ 150 (consistent with 7 points per UPR). Verify against the standard text. — [Quality Magazine: Form measurement back to basics](https://qualitymag.com/articles/94795-form-measurement-back-to-basics)
- Historically 50 UPR was the default; for diameters < 8 mm a 15 UPR filter rather than 50 UPR should be considered; worked example: 4 mm cylinder at 15 UPR, d:r = 5 → tip radius ≤ about 0.8 mm. — [Quality Magazine](https://qualitymag.com/articles/94795-form-measurement-back-to-basics); [MMS Part 2](https://mmsonline.com/articles/steps-for-getting-form-measurement-right-part-ii)
- Internationally accepted cut-offs: 15, 50, 150, 500, 1500 UPR. — [Taylor Hobson booklet (Scribd)](https://www.scribd.com/doc/266373500/Brochure-Roundness-Booklet)
- With a band 15–500 UPR, the 15th and 500th harmonics are attenuated by 25 % (2CR filter: 50th harmonic attenuated by 25 % at 50 UPR). Instrument-specific, not from ISO text. — [Zeiss roundness presentation](https://qualityforum.zeiss.com/migration/images/137_4d259755121e565ba523c94e67af1ccb.pdf)
- ISO 12180-2:2011 (cylindricity specification operators): ISO/TC 213 has not set defaults for UPR, tip radius or reference cylinder; the Gaussian filter is current practice and the filter choice affects cylindricity results; generatrix profiles have different harmonic assessment capabilities. One catalogue listing (NEN-EN-ISO 12180-2, marked inactive) claims a default operator exists; not confirmed. — [ISO 12180-2:2011 catalogue](https://standards.iteh.ai/catalog/standards/iso/cca7eedc-c8e8-4f29-9d26-3029faa6d0ea/iso-12180-2-2011); [ISO/TS 12180-2:2003](https://www.iso.org/standard/38354.html); [NEN listing](https://standards.globalspec.com/std/10340614/nen-en-iso-12180-2)

### Inferences
- If the instrument samples D(θ) continuously while the tube turns, the "7 points per UPR" rule applied to the diameter function means ≥ 105 samples per 360° for 15 UPR, i.e. ≥ 52–53 samples per 180° (because D repeats every 180°). For only ovality (n = 2) and n = 4, a few dozen samples per 180° are ample; for 50 UPR equivalence it would be ≥ 175 samples per 180°.
- A 2-point/shadow measurement is not a roundness measurement in the sense of ISO 12181 (no reference circle, odd harmonics missing). Results should be named "diameter variation" or "2-point ovality" and not RONt, unless odd harmonics are shown to be negligible by a reference measurement on a roundness instrument.
- ISO 1101 cylindricity (zone between two coaxial cylinders) also contains taper, barrel and bow of the generatrix plus all odd harmonics; a 2-point helical scan cannot fully evaluate it. It can evaluate even-harmonic diameter variation and diameter along the axis (taper, barrel/waist).

### Gaps
- Exact default values in ISO 12180-2 / ISO 12181-2 (if any) and the exact sampling rule in the standard text were not verifiable (full text blocked).
- ISO 1101 text itself was not retrieved; the cylindricity zone definition above is general knowledge, not sourced here.

## 5. Helical scan with pitch 2 mm and continuous 2-point diameter: is ≥ 180° per window enough?

### Takeaway
Geometrically yes for even harmonics in a single cross-section: the 2-point diameter function repeats every 180°, so 180° of rotation contains Dmax and Dmin of the diameter function. With a helix, however, 180° of rotation spans 1 mm of axial travel at 2 mm pitch, so axial changes (taper, waviness) mix into the "ovality" value. No source discusses helical 2-point scanning of tubes directly; this section is inference.

### Cited Findings
- (Only the general facts from sections 3 and 4 apply; no source on helical 2-point scanning of tubes was found.)

### Inferences
- Pitch p = 2 mm per revolution → axial travel per 180° = 1 mm. A window of 180° therefore averages over 1 mm of tube length. If D changes along the axis by ΔD per mm (taper), the window value Dmax − Dmin contains up to that taper share in addition to ovality. Correction: remove a linear trend in D over the window (or over several windows) before taking Dmax − Dmin, or compare windows 180° apart.
- Axial waviness with wavelength λ is resolved only if the axial sampling (1 mm per 180° window, 2 mm per revolution) is fine enough; by Nyquist, structures shorter than about 2 × the window length (≈ 2 mm for 180° windows) cannot be separated from ovality. Typical axial waviness wavelengths of drawn tubes were not found (gap), so it is open whether this matters.
- If the ovality axis rotates along the length (possible after rotary straightening, see section 1), a short window (180°) is preferable to a long one, because over a longer window the major axis turns and Dmax − Dmin is smeared.
- 180° is the minimum. Slightly more (e.g. 200–220°) gives overlap at the window edges and makes the extremes more robust against noise at the window boundaries; this is a practical suggestion, not a sourced rule.
- Odd harmonics stay invisible however the window is chosen. A one-time reference measurement of a few tubes on a radial roundness instrument (or V-block 60° check) would show whether odd lobes are relevant for the tubes used.

### Gaps
- No published axial waviness wavelengths or amplitudes for drawn hypotubes.
- No source on helical-scan strategies for 2-point diameter on rotating tubes.
- Lateral runout/whirl of a thin tube during rotation (bow of the tube) and its effect on the shadow measurement was not researched.
