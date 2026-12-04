# LBLRTM isotop.ip: ethanol cross section and cross-section bug fixes

This package adds **ethanol (C2H5OH)** as a cross-section (XS) molecule to the LBLRTM
`isotop.ip` branch and fixes fourteen cross-section bugs. A separate first patch makes the
branch build with gfortran (it does not compile with gfortran as committed). One of them, found while adding ethanol, corrupts
line optical depths when high-resolution XS data are pressure-convolved. Without that fix, ethanol gives
wrong results (see `plots/*_imp.png`).

Prepared 2026-12-02. AI-assisted (Claude Code); review and verify before use in any
official or customer-facing deliverable.

## Contents

| Path | What it is |
|---|---|
| `patches/1_lblrtm_isotop.ip_gfortran_build.patch` | gfortran build fixes for `isotop.ip` (`src/oprop.f90`, `src/oprop_voigt.f90`); not needed with a compiler that already builds the branch, but patch 2 is made on top of it |
| `patches/2_lblrtm_isotop.ip_ethanol_xsfix.patch` | Ethanol and cross-section fixes (`src/oprop.f90`, `src/oprop_voigt.f90`, `src/postsub.f90`, `src/lblatm.f90`, `src/lblrtm.f90`, `src/lblparams.f90`); apply after patch 1 |
| `patches/3_cross-sections_ethanol_fscdxs_fixes.patch` | `FSCDXS` patch for the `cross-sections` repository (ethanol entries + FSCDXS fixes) and corrected file headers (`xs/HCF7AT1-3`, `xs/CHCNFT2`; `TORR` flag on 15 files, bug 10) |
| `cross-sections/xs/ETOH*` | 7 ethanol cross-section files (AER format), copy into `cross-sections/xs/` |
| `cross-sections/xs/BROAT2` | BrO 298 K on the 228 K grid (BrO fix), copy into `cross-sections/xs/` |
| `plots/ethanol_before_after_BT_*_fin.png` | Ethanol impact, patched LBLRTM (nadir TOA, zenith surface) |
| `plots/ethanol_before_after_BT_*_imp.png` | Same, `isotop.ip` with ethanol but without the bug fixes; shows the XS pressure-convolution bug |
| `plots/ethanol_before_after_BT_fin.csv` | Data behind the patched plots (BT before/after, K) |
| `example_tape5/` | TAPE5s used for the impact runs |
| `smoke_tests/` | Ethanol in the AER release smoke tests: before/after BT plots for the 6 affected cases, summary, TAPE5s with ethanol, script that adds ethanol to a TAPE5 |

## Applying

Tested against AER-RC/LBLRTM branch `isotop.ip` at 9f7e348 (2026-11-20) and
AER-RC/cross-sections 83742ae (the submodule commit of that branch). Set `PKG` to the
unzipped folder.

```bash
export PKG=/path/to/LBLRTM_isotop.ip_ethanol_xsfix
```

1. Patch the LBLRTM source, in order (from the LBLRTM repository root, on `isotop.ip`):

```bash
git apply $PKG/patches/1_lblrtm_isotop.ip_gfortran_build.patch
```

```bash
git apply $PKG/patches/2_lblrtm_isotop.ip_ethanol_xsfix.patch
```

   Patch 2 does not apply without patch 1 (shared context in the alias tables).
   Without git: `patch -p1 <` each file, in the same order.

2. Patch the cross-section database (from the `cross-sections` directory, the LBLRTM submodule):

```bash
cd cross-sections && git apply $PKG/patches/3_cross-sections_ethanol_fscdxs_fixes.patch
```

3. Copy the new data files into `cross-sections/xs/`:

```bash
cp $PKG/cross-sections/xs/ETOH* $PKG/cross-sections/xs/BROAT2 cross-sections/xs/
```

4. Rebuild LBLRTM (example: gfortran double precision, from `build/`):

```bash
make -f make_lblrtm linuxGNUdbl
```

