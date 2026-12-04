# Cross-section (XS) update from HITRAN — working log

Branch: `claude/hitran-cross-sections-lblrtm-2ofeva` on the fork `matt-alvarado/CLBLM`
(the single development branch; the second session's `claude/magical-shannon-tzwkc5`
was fast-forwarded into it on 2026-12-02)
(CLBLM only; LBLRTM and the
`cross-sections` repository are not changed). Started 2026-12-02. This file is a
running record of sources, choices, bugs found and open items; update it with every
change on the branch. Session handoff (conversation summary, next steps, traps):
`docs/HANDOFF.md`. Scripts and intermediate data: `tools/xs_update/README.md`.

Status (2026-12-02, second session): CLBLM code changes, all default profiles **and the
HITRAN cross-section files** are done and pushed: 759 files (1.9 GB) in
`clblm_data/spectroscopy/xs/hx/` and a new real `clblm_data/spectroscopy/xs/FSCDXS`
(278 records, 138 molecule names, 136 recognised by CLBLM). Work from the second
session is on branch `claude/magical-shannon-tzwkc5` (same fork), which starts from the
tip of `claude/hitran-cross-sections-lblrtm-2ofeva`. End-to-end CLBLM runs with a TAPE3
from the AER v3.9 line file now pass (section 7); they exposed four pre-existing CLBLM
bugs on the XS pressure-convolution path, fixed on this branch (5.1).

## 1. Scope

| Group | Meaning | Count |
|---|---|---|
| A | Molecules already in LBLRTM/CLBLM for which HITRAN has newer, lower-pressure or more-temperature data | 22 updated (of 44 checked) |
| B | Molecules new to CLBLM for which HITRAN has sub-atmospheric (< 700 Torr) data, plus OClO and NO3 | 95 new XS molecules |
| C | Molecules with only near-atmospheric (>= 700 Torr) data (484 HITRAN entries) | not added |

Full inventory of HITRAN cross sections vs. LBLRTM (minimum pressure, temperatures at
minimum pressure, lowest pressure per temperature): `tools/xs_update/hitran_xsc_inventory.md`.

## 2. Sources

### Cross sections
- HITRANonline cross-section database, https://hitran.org/xsc/ (metadata pulled
  2026-12-02 via the public `/xsc/get-meta` endpoint: 619 molecules, 3278 data sets;
  per-data-set literature references from the same endpoint).
- Data files are served at `https://hitran.org/data/xsec/<filename>`; the file names
  are only available through the HITRAN API (`/api/v2/<key>/cross-sections`), which
  needs the user's HITRAN API key (`HITRAN_API_KEY` environment variable).
- Existing AER/LBLRTM files (`cross-sections/xs`, `FSCDXS`) for molecules not updated.
  (An earlier plan also kept a ClONO2 1320-1680 cm-1 piece from the old files; that
  piece does not exist, see 4.4 and 5.2.)
- File names: HITRAN API v2, `GET /api/v2/<key>/cross-sections?id__in=<ids>` (tested
  2026-12-02; returns `content.data[]` with `id`, `filename`, `temperature`,
  `pressure`, `numin`, `numax`, `npnts`). The ids from `/xsc/get-meta` are the API ids:
  T and p of all 817 records agree with `plan.json`. Saved in
  `tools/xs_update/data/headers.json` (no key in it).

### Default (standard) profiles, reference year 2020
- AGAGE 12-box model public release 20260814 (Western et al., ESSD 17, 6557-6582,
  2025; Prinn et al., ESSD 10, 985-1018, 2018), https://doi.org/10.5281/zenodo.21924959,
  CC-BY-4.0. 2020 global annual mean mole fractions.
- WMO/UNEP Scientific Assessment of Ozone Depletion 2022: Chapter 1 Table 1-1 (2020
  mole fractions) and Annex Table A-5 (abundances, footnote A2 = 2020, A3 = 2016).
- Droste et al., ACP 20, 4787-4807, 2020 (Cape Grim PFC records to end-2017 with
  2010-2017 growth).
- Ivy et al., ACP 12, 7635-7645, 2012, and companion atmospheric-history paper
  (2011 global means of heavy PFCs).
- Existing CLBLM `AMOLX` profiles (columns 5, 6, 11, 20) used as vertical-shape
  templates.
- NASA ATom merged data, DC-8 MER-WAS and MER-TOGA, ATom-1 to -4 (2016-2018), ORNL
  DAAC dataset 1581, https://doi.org/10.3334/ORNLDAAC/1581 (Earthdata token; the public
  ESPO archive copy was unreachable on 2026-12-02).
- Waugh and Hall, Age of stratospheric air: theory, observations, and models, Rev.
  Geophys. 40, 1010, 2002 (mean age of air used above the ATom ceiling).
- CCMI-2022 CESM2-WACCM refD2 r1i1p1f1 monthly zonal means (`AmonZ` brono2, cl2o2,
  oclo, version v20230407), CEDA, Open Government Licence v3,
  https://catalogue.ceda.ac.uk/uuid/7b8f6c90cadf443e92fd39fb30f047b0/ (refD1 ends in
  2018, so refD2, which starts in 2015, provides 2020).

## 3. Code changes (CLBLM)

| Commit | Change |
|---|---|
| `0b7bd31` | `MX_XS` 50 -> 150; 95 new ALIAS/XSMASS entries (indices 45-139); new `MX_XS_TEMP=12`, `MX_XS_SPEC=6`; hard-coded `(6,5,MX_XS)`/`(5,MX_XS)` arrays sized from them; FSCDXS reader accepts > 6 temperature files; temp-file suffix `I1,I3.3` |
| `b9113a9` | `AMOLX` has `MX_XS` columns; 2020 default profiles for 14 long-lived species; -99 = no default; `checkStdXsProfile` stops the scene writer if a default is requested for a molecule without one |
| `5802d76` | HFC-32 and HFC-23 default profiles rescaled to 2020 |
| `c365efe` | WACCM 2020 default profiles for OClO, BrONO2, ClOOCl; NO3 no default |
| `d6e7cec` | ATom default profiles for 13 short-lived VOCs; 7 more get no default |
| `cfd2998` | CHCl3 and 1,2-DCE ATom profiles rescaled to the AGAGE 2020 surface means |
| `e078eee`, `f621661`, `522b6e4`, `fadb27e`, `1be60c6` | this log, `tools/xs_update/` scripts, status updates |
| `8aa2de1` | `docs/HANDOFF.md`, `tools/xs_update/README.md`, intermediate data in `tools/xs_update/data/`, README pointer |

Source files touched: `src/common/clblm_ConstParam.f90` (MX_XS, MX_XS_TEMP, MX_XS_SPEC,
NXS_DEF, ALIAS, XSMASS), `src/clblm_src/clblm_ODLAY_XSect.f90` (limits, FSCDXS reader,
array sizes, temp-file names), `src/clblm_src/clblm_ODLAY.f90` (array declarations),
`src/scene_tool/scene_ModelAtm.f90` (AMOLX size and default profiles),
`src/scene_tool/scene_Profile.f90` (`checkStdXsProfile`).

### FSCDXS format extension
Columns 1-60 unchanged (`A10,2F10.4,F10.8,I5,5X,I5,A1,4X`). File names occupy
`max(6,NTEMP)` ten-character slots from column 61; the line/XS preference flag (`I5`)
follows the last slot (columns 121-125 when `NTEMP <= 6`, so all existing lines read
as before). LBLRTM cannot read lines with `NTEMP > 6`; LBLRTM is pinned to the old
`cross-sections` commit and is not affected.

### Files and locations
- New XS files: `clblm_data/spectroscopy/xs/hx/XnnnBmm` (`nnn` = CLBLM ALIAS index,
  `B` = band letter A-F, `mm` = temperature index in ascending T). Names fit the
  10-character `XSFILE` limit (`hx/X005A01`).
- `clblm_data/spectroscopy/xs/FSCDXS` becomes a real file (was a symlink to the
  submodule); `xs/` stays a symlink to `cross-sections/xs` for unchanged molecules.
- Header of new files: AER format 91 (`A10,2F10.4,I10,3G10.3,3A10`), pressure in Torr
  with `SOURCE(3)='      TORR'`, data `10E10.3`. All temperature files of a band share
  one wavenumber grid (required by `XSECTM`).

## 4. Choices

### 4.1 Selection of HITRAN data sets (`tools/xs_update/plan2.py` -> `plan.json`)
1. All IR+UV data sets of a molecule; UV only for BrO, OClO, NO3, NO2, SO2, HCHO (their
   IR is handled by line parameters). O3 and N2O excluded (line + continuum molecules).
2. Data sets with T > 400 K dropped (combustion data).
3. Data are grouped into *series* by HITRAN reference id and spectral range; HITRAN
   series split over several reference ids (identical ranges, pressures within 2x) are
   merged (e.g. PAN 250/273 K + 295 K).
4. Within a series: temperatures within 2 K are clustered; one pressure tier is chosen
   (lowest of <=1, <=15, <=60, <=250 Torr whose T span is within 30 K of the series
   span) to avoid alternating pressures; clusters outside that tier's T range are kept
   with their lowest pressure (e.g. HCFC-22 7.5 Torr at 191-270 K plus 294.5 K at
   351 Torr).
5. Between series covering the same wavenumbers: eligible = T span (inside 180-310 K)
   within 50 K and >= 60% of the best; single-temperature series only beat
   multi-temperature data at >= 10x lower pressure; then lowest pressure class, wider
   range, lower median pressure. Rationale: LBLRTM/CLBLM use the lowest pressure data
   possible and broaden with the pseudo-Voigt scanning function, but need T coverage.
6. Remaining gaps are filled by the widest multi-temperature series (usually PNNL,
   760 Torr N2, 278/298/323 K); pieces < 50 cm-1 dropped; at most 6 bands per molecule.
7. Group A molecules where HITRAN's best data equal what CLBLM already uses are left
   untouched: CFC-13, CFC-114, CFC-115, HCFC-21, HCFC-123, HCFC-124, HCFC-225ca,
   HCFC-225cb, HFC-125, HFC-143a, HFC-152a, HFC-236fa, HFC-245fa, HCHO, NO2, PAN,
   glycolaldehyde, acetic acid, furan, NF3.
8. Group A updated: acetone, CCl4, CFC-11, CFC-12, CFC-113, C2F6, CF4, isoprene,
   propene, HCFC-141b, HCFC-142b, HCFC-22, HFC-134a, HFC-23, HFC-32, CH3CN, ClONO2,
   N2O5, HNO4, SO2 (UV), SF6, BrO (see 5.1).

### 4.2 Sampling and storage
- Native HITRAN sampling kept (user choice; ~2.0 GB). Each band is linearly
  interpolated onto one common grid (finest native spacing of its files).
- Plain git (no LFS), user choice. Commit the ~2 GB of `hx/` files in batches
  (GitHub limits: 100 MB per file, 2 GB per push; largest expected file ~60 MB).
- Branch: first kept local by user choice, then pushed to the user's fork
  `matt-alvarado/CLBLM` (2026-12-02). No pull request.

### 4.3 Names
- New ALIAS names <= 10 characters (`tools/xs_update/newnames.json`); none clash with
  line-molecule names. Ethane and methanol are `ETHANE`/`METHANOL` (not `C2H6`/`CH3OH`)
  so they are not merged with the line molecules; do not include both line and XS
  amounts for the same gas in overlapping regions.
- Molecular masses computed from HITRAN formulae (`molmass.py`).

### 4.4 FSCDXS line/XS flags
CF4, SF6, ClONO2: 2 (XS preferred), as before. CH3CN: 1 (lines preferred) on the band
overlapping the old flag-1 band (867-1158 cm-1), else 0. All new molecules: 0.
ClONO2 has no cross sections between 1320 and 1680 cm-1. The first session planned to
keep that piece from the old 33-40 Torr files `xs/CLOBT1-4`, but those files contain
only 1260.0011-1320.0007 cm-1 (39825 points); the old FSCDXS record claimed
1260.0011-1789.9760 cm-1, which was wrong (5.2). HITRAN has none there either (ClONO2:
750-830, 1260-1320, 1680.1-1790 cm-1 only). The new FSCDXS has three ClONO2 bands:
750.0004-829.9989 (4 T), 1260.0011-1319.9996 (4 T), 1680.1-1789.9286 (2 T), flag 2.

### 4.5 Default profiles (`gen_xsprof.py`)
- Reference year 2020; one profile per molecule on the 50-level AFGL grid (ppmv),
  used whenever the standard XS profile is selected.
- Long-lived halogenated species: 2020 global surface mean x normalized shape of an
  existing profile with comparable lifetime (CFC-11, CFC-12, CF4, or the generic
  HFC/HCFC shape). Values and sources are in the table in section 6 and in comments
  in `scene_ModelAtm.f90`. Estimates: n-C4F10, n-C5F12, i-C6F14, n-C7F16 extrapolated
  from end-2017 (Droste et al.); n-C8F18 is the 2011 value (Ivy et al.).
- Laboratory/source-only species (no background abundance), biomass-burning tracers
  and Titan nitriles: no default (-99), user must supply a profile (user decision).