5. Use a TAPE3 made with **LNFL `isotop.ip`** (8d368f3 or later): the branch changed the
   TAPE3 format. The run directory needs `FSCDXS` and `xs/` from the patched
   `cross-sections` (LBLRTM's top-level `FSCDXS` and `xs` are symlinks into it).

Using ethanol in a TAPE5: record 1.2 `IXSECT=1`, record 3.7 with the molecule name
`ETHANOL` (or `C2H5OH`); `IPRFL=1` uses the default profile below, `IPRFL=0` a user
profile (records 3.8.x). See `example_tape5/`.

## What changed

### Ethanol
- XS molecule index **47**, aliases `ETHANOL`, `C2H5OH`, mass 46.069 g/mol (was an empty slot; `MX_XS=50` unchanged).
- Data: HITRAN cross sections, converted to AER format 91 (pressure in Torr, `TORR` flag), native HITRAN sampling.

| Band (cm-1) | Source | T (K) | p (Torr) | Spacing (cm-1) | Files |
|---|---|---|---|---|---|
| 600-845 | HITRAN ref 1164 (PNNL), N2-broadened | 278.1, 298.1, 323.1 | 760 | 0.0603 | `ETOHAT1-3` |
| 845-1310 | HITRAN ref 1649 (HITRAN id 4678), high-resolution FTS, resolution 0.00027 cm-1 | 296 | 0.375 | 0.0001 | `ETOHBT1` (47 MB) |
| 1310-7500 | HITRAN ref 1164 (PNNL) | 278.1, 298.1, 323.1 | 760 | 0.0603 | `ETOHCT1-3` |

- Default (standard) profile `AMOL47`: ATom 1-4 (2016-2018) TOGA, cos(latitude)-weighted
  medians of 10-degree latitude bands: 18.2, 41.8, 37.4, 6.75, 2.76, 0.743,
  0.141 ppt at 0-6 km, zero from 7 km. This is a **remote-atmosphere** profile;
  continental/urban boundary layers commonly have 0.1 to several ppbv. Use a user
  profile for those cases.

### gfortran build fixes (patch 1)

`isotop.ip` at 9f7e348 does not compile with gfortran (49 errors):
- 47 `DATA` statements for the new isotopologue tables (`smass` etc., in `oprop.f90`, the
  same in `oprop_voigt.f90`) have a comma between the implied-DO list and the value list
  (`data (smass(1,i),i=1,7), & / ... /`), which is not standard Fortran. The comma is
  removed; no value changes.
- `ALIAS(3)` and `ALIAS(4)` were shortened to 40 values while `MX_XS=50`
  (`DATA statement has more variables than values`). Padded to 50 with placeholders.

### Bug fixes in LBLRTM (patch 2)

| # | Bug | Effect without the fix (measured on v12.17) | Fix |
|---|---|---|---|
| 1 | XS pressure convolution (`XSCNVN`) called `SHRKSC`, which shrinks blank COMMON, i.e. the line buffer of the current layer | Line optical depth lost for the rest of the layer whenever fine-grid XS data trigger the shrink (ethanol 845-1310 cm-1): kelvin-level BT errors | `XSHRNK` (= `SHRKSC` with array arguments); `/XSCONV/` enlarged |
| 2 | Standard profile `-99` ("no default") used as a mixing ratio | Negative amounts, transmittance > 1 (20 molecules) | `XPROFL` stops with a message; use a user profile |
| 3 | HCFC-124 alias matched the HCFC-225ca FSCDXS records | HCFC-124 used HCFC-225ca data; HCFC-225ca unreachable | `ALIAS(1,28)='CHClFCF3'`, `CHCl2C2F5` -> HCFC-225ca; FSCDXS renamed, HCFC-124 NTEMP 3 -> 1 |
| 4 | HCFC-225cb: 11-character name misaligned FSCDXS and file headers | Molecule unusable | Renamed `HCFC-225cb`, columns realigned |
| 5 | ClONO2 band B listed to 1789.976 cm-1 (files end at 1320) | +3.7 K at 1320-1340 cm-1 | V2 = 1320.0007 |
| 6 | BrO 228 K and 298 K files listed as two overlapping bands | BrO OD 1.9x too large | One 2-temperature band (`BROAT2`: 298 K on the 228 K grid) |
| 7 | XS file could be read from the wrong unit when already open elsewhere | Not triggered in tests | `XSRLSF` closes it first |
| 8 | `CONVSC` could read `XF` past the table (`IT > NFMAX`) | Not triggered in tests | Bounds check (beyond-table values are zero) |
| 9 | Band count `NSPECR` never reset (`XSREAD` adds to it in every run of a multi-run TAPE5; `xs_set`, used for analytic Jacobians (`IEMIT=3`), also adds without a reset), and the band arrays held 5 while the check allowed 6 | A single run reaches at most 5 bands (CH3CN), but in a multi-run TAPE5 CH3CN overflowed silently in the 2nd run (band 6 shares memory with band 1 of the next selected XS molecule) and crashed in the 3rd (bug 13). Repeated `IEMIT=3` runs: wrong Jacobians from the 6th run (up to 60 % off), crash in the 7th | `NSPECR` reset in `XSREAD` and `xs_set`; band dimension 5 -> 6 in all XS COMMON blocks (`lblrtm.f90`, `lblatm.f90`, `oprop.f90`, `oprop_voigt.f90`, `XS_SIZE` in `lblparams.f90`), limit 6, matching the 6 file slots of an `FSCDXS` record |
| 10 | Old HITRAN-derived files in Torr without the `TORR` flag (PAN, NF3, furan, acetic acid, HFC-236fa, HFC-245fa), so pressure read as mb (1.33x too low) | Wrong data pressure in headers and TAPE6; no spectral change in tests, because these files are too coarse (0.06-0.24 cm-1) or Doppler-limited (PAN, 0.8 Torr) for the pressure convolution to act | `SOURCE(3)='      TORR'` set in the 15 headers (old broadener/reference text moved to `SOURCE(2)`) |
| 11 | Placeholder alias entries (`ZZZZZZ`) could be selected as molecules | Selected an empty slot (index 12) | `XSREAD` rejects them ("not one of the cross section molecules") |
| 12 | `XINT` 4-point window could start before `A(1)` at a panel edge | Not triggered in tests | Window start clamped to `A(1)`; unchanged otherwise |
| 13 | The `XSREAD`/`xs_set` error message for too many bands passed 3 values to a 2-item `FORMAT` | Runtime crash ("Expected INTEGER for item 2") instead of the message | Argument list fixed |
| 14 | `xs/CHCNFT2` (CH3CN 298.7 K, 3882-4574 cm-1) header shifted by one column: NPTS read as 1148, T unreadable | Any run with CH3CN touching 3857-4599 cm-1 stopped (`XSTEMP - XSECTM`) | Header realigned (cross-sections patch) |

### Behaviour changes users may notice
- HCFC-124 now uses HCFC-124 data (previously HCFC-225ca data with HCFC-124's mass).
  `CHCl2C2F5` in a TAPE5 now selects HCFC-225ca (same data as before, now with the
  HCFC-225ca mass).
- Selecting a molecule with no default profile and `IPRFL=1` now stops instead of running
  with -99 ppmv. Molecules without a default: see bug 2.
- BrO optical depths are about half of before (double counting removed).
- CH3CN now works at 3882-4574 cm-1, and a TAPE5 with several XS runs no longer fails or overflows on the band count.
- Runs without XS molecules are bit-identical to `isotop.ip` with patch 1 only (checked, 1040-1050 cm-1).

## Expected impact of ethanol, US Standard atmosphere

LBLRTM `isotop.ip` (patches 1-3), US Standard (`MODEL=6`), default ethanol profile,
`IXSBIN=0` (pressure convolution, default), AER line file v3.9 TAPE3 made with LNFL
`isotop.ip` (8d368f3; 0-12000 cm-1, `EXBRD`).
ΔBT = BT(with ethanol) - BT(without). Peaks after a 0.5 cm-1 boxcar on radiance.

| View | Region (cm-1) | Mean ΔBT | Peak ΔBT (0.5 cm-1) | Peak ΔBT (monochromatic) |
|---|---|---|---|---|
| Nadir, 100 km | 1020-1100 (C-O stretch) | -0.22 mK | -0.43 mK at 1066.7 | -0.51 mK |
| Nadir, 100 km | 845-1310 (whole band B) | -0.07 mK | | |
| Nadir, 100 km | 2850-3050 (C-H stretch) | -0.12 mK | -0.28 mK at 2900.7 | -0.28 mK |
| Nadir, 100 km | 600-845 | -0.002 mK | -0.015 mK | |
| Zenith, surface | 1020-1100 | +6.8 mK | +19.0 mK at 1078.0 | +21.6 mK |
| Zenith, surface | 845-1310 | +2.0 mK | | |
| Zenith, surface | 2850-3050 | +2.6 mK | +20.8 mK at 2882.1 | +22.8 mK |

- Signals are well below typical instrument noise for the default (remote, 18 ppt)
  profile. In the optically thin limit they scale linearly with the ethanol column (e.g. 1 ppbv
  in the boundary layer is about 50x the default near-surface amount).
- The numbers equal those of the v12.17 package to within 0.01 mK.
- **Without the bug fixes** (`isotop.ip` + patch 1 + ethanol only): +2.97 K at
  1056.3 cm-1 (nadir) and -0.99 K at 1025.8 cm-1 (zenith) in the ozone band, with the wrong sign. These are line optical depths lost through bug 1, not ethanol
  absorption (`plots/*_imp.png`).

## Ethanol in the LBLRTM release smoke tests

Cases from the AER release smoke-test set (`updated_rc_smoke_tests-master`) were
screened for ethanol sensitivity. A case can show an ethanol impact only if it computes
cross sections (record 1.2 `IXSECT=1`) and its spectral range overlaps an ethanol band
(600-845, 845-1310, 1310-7500 cm-1). None of the cases selects ethanol yet, so for the
selected ones ethanol was added to the case's own user XS profile
(`smoke_tests/add_ethanol.py`; the package default ATom profile mapped to each pressure level
with the US Standard pressure-altitude relation, up to ~40 ppt near 900 mb, zero above
~420 mb). Only the XS block of each TAPE5 changes (`smoke_tests/tape5_with_ethanol/`).

| Case | Selected? | Reason |
|---|---|---|
| AERI_SGP | yes | XS on, 449-1830 cm-1 |
| IASI_High_PWV, IASI_Low_PWV, IASI_US_Standard_PWV | yes | XS on, 630-2649 cm-1 |
| FAR_IR | yes | XS on, 200-700 cm-1 (edge of the 600-845 band) |
| Solar/upwelling | yes | XS on, 5275-6425 cm-1 (weak 760 Torr overtone/combination region) |
| `*_closure` variants of the above | not run separately | identical TAPE5 except the continuum flag; ethanol impact is the same |
| TES_Tropical_Standard (all channels), ASTI, LW_Flux | no | cross sections off (`IXSECT=0`), so ethanol is never computed |
| MW_US_Standard_Up/Downwelling (0.2-40 cm-1), UV (55000-57000 cm-1) | no | outside every ethanol band |

Runs: patched LBLRTM `isotop.ip` (gfortran dbl), TAPE3 from AER v3.9 with LNFL `isotop.ip`
(8d368f3) over 0-12000 cm-1 as in the smoke-test `LNFL/input_files/TAPE5_notUV` (without `LNOUT`), the
case input files as staged by `smoke_test_driver.py`. Each case was run with the original
TAPE5 ("before") and with ethanol added ("after"). Plots: `smoke_tests/plots/` (same
layout as `plots/`; AERI/IASI use the instrument-convolved TAPE28, FAR_IR/Solar the
monochromatic TAPE12 with a 0.5 cm-1 boxcar). Numbers: `smoke_tests/plots/smoke_ethanol_summary.json`.

| Case | Geometry | Peak ΔBT | Mean ΔBT 1020-1100 cm-1 |
|---|---|---|---|
| AERI_SGP | surface, looking up | +5.97 mK at 1078.1 cm-1 | +2.44 mK |
| IASI_High_PWV | nadir | -0.40 mK at 1078.0 cm-1 | -0.23 mK |
| IASI_Low_PWV | nadir | -0.53 mK at 1066.5 cm-1 | -0.27 mK |
| IASI_US_Standard_PWV | nadir | -0.51 mK at 1066.8 cm-1 | -0.29 mK |
| FAR_IR | nadir | +0.004 mK (600-625 cm-1) | n/a |
| Solar/upwelling | nadir, with reflected sunlight | 0.0013 mK | n/a |

- All 12 runs completed normally; ethanol layer amounts appear in TAPE6 for every
  "after" run.
- Outside 820-1320 cm-1 the AERI/IASI changes are at most 0.01-0.08 mK (weak bands,
  e.g. the C-H stretch near 2900 cm-1, plus the 0.01 mK print precision of TAPE28).
- FAR_IR and Solar are effectively unaffected; including ethanol there changes nothing measurable.
- For the Solar case the BT is a Planck inversion of radiance that includes reflected
  sunlight; it is shown only for consistency.

## Verification done

- On `isotop.ip` 9f7e348: patch 1 then patch 2 apply with `git apply`; the result equals the
  tested sources; patch 3 applies to cross-sections 83742ae. gfortran `linuxGNUdbl` builds
  (unpatched `isotop.ip`: 49 compile errors).
- No-XS spectra bit-identical with and without patch 2 (1040-1050 cm-1).
- Bugs 9, 13, 14 (same checks as v12.17): a 3-run TAPE5 with CH3CN (3 bands per run) completes and its last run is bit-identical to a single run (before: crash in run 2); CH3CN band 6 runs (4340-4370 cm-1: transmittance change up to 3.6e-5, as expected for 150 ppt); no-XS and ethanol spectra bit-identical to the previous version of this package.
- Analytic Jacobians (bug 9, `xs_set`), same test as v12.17: single run bit-identical to the previous version of this package, XS on vs off changes every file (up to 7.9 %); after 7 repeated `IEMIT=3` runs the last is bit-identical to a single run (previous package: crash at the 6th).
- Bug 1, per-layer optical depths (`IMRG=1`, 1040-1050 cm-1, ethanol): without the fixes
  layers 18/19/20 keep 34/34/97.8 % of their OD; with patch 2 every layer is within 0.1 %.
- `ZZZZZZ` stops in `XSREAD`; HCFC-124 with `IPRFL=1` stops in `XPROFL` with the message.
- Checked on v12.17 only (same code paths and identical cross-section data): the fine-grid
  trigger of bug 1 (PROPENE 0.0019 cm-1, ethanol resampled to 0.002 cm-1: no loss),
  HCFC-124 / HCFC-225ca / HCFC-225cb data selection, ClONO2 0.0000 K at 1320-1340 cm-1,
  BrO OD 0.53x, `TORR` headers (byte-identical spectra), no `XINT` read before `A(1)` in the
  AERI_SGP and IASI_US_Standard_PWV smoke tests.

## Known limitations
- **The Voigt build (`make_lblrtm_voigt`) does not compile on `isotop.ip`.** The patches fix
  its cross-section part (the stale `BXSECT` block data, 11 `DATA` errors, now identical
  to `oprop.f90`), but the build still stops on non-XS problems: its makefile is the
  v12.11 one and does not build the `mt_ckd_h2o` module that `contnm.f90` needs.
- Single-precision builds were not tested.
- Patch 1 changes code from the `isotop.ip` developers (syntax only, plus the alias padding);
  review it with them before merging.
- Ethanol 845-1310 cm-1 at 0.0001 cm-1 makes XS processing slow: ~15 min vs ~2.1 min
  without XS for 600-1400 cm-1 on one core. Restrict the spectral range if needed.

## File checksums (md5)

```
8021d0bf85e4b3ec963a4b19d6abd9e0  ETOHAT1
3b2a63013744193ff78e04ec23fc03c1  ETOHAT2
32151add1ae221a4aabee5169508e0ea  ETOHAT3
8020530019e4e6743f97b70b8e22fb00  ETOHBT1
2076ea12b2da526fb29efe3b10dbddb5  ETOHCT1
8be88c42c2656d72130e02be800d3d09  ETOHCT2
39f87753edb6b44cfb65f6077b38eee9  ETOHCT3
42db3717c00937c8aa9f45af59660332  BROAT2
```