- HFC-134 (CHF2CHF2): no atmospheric measurements found (only HFC-134a) -> no default.
- HFC-32 and HFC-23 rescaled to 2020: 24.9 ppt (AGAGE; WMO 2022 gives 23.2 ppt) and
  33.7 ppt.
- Stratospheric radicals (user choice: WACCM): OClO, BrONO2 and ClOOCl from CESM2-WACCM
  (CCMI-2022 refD2, 2020): annual, cos(lat)-weighted global mean of the monthly zonal
  means, fill values (below ground) masked, log-p interpolated onto the CLBLM US Standard
  pressure grid (`PMATM(:,6)`); 1000 hPa value below 1000 hPa, 0 above the model top
  (0.03 hPa, ~70 km). Peaks: BrONO2 ~8.7 ppt at ~30 km, ClOOCl ~12 ppt at ~20 km (annual
  global mean dominated by polar spring), OClO ~1.7 ppt at 20-25 km and a second
  maximum ~7 ppt at 40-45 km. The upper-stratospheric OClO maximum is present at all
  latitudes in the model (5-11 ppt at 3 hPa); it is a model feature, not checked
  against observations. Monthly means mix day and night.
- Short-lived VOCs from ATom (`tools/xs_update/atom_vocs.py`): all four deployments
  pooled (annual); samples placed on the US Standard altitude from static pressure and
  binned on the CLBLM levels 0-11 km (+-0.5 km); median per 10-degree latitude band
  (robust to plumes), bands averaged with cos(lat) weights; a level needs >= 30 samples
  in >= 12 latitude bands. Below-detection-limit samples (-8888) count as 0. The
  11.5-12.5 km bin is not used (above the ATom profiling ceiling, cruise legs only;
  light alkanes were biased high there). The 11 km value is held to a nominal
  global-mean tropopause of 14 km; above that x(z) = x(14 km) exp(-age(z)/tau) with
  age 0 at 14 km, 4.5 yr at 30 km, 5 yr above 35 km (Waugh and Hall 2002) and tau the
  tropospheric lifetime (WMO 2022 Annex: ethane 76 d, propane 15 d, n-butane 6.5 d,
  isobutane 7 d, n-pentane 4 d, benzene 10 d, toluene 29 d, ethanol 4.1 d,
  acetaldehyde 0.8 d, CHCl3 183 d, 1,2-DCE 82 d; from k_OH x 1e6 cm-3: methanol
  12.9 d, DMS 1.7 d). Using tropospheric lifetimes makes the stratospheric values too
  low (e.g. ethane ~25 ppt at 16 km vs ~100 ppt observed at mid-latitudes); the
  stratospheric part is < 1% of the column. ATom years (2016-2018) are used as-is
  for 2020, except CHCl3 and 1,2-DCE, whose ATom profiles are scaled so the surface
  value equals the AGAGE 2020 global mean (8.42 and 6.74 ppt; ATom near-surface 12.0
  and 8.8 ppt; user decision 2026-12-02).
- Surface values (ppt): ethane 627, propane 106, n-butane 18.7, isobutane 10.6,
  n-pentane 3.7, benzene 16.5, toluene 0.6, DMS 12, CHCl3 8.42 (AGAGE-scaled), 1,2-DCE 6.74 (AGAGE-scaled),
  methanol 480, ethanol 18, acetaldehyde 151.
- No default: o-, m-, p-xylene (median below the ~3 ppt WAS detection limit at all
  levels; WAS also reports only m+p together); trans-2-butene, cyclopentane,
  cyclohexane, neopentane (not measured in ATom).
- NO3: no default. It is not in the CCMI-2022 CESM2-WACCM output (no `no3` variable in
  any table); it is a nighttime radical with a strong diurnal cycle.
  (`tools/xs_update/waccm_radicals.py`)

## 5. Bugs and issues found

### 5.1 Fixed on this branch
- **BrO double counting**: old FSCDXS lists the 228 K and 298 K files as two
  overlapping bands, so both are added. Now one band with two temperatures.
- **CLBLM `NumXSectMol=39` < 44 ALIAS entries**: selecting the standard profile for
  SF6, furan, acetic acid, glycolaldehyde or propene (indices 40-44) indexed past the
  end of `AMOLX`. Now `MX_XS` columns; these five have no default (-99, also none in
  LBLRTM) and stop with a message.
- **Hard-coded array sizes**: `XSTEMP/PDX/XSMAX(6,5,MX_XS)`, `NFILEX/V1FX/...(5,MX_XS)`
  while the reader allowed 6 bands (CH3CN has 6). Now sized from `MX_XS_TEMP/SPEC`.
- **Temp-file names** `TMPX` + `(I1,I2.2)` overflow for > 99 selected XS molecules;
  now `(I1,I3.3)`.
- **HFC-32 / HFC-23 defaults** were ~2008-2010 levels (3.85 and 21.4 ppt); rescaled.

- **ClONO2 band B range in the old FSCDXS**: listed 1260-1789.976 cm-1 for files that
  hold 1260-1320 cm-1. Replaced by the HITRAN bands (4.4).
- **Malformed value in a HITRAN file** (external, worked around):
  `C2F6_284.1_520.5_1061.0-1165.0_02.xsc` (HITRAN id for C2F6 284.1 K, 520.5 Torr),
  data line 25, has `6341E-21` (decimal point missing; the line is 98 characters, so
  fixed 10-column parsing fails). `build_xs.py` now reads values split on whitespace
  (all 817 files have exactly `npts` values that way, plus last-line padding) and reads
  a 4-digit mantissa without a point as `d.ddd`: `6.341E-21` (neighbours 0 and
  5.284E-21). It prints a warning; it is the only such value. Worth reporting to HITRAN.
- `HNO4_220.0_0.1_780.0-830.0_04.xsc` uses lowercase `e` exponents (harmless).

Found by the end-to-end runs (all pre-existing, also in base `83a7109`; the old
high-pressure XS data rarely or never ran XSBINF, the routine that pressure-convolves
XS data to the layer pressure, which the new low-pressure data need on most layers):
- **XS scratch header length** (`clblm_ODLAY_XSect.f90`): `NFHDRF`/`NPHDRF` come from
  `NWDL`, which counts default-INTEGER words; `BUFIN_sgl`/`BUFOUT_sgl` count 4-byte
  words. The code multiplied by a fixed 2, correct only for the Intel `-i8 -r8` build.
  With gfortran (4-byte integers) every TMPX/TMPXBIN header transfer was doubled
  (2816 instead of 1408 bytes) and overran `/SCNHDR_xscnvn/`: segfault in
  `XSCNVN -> BUFIN_sgl`. Now `NFHDRF*I4PERINT`, `I4PERINT = storage_size(0)/32`.
- **XS file opened on the wrong unit** (`clblm_ODLAY_XSect.f90`, XSECIN and XSBINF):
  `INQUIRE(FILE=f,OPENED=OP); IF (.NOT.OP) OPEN(IU,...)` then reads unit IU; if f was
  connected to another unit (previous layer's second-temperature file, a TMPX file),
  the wrong unit was read. Upstream code + new CCl4 data: "Format present for
  UNFORMATTED data transfer". New `xsReleaseFile()` closes f first if it is on
  another unit.
- **Scanning-function index past `XF`** (`clblm_ScanFilter.f90`, CONVSC): at the window
  edge `IT` can exceed `SIZE(XF)` (851) by one `ZSLOPE` step when the convolving HWHM
  is much smaller than the output spacing (C2F6 user-profile run: index 855). Entries
  beyond the table are zero by construction (SLRENZ), so out-of-table points now add
  nothing; LBLRTM reads past its array there.
- **Undefined `NOUT`** (`clblm_noScattRT.f90`, `mode2_lookDn_mergeUp`): only set when
  `flux_flag` is true but always used to allocate the flux arrays; random allocations
  of 500-850 GB ("Cannot allocate memory"). Now `NOUT = 0` by default.

- **HCFC-124 used HCFC-225ca data** (fixed 2026-12-02, same bug as in LBLRTM): FSCDXS
  named the HCFC-225ca files (`xs/HCF6*`) `CHCl2C2F5`, which was `ALIAS(1,28)` =
  HCFC-124 (mass 136.48). Selecting HCFC-124 used HCFC-225ca cross sections; the real
  HCFC-124 records (`CHClFCF3`, `xs/HCF5*`) matched no alias and were ignored; HCFC-225ca
  (29) had no data. Now `ALIAS(1,28)='CHClFCF3'`, `ALIAS(3,29)='CHCl2C2F5'` (old name
  still works and selects the same HCFC-225ca data, now with the correct mass), FSCDXS
  records renamed `HCFC-225ca`, HCFC-124 records NTEMP 3 -> 1 (one file each).
  `build_xs.py` applies the FSCDXS part (`fix_old_record`). Checked with
  `readXsMasterFile`: HCFC-124/CHClFCF3 -> HCF5AT1..CT1; HCFC-225ca/CHCl2C2F5 -> HCF6*.
  The default profiles of 28/29 are -99 (no default), so a user profile is required.

- **Old files in Torr without the `TORR` flag** (fixed 2026-12-02): header pressure is
  read as mb unless `SOURCE(3)='      TORR'`. Still-used old HITRAN-derived files in Torr
  (HITRAN metadata): NF3, furan, acetic acid 760 Torr (PNNL); HFC-236fa (`CF3CH2CF3`),
  HFC-245fa (`CHF2CH2CF3`) 700 Torr; PAN 0.8 Torr. The data pressure was taken 1.33x too
  low, so XSBINF re-broadened them in layers between the assumed and true pressure.
  (Propene, isoprene, HFC-23 were already replaced by the HITRAN update; files at p = 0
  are Doppler-limited and unaffected; HNO3 `LBLRTM`-source files left as they are.)
- **HCFC-225cb had no data** (fixed 2026-12-02): FSCDXS record and `xs/HCF7AT1-3` headers
  used the 11-character name `C2HCl2F3CF2`, shifting every column and matching no ALIAS.
- Both fixes: `tools/xs_update/fix_old_xs.py` writes corrected copies into `hx/`
  (`X016*` PAN, `X030*` HCFC-225cb, `X036A01`, `X037A01`, `X038*` NF3, `X041*` furan,
  `X042*` acetic acid; TORR flag set, the old `SOURCE(3)` broadener/reference text moved to
  `SOURCE(2)`) and repoints the FSCDXS records; the submodule files are unchanged. Run it
  after `build_xs.py convert`. Check: `readXsMasterFile` 138 molecules, 777 files, 0 problems.
- **Placeholder aliases** (fixed 2026-12-02): `xsMolNum` matched `ZZZZZZ`/`ZZZZZZZZ`
  (placeholder ALIAS entries, e.g. slot 12); now returns -1 for them.

- **XSCNVN work array too small** (fixed 2026-12-02): `S(2050)` holds an XS panel (up to
  2040 points from XSBINF) after the up to 119 points the `SHRKSC` shrink carries over;
  `S(2051)` was written with the AERI_SGP smoke-test scene (PAN, 560-1400 cm-1; stops with
  bounds checking). Now `S(2250)` (same fix as LBLRTM `/XSCONV/`).
- **XINT read before/after its input array** (fixed 2026-12-02): the 4-point window
  `A(J-1)..A(J+2)` could leave the array at a panel edge (truncated ILO/J; `A(0)` read in
  `XSECTM` with the same scene). Indices are now clamped to the array; results are
  unchanged wherever the window is inside it.
- **JSON string values cut at 100 characters** (fixed 2026-12-02; not an XS bug, found
  in the same runs): `maxStringLength = 100` in `src/json/jsonlib/jsonModule.f90`
  silently truncated every string value in `clblm_config.json`, so a long absolute
  `scene-file` path stopped CLBLM with "Scene file is not exist". `clblm-out` paths were
  cut at 40 characters (`clblm_out_solver_type%path` used `maxNameLength`). Now
  `maxStringLength = 256` (= `MAX_STRING_LENGTH`, the length of the config path
  variables), the `clblm-out` path is `MAX_STRING_LENGTH`, `ioFiles%inFile_*` and
  `outPath_*` are 256 (were 200), and a longer string value stops the parser with
  `ERROR: JSON string value longer than 256 characters` instead of truncating. Tested: a
  105-character scene path and a 169-character output path run; results are
  bit-identical to the same case with short relative paths.

### 5.2 Not fixed (pre-existing)
- LBLRTM band count (`XSFILE(6,5,mx_xs)`, check `NSPECR > 6`, `NSPECR` never reset): a
  single run reaches at most 5 CH3CN bands, but in a multi-run TAPE5 the count grows each
  run (band-6 overflow in run 2, crash in run 3, where the error `WRITE` itself crashes).
  Analytic Jacobians (`xs_set`, `IEMIT=3`) add to the same count: repeated Jacobian runs
  give wrong Jacobians from the 6th run (up to 60 %) and crash in the 7th.
  The old LBLRTM file `xs/CHCNFT2` also has a misaligned header (CH3CN 3882-4574 cm-1
  stops). Fixed in the LBLRTM patch packages (`tools/lblrtm_patch/`, bugs 9, 13, 14:
  `NSPECR` reset, band dimension 6, error `WRITE`, header); LBLRTM itself is not changed.
  CLBLM is not affected: it resets the count, allows `MX_XS_SPEC = 6` bands, and its CH3CN
  data are the new `hx/X018*` files.
- Several existing default profiles are `-99` placeholders (indices 3, 26-30, 34-39).
- External: the CCMI-2022 CESM2-WACCM `meanage` output on CEDA is constant at all
  levels (-4.08 yr in refD2 2020, -67.5 yr in refD1 2018), apparently an uncorrected
  clock-tracer offset; not used.

### 5.3 Corrections to earlier statements
- I first reported HFC-32/HFC-23 default profiles as a ppt-vs-ppmv unit error. That
  was wrong: those two DATA blocks use lowercase `e` exponents, which my parser
  missed. Their units were correct; the values were only out of date.

### 5.4 Build notes
- Current gfortran needs `-fallow-argument-mismatch` (pre-existing BUFIN/BUFOUT type
  mismatches) and `-I$(nf-config --includedir)` for `netcdf.mod`.
- `clblm_ODLAY.f90`, `clblm_ConstParam.f90`, `scene_ModelAtm.f90`, `scene_Profile.f90`
  use CRLF line endings; keep them when editing.

## 6. New molecules

`profile` = default profile (2020, or ATom 2016-2018 for short-lived VOCs);
`no default` = user must supply a profile. Totals: 30 profile, 65 no default. Bands/T = number of bands and maximum temperatures per band in the plan;
p min = lowest pressure (Torr) among selected files (0 = pure gas / not reported).

| Index | ALIAS 1 | ALIAS 2 | HITRAN name | Formula | Mass | Bands | T | p min | Default |
|---|---|---|---|---|---|---|---|---|---|
| 45 | `OCLO` | `CLO2` | Chlorine dioxide | ClO2 | 67.448 | 1 | 5 | 0 | profile (WACCM) |
| 46 | `NO3` |  | Nitrate radical | O=N=OO | 62.004 | 1 | 1 | 0 | no default |
| 47 | `DIOXOLANE` | `C3H6O2` | 1,3-Dioxolane | (CH2)2O2CH2 | 74.079 | 1 | 1 | 750.1 | no default |
| 48 | `3MEOPHENOL` |  | 3-Methoxyphenol | OHC6H4OCH3 | 124.139 | 2 | 2 | 0.02 | no default |
| 49 | `4MEOPHENOL` |  | 4-Methoxyphenol | CH3OC6H4OH | 124.139 | 2 | 1 | 0.007 | no default |
| 50 | `ACETALD` | `CH3CHO` | Acetaldehyde | CH3CH=O | 44.053 | 3 | 5 | 50 | profile (ATom) |
| 51 | `BUTYLACET` |  | Butyl acetate | CH3CO2(CH2)3CH3 | 116.160 | 1 | 3 | 760 | no default |
| 52 | `ETHANOL` | `C2H5OH` | Ethanol | CH3CH2OH | 46.069 | 3 | 3 | 0.375 | profile (ATom) |
| 53 | `GUAIACOL` |  | Guaiacol | C6H4OHOCH3 | 124.139 | 2 | 2 | 0.247 | no default |
| 54 | `METHANOL` |  | Methanol | CH3OH | 32.042 | 6 | 5 | 0.608 | profile (ATom) |
| 55 | `SYRINGOL` |  | Syringol | C6H3OH(OCH3)2 | 154.165 | 2 | 1 | 0.005 | no default |
| 56 | `BRONO2` |  | Bromine Nitrate | BrON=O=O | 141.908 | 2 | 8 | 0 | profile (WACCM) |
| 57 | `CHCL3` | `CHLOROFORM` | Chloroform | CHCl3 | 119.369 | 3 | 3 | 0 | profile (ATom) |
| 58 | `CFC-113a` | `CCL3CF3` | CFC-113a | C(Cl3)C(F3) | 187.366 | 1 | 1 | 2.7 | profile |
| 59 | `CFC-114a` | `CCL2FCF3` | CFC-114a | C(Cl2F)C(F3) | 170.914 | 1 | 1 | 0 | profile |
| 60 | `E-C10F18` |  | E-C10F18 | FC(CF2)4CF(CF2)4 | 462.074 | 1 | 3 | 0 | no default |
| 61 | `PFC-218` | `C3F8` | PFC-218 | CF3CF2CF3 | 188.017 | 2 | 9 | 0 | profile |
| 62 | `PFC-31-10` | `C4F10` | PFC-31-10 | (CF3CF2)2 | 238.024 | 3 | 9 | 0 | profile |
| 63 | `PFC-318` | `C-C4F8` | PFC-318 | (CF2)4 | 200.028 | 2 | 9 | 0 | profile |
| 64 | `PFC-41-12` | `C5F12` | PFC-41-12 | CF3(CF2)3CF3 | 288.031 | 3 | 9 | 0 | profile |
| 65 | `PFC-51-14` | `C6F14` | PFC-51-14 | CF3(CF2)4CF3 | 338.038 | 1 | 9 | 0 | profile |
| 66 | `PFC-61-16` | `C7F16` | PFC-61-16 | CF3(CF2)5CF3 | 388.045 | 1 | 9 | 0 | profile |
| 67 | `PFC-71-18` | `C8F18` | PFC-71-18 | CF3(CF2)6CF3 | 438.052 | 1 | 9 | 0 | profile |
| 68 | `PFMP2ENE` |  | Perfluoro-2-methyl-2-pentene | (CF3)2C=CFCF2CF3 | 300.042 | 1 | 5 | 0 | no default |
| 69 | `PFDECALIN` |  | Perfluorodecalin (cis) | (C5F9)2 | 462.074 | 1 | 3 | 0 | no default |
| 70 | `PFISOHEXAN` | `I-C6F14` | Perfluoroisohexane | CF3(CF2)2CF(CF3)2 | 338.038 | 1 | 9 | 0 | profile |
| 71 | `PFTBA` |  | Perfluorotributylamine | N(CF2)9(CF3)3 | 671.085 | 1 | 8 | 0 | no default |
| 72 | `PFPROPMEOH` |  | (Perfluoropropyl)methanol | CF3(CF2)CH2OH | 150.046 | 1 | 1 | 0 | no default |
| 73 | `CF3OCF2CF3` | `PFC-E-216` | 1,1,1,2,2-pentafluoro-2-(trifluoromethoxy)ethane | CF3OCF2CF3 | 204.016 | 1 | 1 | 76.6 | no default |
| 74 | `HFIP` |  | 1,1,1,3,3,3-Hexafluoropropan-2-ol | (CF3)2CHOH | 168.036 | 1 | 8 | 0 | no default |
| 75 | `TFEAE` |  | 1,1,2,2-Tetrafluoroethyl allyl ether | CH2=CHCH2OCF2CHF2 | 158.094 | 1 | 1 | 1.93 | no default |
| 76 | `PFPROPANOL` |  | 1,1-Dihydroperfluoropropanol | CF3CF2CH2OH | 150.046 | 1 | 5 | 0 | no default |
| 77 | `HFE-7000ET` |  | 1-Ethoxy-1,1,2,3,3,3-hexafluoropropane | CF3CHFCF2OCH2CH3 | 196.090 | 1 | 1 | 0 | no default |
| 78 | `HFBUTANOL` |  | 1-​Butanol, 2,​2,​3,​4,​4,​4-​hexafluoro- | CF3CHFCF2CH2OH | 182.063 | 1 | 1 | 0 | no default |
| 79 | `TFPROPANOL` |  | 1-​Propanol, 2,​2,​3,​3-​tetrafluoro- | CHF2CF2CH2OH | 132.056 | 1 | 1 | 0 | no default |
| 80 | `CF3CH2OH` | `TFE` | 2,2,2-Trifluoroethanol | CF3CH2OH | 100.039 | 2 | 3 | 0 | no default |
| 81 | `CHF2CH2OH` | `DFE` | 2,2-Difluoroethanol | CHF2CH2OH | 82.049 | 1 | 1 | 0 | no default |
| 82 | `CH2FCH2OH` | `MFE` | 2-Fluoroethanol | CH2FCH2OH | 64.059 | 2 | 2 | 0 | no default |
| 83 | `CF3CH2CHO` | `TFPROPANAL` | 3,3,3-Trifluoro-propanal | CF3CH2CH=O | 112.050 | 1 | 1 | 0 | no default |
| 84 | `TFPROPAN1O` |  | 3,3,3-Trifluoropropan-1-ol | C(F3)CH2CH2OH | 114.066 | 1 | 1 | 0 | no default |
| 85 | `ALLYLTFA` |  | Allyl 2,2,2-trifluoroacetate | C(F3)C=OOCH2CH=CH2 | 154.087 | 1 | 1 | 0 | no default |
| 86 | `FE-E1` |  | Fluoroether E-1 | C(F3)C(F2)C(F2)OCH(F)C(F3) | 286.040 | 1 | 1 | 0 | no default |
| 87 | `HCFE235da2` |  | HCFE-235da2 | CH(F2)OCH(Cl)CF3 | 184.488 | 1 | 1 | 0 | profile |
| 88 | `HFE-216` |  | HFE-216 | CF3OCF=CF2 | 166.020 | 2 | 1 | 468.15 | no default |
| 89 | `HFE-227ea` |  | HFE-227ea | CF3CHFOCF3 | 186.026 | 1 | 1 | 0 | no default |
| 90 | `HFE-236ea1` |  | HFE-236ea1 | CHF2CHFOCF3 | 168.036 | 2 | 1 | 0 | no default |
| 91 | `HFE-236ea2` |  | HFE-236ea2 | CHF2OCHFCF3 | 168.036 | 1 | 1 | 0 | profile |
| 92 | `HFE-263fb2` |  | HFE-263fb2 | CF3CH2OCH3 | 114.066 | 1 | 1 | 5.66 | no default |
| 93 | `HFE-263m1` |  | HFE-263m1 | CF3OCH2CH3 | 114.066 | 1 | 1 | 0 | no default |
| 94 | `HFE338pcc1` |  | HFE-338pcc13 | CHF2OCF2CF2OCHF2 | 234.042 | 1 | 1 | 0 | no default |
| 95 | `HFE347mcc3` |  | HFE-347mcc3 | CH3OCF2CF2CF3 | 200.053 | 1 | 1 | 0 | no default |
| 96 | `HFE347pcf2` |  | HFE-347pcf2 | CHF2CF2OCH2CF3 | 200.053 | 1 | 3 | 0 | no default |
| 97 | `HFE356mec3` |  | HFE-356mec3 | CF3CHFCF2OCH3 | 182.063 | 3 | 3 | 0 | no default |
| 98 | `HFE356mmz1` |  | HFE-356mmz1 | (CF3)2CHOCH3 | 182.063 | 1 | 1 | 0 | no default |
| 99 | `HFE365mcf3` |  | HFE-365mcf3 | CF3CF2CH2OCH3 | 164.073 | 1 | 1 | 0 | no default |
| 100 | `HFE-374pcf` |  | HFE-374pcf | CHF2CF2CH2OCH3 | 146.083 | 1 | 1 | 0 | no default |
| 101 | `HFE-7100` |  | HFE-7100 | CF3CF2CF2CF2OCH3 | 250.060 | 1 | 1 | 0 | no default |
| 102 | `HFE-7200` |  | HFE-7200 | CF3CF2CF2CF2OCH2CH3 | 264.087 | 1 | 1 | 0 | no default |
| 103 | `HFE-7300` |  | HFE-7300 | CH3OC(F)(CF2CF3)C(F)(CF3)2 | 350.074 | 1 | 1 | 0 | no default |
| 104 | `HFE-7500` |  | HFE-7500 | CH3CH2O(CF2)2(CF3)C(F)C(F)(CF3)2 | 414.108 | 1 | 1 | 0 | no default |
| 105 | `HG-10` |  | HG-10 | CHF2OCF2OCHF2 | 184.035 | 1 | 1 | 0 | no default |
| 106 | `PFMP3ONE` |  | Perfluoro-2-methyl-3-pentanone | CF3CF2C=(O)CF(CF3)2 | 316.041 | 1 | 1 | 0 | no default |
| 107 | `CF3CHO` | `TFACETALD` | Trifluoroacetaldehyde | CF3CHO | 98.023 | 2 | 1 | 0 | no default |
| 108 | `VINYLTFA` |  | Vinyl 2,2,2-trifluoroacetate | CF3C=OOCH=CH2 | 140.060 | 1 | 1 | 0 | no default |
| 109 | `T2BUTENE` |  | 2-Butene (trans) | C4H8(E) | 56.108 | 1 | 5 | 0.6 | no default |
| 110 | `BENZENE` | `C6H6` | Benzene | C6H6 | 78.114 | 3 | 5 | 0 | profile (ATom) |
| 111 | `BUTANE` | `C4H10` | Butane | (CH3CH2)2 | 58.124 | 5 | 6 | 1.07 | profile (ATom) |
| 112 | `CYCHEXANE` | `C6H12` | Cyclohexane | C6H12 | 84.162 | 3 | 3 | 0.87 | no default |
| 113 | `CYCPENTANE` | `C5H10` | Cyclopentane | C5H10 | 70.135 | 5 | 3 | 0.431 | no default |
| 114 | `ETHANE` |  | Ethane | C2H6 | 30.070 | 5 | 5 | 0.003 | profile (ATom) |
| 115 | `ISOBUTANE` |  | Isobutane | CH(CH3)3 | 58.124 | 3 | 4 | 0.017 | profile (ATom) |
| 116 | `NEOPENTANE` |  | Neopentane | C(CH3)4 | 72.151 | 2 | 4 | 0.0248 | no default |
| 117 | `PENTANE` | `C5H12` | Pentane | CH3(CH2)3CH3 | 72.151 | 3 | 3 | 0.385 | profile (ATom) |
| 118 | `PROPANE` | `C3H8` | Propane | CH3CH2CH3 | 44.097 | 6 | 6 | 0.03 | profile (ATom) |
| 119 | `TOLUENE` | `C7H8` | Toluene | C6H5CH3 | 92.141 | 2 | 4 | 0 | profile (ATom) |
| 120 | `M-XYLENE` |  | m-Xylene | m-C6H4(CH3)2 | 106.168 | 2 | 3 | 0 | no default |
| 121 | `O-XYLENE` |  | o-Xylene | o-C6H4(CH3)2 | 106.168 | 2 | 3 | 0 | no default |
| 122 | `P-XYLENE` |  | p-Xylene | p-C6H4(CH3)2 | 106.168 | 2 | 3 | 0 | no default |
| 123 | `HCFO1233yd` |  | (Z)-HCFO–1233yd | CF2HCF=CHCl(Z) | 130.493 | 1 | 1 | 650 | no default |
| 124 | `DCE12` | `CH2CLCH2CL` | 1,2-Dichloroethane | CH2ClCH2Cl | 98.954 | 2 | 3 | 0 | profile (ATom) |
| 125 | `HCFC-133a` | `CH2CLCF3` | HCFC-133a | ClCH2CF3 | 118.482 | 3 | 3 | 6.96 | profile |
| 126 | `HFO1438ezy` |  | (E)-HFO-1438ezy | (CF3)2CFCH=CHF(E) | 214.055 | 1 | 1 | 0 | no default |
| 127 | `HFO153-10` |  | (E)-HFO-153-10mczz | CF3CF2CH=CHCF2CF3(E) | 264.062 | 1 | 1 | 650 | no default |
| 128 | `1H-PFHEXAN` |  | 1H-Perfluorohexane | CF3(CF2)4CHF2 | 320.048 | 1 | 5 | 0 | no default |
| 129 | `HFC-134` | `CHF2CHF2` | HFC-134 | CHF2CHF2 | 102.030 | 2 | 6 | 0 | no default |
| 130 | `HFC-236ea` |  | HFC-236ea | CHF2CHFCF3 | 152.037 | 1 | 4 | 0 | no default |
| 131 | `HFC-245ca` |  | HFC-245ca | CH2FCF2CHF2 | 134.047 | 1 | 5 | 0 | no default |
| 132 | `HFC4310mee` |  | HFC-43-10-mee | CF3CHFCHFCF2CF3 | 252.051 | 3 | 3 | 0 | profile |
| 133 | `CYANOPROPY` |  | Cyanopropyne | C4H3N | 65.075 | 4 | 1 | 7.5 | no default |
| 134 | `IBUTYRONIT` |  | Isobutyronitrile | C4H7N | 69.107 | 3 | 1 | 7.5 | no default |
| 135 | `4NGUAIACOL` |  | 4-Nitroguaiacol | O2NC6H3(OCH3)OH | 169.136 | 1 | 1 | 0.0016 | no default |
| 136 | `5NGUAIACOL` |  | 5-Nitroguaiacol | CH3OC6H3(NO2)OH | 169.136 | 1 | 1 | 0.0042 | no default |
| 137 | `CLOOCL` | `CL2O2` | Chlorine Peroxide | ClOOCl | 102.898 | 1 | 2 | 14.6 | profile (WACCM) |
| 138 | `MTFA` |  | Methyl trifluoroacetate | CF3C(O)OCH3 | 128.049 | 1 | 1 | 0 | no default |
| 139 | `DMS` | `CH3SCH3` | Dimethyl sulfide | S(CH3)2 | 62.130 | 5 | 3 | 0.278 | profile (ATom) |

Notes: 1,3-dioxolane and butyl acetate qualified for group B through high-temperature
(> 400 K) low-pressure data; after the 400 K cut only their ~760 Torr data remain.
HFE-356mmz1 and methyl trifluoroacetate have T = 0 (not reported) in HITRAN; 296 K is
assumed when writing their files.

### 2020 default profile values

| Molecule | 2020 surface (ppt) | Source | Shape |
|---|---|---|---|
| CFC-113a | 0.94 | WMO 2022 Table 1-1 (UEA/FZJ) | CFC-11 |
| CFC-114a | 1.11 | WMO 2022 Table 1-1 (UEA/FZJ) | CFC-12 |
| PFC-218 (C3F8) | 0.70 | AGAGE 2020 | CF4 |
| PFC-31-10 (n-C4F10) | 0.18 | Droste 2020, extrapolated | CF4 |
| PFC-318 (c-C4F8) | 1.82 | AGAGE 2020 / WMO Annex | CF4 |
| PFC-41-12 (n-C5F12) | 0.15 | Droste 2020, extrapolated | CF4 |
| PFC-51-14 (n-C6F14) | 0.22 | WMO 2022 Annex | CF4 |
| PFC-61-16 (n-C7F16) | 0.12 | Droste 2020, extrapolated | CF4 |
| PFC-71-18 (n-C8F18) | 0.09 | Ivy 2012 (2011 value) | CF4 |
| i-C6F14 | 0.07 | Droste 2020, extrapolated | CF4 |
| Isoflurane (HCFE-235da2) | 0.11 | WMO 2022 Annex | HFC |
| Desflurane (HFE-236ea2) | 0.37 | WMO 2022 Annex | HFC |
| HCFC-133a | 0.45 | AGAGE 2020 | HFC |
| HFC-43-10mee | 0.30 | AGAGE 2020 | HFC |
| HFC-32 (existing, rescaled) | 24.9 | AGAGE 2020 | unchanged |
| HFC-23 (existing, rescaled) | 33.7 | AGAGE 2020 / WMO 2022 | unchanged |

## 7. Open items

- [x] HITRAN files: headers (817 of 817), download (817 files, 2.0 GB, not committed),
      convert (`--dv native`): 759 AER files, 1.9 GB, largest 48 MB (`X116A*`),
      for 117 molecules (22 updated + 95 new); 197 downloaded data sets belong to the
      20 untouched group-A molecules (4.1 item 7) and are not used. FSCDXS symlink
      replaced by a real file (submodule FSCDXS unchanged, md5 checked). Committed in
      6 batches of <= 400 MB. 2026-12-02.
- [x] Checks: CLBLM's own `readXsMasterFile` reads the new FSCDXS (136 molecules); all
      759 files exist, temperatures ascend and every band's files share `npts`;
      28 bands have > 6 temperatures (max 12); <= 6 bands per molecule. ClONO2
      750-830 cm-1 at 189.6 K vs the old AER file: integrated band strength 2.374e-17
      vs 2.396e-17 cm/molecule (-0.9%); peaks differ as expected (0.2 vs 33.7 Torr).
- [x] Short-lived VOC defaults from ATom (13 profiles; xylenes and 4 unmeasured species
      no default). CHCl3 and 1,2-DCE rescaled to the AGAGE 2020 means.
- [x] `HITRAN_API_KEY` visible in the second session.
- [x] Stratospheric radical defaults: OClO, BrONO2, ClOOCl from CESM2-WACCM (2020);
      NO3 no default (not in the WACCM output).
- [x] CLBLM end-to-end test (2026-12-02). TAPE3 from the latest AER line file, v3.9
      (Zenodo record 18881607, 2026-03-05), with LNFL v3.2, 400-3550 cm-1, all
      molecules, EXBRD (recipe and inputs: `tools/xs_update/e2e/`). Runs: US standard,
      nadir from 100 km, 700-1300 cm-1, mono radiance.
      - A0/A1 (F11 7 T, PFC-318 9 T, BrONO2 8 T, CH2F2 8 T, CHCl3, ISOP 9 T, PROPANE;
        default profiles), with and without XS pressure convolution: both complete.
        Brightness-temperature change vs. the no-XS run, band means identical in both
        modes, peaks smaller with convolution as expected: F11 850 cm-1 -0.235 K mean
        (peak -0.45 K convolved / -0.63 K unconvolved), CH2F2 1090 cm-1 -0.051 K,
        CHCl3 -0.006 K, BrONO2 -0.003 K, PFC-318 -0.001 K, ISOP -0.0006 K.
      - B (C2F6 user profile 4.9 ppt; 12-temperature bands): completes; -0.023 K mean,
        -0.035 K peak in 1245-1255 cm-1, < 0.003 K outside its bands.
      - C (HFE-7100, no default): scene_writer stops with the `checkStdXsProfile`
        message, as intended.
      - Run times ~5-11 min each (one core). Four pre-existing bugs fixed on the way
        (5.1); before the fixes A0 and B segfaulted.
- [x] Decision (user, 2026-12-02): existing molecules **keep their old LBLRTM default
      profiles for now** (e.g. F11 = 140 ppt at the surface vs. ~222 ppt AGAGE 2020),
      because users may expect them; only the new molecules have 2020 defaults.
- [x] Branches: `claude/hitran-cross-sections-lblrtm-2ofeva` fast-forwarded to
      `claude/magical-shannon-tzwkc5` (user request, 2026-12-02); both point to the
      same commit, and the first one is the single development branch from here on.
- [x] Branch pushed to the fork `matt-alvarado/CLBLM`
      (`claude/hitran-cross-sections-lblrtm-2ofeva`), 2026-12-02.

## 8. Environment changes made for this work
Allowed hosts added to the LBLRTM cloud environment: `hitran.org`, `csl.noaa.gov`,
`www.csl.noaa.gov`, `espoarchive.nasa.gov`, `daac.ornl.gov`,
`data.ornldaac.earthdata.nasa.gov`, `urs.earthdata.nasa.gov`, `catalogue.ceda.ac.uk`,
`dap.ceda.ac.uk`, `data.ceda.ac.uk`, `d3o6w55j8uz1ro.cloudfront.net` (ORNL DAAC
signed-URL download host; it dropped off the list when the environment was next
edited, re-add if more ORNL downloads are needed). Network secret: NASA Earthdata user
token for `data.ornldaac.earthdata.nasa.gov`. Environment variable: `HITRAN_API_KEY`
(takes effect after a session restart). The scheduled reminder
created in the first session was deleted when the user moved to a new session.

## 9. Reproduction (`tools/xs_update/`)
`tools/xs_update/data/` holds the intermediate files, so steps 1-5 need not be re-run.
```
cd tools/xs_update
# 1-5: inventory and selection (already done; outputs in data/)
python3 fetch_meta.py data                      # needs data/xsc.html (the hitran.org/xsc/ page)
python3 existing.py ../../cross-sections data/existing.json
python3 report.py data OUT && python3 md.py data OUT/hitran_xsc_inventory.md
python3 fetch_refs.py data
python3 plan2.py data                           # -> data/plan.json
# 6: tables in clblm_ConstParam.f90 (already applied, one-shot)
python3 genconst.py data ../../src/common/clblm_ConstParam.f90 data/newmap.json newnames.json
# 7-9: cross-section files (done 2026-12-02)
[ -n "$HITRAN_API_KEY" ] && python3 build_xs.py headers data
python3 build_xs.py download data
cd ../.. && git submodule update --init cross-sections && git rm clblm_data/spectroscopy/xs/FSCDXS
python3 tools/xs_update/build_xs.py convert tools/xs_update/data clblm_data/spectroscopy/xs cross-sections --dv native
python3 tools/xs_update/fix_old_xs.py clblm_data/spectroscopy/xs   # corrected copies of old files (5.1)
# 10-12: default profiles (already applied)
python3 tools/xs_update/gen_xsprof.py src/scene_tool/scene_ModelAtm.f90 src/common/clblm_ConstParam.f90   # one-shot
python3 tools/xs_update/waccm_radicals.py WACCM_DIR src/scene_tool/scene_ModelAtm.f90 > waccm.json
python3 tools/xs_update/atom_vocs.py ATOM_NC_DIR src/scene_tool/scene_ModelAtm.f90 > atom.json
```
WACCM inputs: `<var>_AmonZ_CESM2-WACCM_refD2_r1i1p1f1_gnz_201501-209912.nc` for brono2,
cl2o2, oclo from data.ceda.ac.uk (path in `waccm_radicals.py`). ATom inputs:
`MER-WAS_DC8_ATom-[1-4].nc` and `MER-TOGA_DC8_ATom-[1-4].nc` from
`https://data.ornldaac.earthdata.nasa.gov/protected/atom/ATom_merge/data/` (Earthdata
token; redirects to a CloudFront host that must be allowed). The profiles were written
into `scene_ModelAtm.f90` by replacing the specific `DATA AMOLX(1:NumZMD, k)` blocks
(keep CRLF line endings).
