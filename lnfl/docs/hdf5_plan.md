# Plan: LNFL support for the HITRANonline "HDF everything" output

*Revision 7, 2026-12-16. Based on the public AER-RC/LNFL v3.2 and LBLRTM sources, the "HDF everything" field list, and an inspection of the example export (main H₂O isotopologue, 500–2500 cm⁻¹, HITRAN2024).*

## 0. Decisions (from you)

| Topic | Decision |
|---|---|
| Target | **LBLRTM only.** MonoRTM is out of scope, so all speed-dependence (SDV) data is ignored. |
| Dependency | The **Fortran HDF5 library** is acceptable, so LNFL reads HDF natively. No converter phase. |
| Extra broadening | **HITRAN values win wherever they exist.** The legacy side files are only a fallback. |
| Molecules | **HITRAN IDs 1–47 only.** Higher IDs are skipped and counted in TAPE6. |
| Unmatched vibrational states | **Keep the lines by default** (a change in LNFL behaviour for all input formats). See §4a. |
| Line coupling | **Only HITRAN `y_air` from the HDF, or nothing.** LNFL's built-in coupling table (`CPSTOR_160`/`CPLINS_160`, the `cpl` option) is **never used** on the HDF path. See §3a. |
| Coupling temperature exponent | **n_Y = `n_Y_SDV_air_296`** when present and `Y_SDV_air_296` = `y_air`, otherwise n_air (§3a). |
| Missing shift | **δ = δ_air** for a broadener given without a shift, which adds no extra shift in LBLRTM. |
| O₂ coupling | **Out of scope for now.** O₂ lines get coupling only if the HDF has `y_air`; otherwise they are written uncoupled. |
| Missing temperature exponent | **Use n_air** when HITRAN gives a broadener width without an exponent. |
| Hard constraint | **TAPE3 format unchanged.** No LBLRTM code changes. |

## 1. What the HDF file actually looks like (from your example)

- **Layout:** one compound dataset, `/lbl`, with one row per transition and 175 named members. Compression is gzip, chunked at 31 rows. The file has no groups and no attributes.
- **Size:** 15,557 lines in 2.45 MB, about **160 bytes per line** compressed.
- **Order:** sorted by ascending `nu`. `trans_id` is unique for every row.
- **Missing values:** floats are **NaN**. The integer `-err`/`-ref` fields are **0**.
- **Types:** `nu` and the other floats are float64. The IDs are int16, except `trans_id`, which is int64. `statep`/`statepp` are fixed `S256` strings in VAMDC case-by-case form (`ElecStateLabel=X;v1=1;v2=0;v3=0;J=7;Ka=5;Kc=3`).
- **`par_line` (S160) is the native 160-character HITRAN record.** I parsed ν, S, γ_air, γ_self, E″, n_air and δ_air back out of it, and all seven agree with the structured columns **exactly** (max |diff| = 0).
- **Columns present but empty for H₂O here:** `n_self`, `delta_self`, `gamma_H2O`, `n_H2O`, `gamma_CO2`, `n_CO2`, `delta_CO2`, all H₂ and He columns, and all air-SDV columns. The only extras with data are the self-SDV set (about 2,300 lines), `Y_SDV_self_296` (424 lines) and `Y_HT_*` (37 lines). None of these is usable by LBLRTM.
- **No `delta_H2O` column** exists in this profile. HITRAN gives H₂O broadening as a width and an exponent only.

**A second, custom export profile ("Matt Everything", same H₂O selection)** gives the same 15,557 rows with identical values, but:
- the members come in a **different order**, with `par_line` first;
- the **member set differs**: `SD_air`/`SD_self` (and their `-err`/`-ref`) are gone, and `delta_SDV_2_air_296` is new.

So HITRANonline profiles are user-defined. The reader must **select members by name** and must treat every member except the core ones as **optional**.

**Multi-molecule export (H₂O + CO₂ main isotopologues, 500–750 cm⁻¹, custom profile, 22,618 rows):**
- Rows are **globally sorted by ν**, with the molecules interleaved (2,795 molecule changes along the file). A single pass works, and no per-molecule merge is needed.
- `trans_id` is unique, and `par_line` matches `nu` and `molec_id` exactly.
- **CO₂ (21,001 lines):** every line has `gamma_self`, `n_self`, `delta_self`, `gamma_H2O`, `n_H2O`, `gamma_CO2`, `n_CO2`, `delta_CO2` and `y_air`.
  - `gamma_CO2`/`n_CO2`/`delta_CO2` are **identical** to the self values, so the self slot and the CO₂-broadener slot never conflict.
  - `n_self` differs from `n_air` on 20,630 lines (by up to 0.17).
  - γ_H2O/γ_air ranges from 1.41 to 2.41.
- **H₂O (1,617 lines):** again no extra-broadening data.
- **Unmodified LNFL on the `par_line` records:** 22,617 lines; the one H₂O line with a `-2 1-2` placeholder label was dropped.

**Built-in coupling table is unsafe with HITRAN2024.** Running unmodified LNFL with `cpl` added **228 coupled CO₂ records without removing the HITRAN lines they duplicate**: its quantum-label match fails against the HITRAN2024 labels. That raised the CO₂ strength sum by 46% (1.395×10⁻²⁰ → 2.039×10⁻²⁰). This is why the table must not be used (§3a).

**Prototype check.** I wrote the 15,557 `par_line` values to a TAPE1 and ran the unmodified LNFL v3.2 (gfortran) with `F160 LNOUT`. It produced a valid TAPE3 with **15,541 lines in 63 blocks**.
- The other **16 lines were rejected** by LNFL's vibrational-state check (`lines_vib_excep`). Each carries the HITRAN2024 placeholder vibrational label `-2 1-2` in its upper or lower state.
- The rejected lines are weak (≤ 7.2×10⁻²⁷), but LNFL drops them even when NLTE is off. Under the new default they are kept (§4a).

## 2. How LBLRTM uses the extra-broadening slots (confirmed in LBLRTM source)

`struct_types.f90` sets `MXBRDMOL = 7`. `oprop.f90` applies, **to any line**:

```
ADDFLAG(m), ADDDATA(3m-2:3m) = { γ_m (296 K), n_m, δ_m }   for broadener m = 1..7
                               (H2O, CO2, O3, N2O, CO, CH4, O2)
α_L = (ρ_tot − Σ_m flag_m ρ_m)·γ_air(T) + Σ_m flag_m ρ_m γ_m (296/T)^n_m
       [+ ρ_self(γ_self − γ_air)(T) if the line's own molecule has no flag]
ν  += Σ_m flag_m ρ_m (δ_m − δ_air)
```

- The existing side files are just particular fills of this table. `wv_co2` fills m=2 on H₂O lines. `co2_co2` fills m=2 on CO₂ lines, which is the self slot. `co2_h2o` and `o2_h2o` fill m=1. `o2_o2` fills m=7 on O₂ lines.
- **Stored exponent is 1 − n.** The code computes `rhoslf·γ_m·(T/296)^x`, where `rhoslf` is a number density (∝ P/T). This is the same form it uses for the main line, whose TMPALF LNFL stores as 1 − n_air. So x must be 1 − n_m to give γ_m·P·(296/T)^n_m. LNFL writes HITRAN exponents this way (§8).
- `ADDFLAG(m) = -1` is the special O₂-UV case. Keep it as is.
- The LBLRTM run must set its own IBRD flag, or none of this data is used.

## 3. Mapping HITRAN parameters to TAPE3

**Core parameters: pass `par_line` through the existing F160 parser.** That gives identical position, intensity, widths, E″, n_air, δ_air, line-coupling flag, quanta and vibrational indices by construction. It also keeps every existing behaviour: the E″ checks, the isotopologue table, NLTE, and the NOCPL and REJ options.

**Extra broadening:** filled per row from the structured columns. Slot m is used only if the line's molecule is 1–47; broadener m itself is one of the 7 above.

| Slot m | HITRAN source (if not NaN) | Rules |
|---|---|---|
| m = 1 (H₂O) on non-H₂O lines | `gamma_H2O`, `n_H2O` δ has no HITRAN column, so δ_1 = δ_air, which adds no extra shift. Missing n → n_air. |
| m = 2 (CO₂) on non-CO₂ lines | `gamma_CO2`, `n_CO2`, `delta_CO2` | missing n → n_air, missing δ → δ_air |
| m = the line's own molecule, if 1–7 (self) | `gamma_self`, `n_self`, `delta_self` | Set the flag only if `n_self` **or** `delta_self` exists. Otherwise leave flag = 0, so LBLRTM keeps its current γ_self with n_air. Missing δ → δ_air. |
| m = 3–6 on other lines | — | HITRAN has no O₃, N₂O, CO or CH₄ broadener columns |

The flag for a slot is set only when γ for that broadener is present. LBLRTM's formula needs γ_m whenever flag_m = 1.

**Precedence for each line and slot:** HITRAN value, then the legacy side file (if EXBRD is on and the file has the line), then no flag.
- Side files are still matched on ν exactly as today, but only to fill holes HITRAN leaves. One example is H₂O broadened by CO₂, which is empty in your export, where `wv_co2_brd_param` (Gamache) still applies.
- TAPE6 reports counts per molecule and slot, split by source: HITRAN, side file, or none.

**Ignored:** H₂ and He broadening; all SDV, HT and Galatry parameters except `n_Y_SDV_air_296` (§3a); `y_self`, `Y_SDV_self_296` and `Y_HT_*`; `a`, `gp` and `gpp`; `statep`/`statepp` (the vibrational labels come from `par_line`); the `-err` and `-ref` fields. `trans_id` is written only to TAPE7 and the log.

## 3a. Line coupling from the HDF (replaces the built-in table)

**How LBLRTM represents coupling** (checked in `oprop.f90`):
- A coupled line is a main record with `IFLAG = 1`, followed by a pseudo-record holding (Y, G) at **200, 250, 296 and 340 K**, stored in the VNU/S, ALFA0/EPP, AMOL/HWHMS and TMPALF/PSHIFT slots.
- LBLRTM interpolates linearly in T and adds `S·Y·(P/P0)` to the line. P is the **total** pressure, so there is one Y per line and no separate self term.

**Rule on the HDF path:**
1. If `y_air` is present and non-zero, and the molecule is 1–47, LNFL writes the line with `IFLAG = 1` and a pseudo-record containing
   - Y(T) = `y_air` · (296/T)^n_Y at T = 200, 250, 296 and 340 K;
   - n_Y = `n_Y_SDV_air_296` when the file has it and `Y_SDV_air_296` equals `y_air` (the same coefficient). Otherwise n_Y = `n_air`, following the missing-exponent rule;
   - G(T) = 0 at all four temperatures, because HITRAN gives no second-order coefficient.
2. If `y_air` is missing or 0, the line is written uncoupled.
3. `y_self` is ignored, because LBLRTM has no slot for it.
4. The `cpl` keyword is **ignored with a warning** when `HDF5` is set, and `CPSTOR_160` is never called. The legacy F160 and F100 paths are unchanged.
5. `NOCPL` still suppresses all coupling, including that from the HDF.
6. TAPE6 reports, per molecule, the number of coupled lines and their source (HITRAN `y_air`).

**What the multi-molecule file shows:**
- The CO₂ `y_air` values all come from ref. 1273 (Hashemi et al. 2020) and are **identical to `Y_SDV_air_296`**. That is, they are the coefficients fitted together with the speed-dependent Voigt (SDV) widths, which differ from the Voigt γ_air by up to 14%.
- `n_Y_SDV_air_296` takes only two values, 0.41 and 1.6.
- 14,157 of 21,001 CO₂ lines have y ≠ 0, with |y| ≤ 0.08 atm⁻¹. These lines carry 62% of the band strength.
- **Most strong 15 µm Q-branch lines have y = 0.** For example, Q(4) at 618.0128 cm⁻¹ has y = 0, whereas the old AER table gives Y(296) = −0.68 atm⁻¹ plus a large G for that line.
- So the HDF-only TAPE3 will have **much weaker Q-branch coupling than AER line files** near 618, 667, 720 and 741 cm⁻¹. Expect radiance differences there, and quantify them in validation (§6).

## 4. Design of the native reader

1. **TAPE5 and command line:** new HOLIND1 keyword `HDF5`, alongside `F160`. The filename is given on the command line as now. `MRG2` (100-character TAPE2), `REJ`, `NLTE`, `NOCPL` and `LNOUT` are unchanged. With `HDF5` set, HITRAN extra broadening is always loaded. `EXBRD` additionally enables the side-file fallback.
2. **New module `lnfl_hdf.f90`:**
   - `hdf_open(file)` checks that `/lbl` exists, then inspects the file's compound type (`h5tget_nmembers_f`, `h5tget_member_name_f`).
     - **Required members:** `par_line`, `molec_id`, `local_iso_id`, `nu`. If any is missing, it stops with a message naming them.
     - **Optional members:** `gamma_self`, `n_self`, `delta_self`, `gamma_H2O`, `n_H2O`, `gamma_CO2`, `n_CO2`, `delta_CO2`, `n_air`, `delta_air` and `trans_id`. Any that are missing are left out of the memory type and treated as all-NaN. TAPE6 lists them as "not in file" so a user knows the profile lacked them.
   - `hdf_read_block(i0, n, …)` reads rows `i0 … i0+n−1` through a **memory compound type that contains only the ~12 needed members, inserted by name** (`par_line` as `character(160)`, `nu` as `real*8`, the rest as `real*4`). HDF5 converts types and picks members by name, so the column order and any future added columns do not matter.
   - Read 10⁴–10⁵ rows per call. Gzip with 31-row chunks makes small hyperslabs slow, so read large ones. Find the VMIN index by binary search on `nu`, reading only `nu` with a 1-member compound. Stop at VMAX.
   - Detect NaN with `ieee_is_nan` (`ieee_arithmetic`) on the doubles before narrowing to `real*4`.
3. **Refactor `RDFIL1_f160`:** split it into "get the next 160-character record" and "parse the record into `/MANE/`". The HDF path supplies records from `par_line` instead of TAPE1, so the parsing and vibrational-state logic is shared and does not drift.
4. **New `HDFBRD(iblock)`:** fills `ADDFLAG`/`ADDDATA` for the block from the row values carried alongside each line, keyed by row index rather than by ν. It runs before the existing `BRDMATCH`, which is changed to fill only slots that are still empty.
5. **Molecule filter:** rows with `molec_id` > 47 are skipped before parsing and counted in TAPE6.
6. **Multi-molecule input:** HITRANonline can export several molecules into one file. Verify that such a file is still sorted by ν (§7-2). If several files are given, merge them by ν, or require a single file for version 1.
7. **Build:** in `makefile.common`, add `HDF5_FC ?= h5fc` with `-DLNFL_HDF5`. Without HDF5 the build is exactly as today, and the `HDF5` keyword then gives a clear error. Add a Dockerfile step (e.g., `libhdf5-fortran-dev`) and record the gfortran flags the legacy code needs (`-fallow-argument-mismatch -std=legacy`; the current flags fail on gfortran ≥ 10).

## 4a. Keeping lines with unmatched vibrational states (new default, all input paths)

**Today:** in `RDFIL1_f160` (and the matching code in `RDFIL1`), a line whose upper or lower vibrational label is not in the `set_vib_map` tables gets `ivup` or `ivlo = -99`. LNFL then writes it to `lines_vib_excep` and **skips it** (`go to 50`), whether or not NLTE is on.

**Change:**
1. The line is **kept**. The unmatched index is set to **0**, meaning "unassigned"; the matched index, if any, is kept. Processing continues to the strength check, REJ and the output block exactly as for any other line.
2. `VIBQ1` returns at once, without tagging MOL, if `ivup ≤ 0` or `ivlo ≤ 0`. So in an NLTE run these lines reach LBLRTM with a plain molecule ID and are **treated as LTE**, the same as lines of molecules without NLTE state tables. Without this guard, H₂O index 0 would pass the `≤ NUMH2O` test and give a malformed tag.
3. The index 0 fits the existing `2I3` field of `QUANT1` and TAPE7, and it cannot match a line-coupling record (`QUANTC`), so line coupling is unaffected.
4. `lines_vib_excep` is still written, now as a **report** of kept lines rather than rejected ones. TAPE6 gets one count per molecule in the summary table, and the banner text changes from "SKIPPING ASSOCIATED LINES" to "KEPT, VIBRATIONAL INDEX SET TO 0 (LTE IN NLTE RUNS)".
5. A new HOLIND1 keyword, `VSKIP`, restores the old rejection behaviour for anyone who needs bit-for-bit reproduction of old TAPE3 files. (Not `VSKIP`: LNFL matches keywords as substrings, so `VSKIP` would also switch on `REJ`.)

**Effect:** for the H₂O example, TAPE3 goes from 15,541 to 15,557 lines. The release notes must say that old and new TAPE3 files from the same TAPE1 can differ by these lines unless `VSKIP` is set.

## 5. Work breakdown and effort

| # | Task | Effort |
|---|---|---|
| 1 | Refactor `RDFIL1_f160` into record source and parser. Check that TAPE3 is bit-identical on existing test cases (with `VSKIP`). | 1 week |
| 1a | Keep unmatched-vibrational-state lines (§4a): `RDFIL1_f160`/`RDFIL1` change, `VIBQ1` guard, `VSKIP` keyword, TAPE6 counts | 0.5 week |
| 2 | `lnfl_hdf.f90` reader, keyword, molecule filter, binary-search start | 1.5–2 weeks |
| 3 | `HDFBRD` slot mapping, side-file fallback in `BRDMATCH`, TAPE6 coverage report | 1 week |
| 3a | HDF line coupling: build the pseudo-record from `y_air`/`n_Y`, account for blocks (2 records per coupled line), ignore `cpl`, TAPE6 counts | 0.5–1 week |
| 4 | Build system, Docker, CI with the HDF5 and non-HDF5 builds | 0.5 week |
| 5 | Validation (§6) | 1.5 weeks |
| 6 | Docs: `lnfl_instructions`, release notes, an example HDF run | 0.5 week |
| | **Total** | **~7–8.5 weeks** |

## 6. Validation

1. **Core identity:** compare TAPE3 from `HDF5` (with extras turned off) against TAPE3 from `F160` run on the extracted `par_line` records. They must be bit-identical. The extraction script already exists from the prototype (`tools/extract_par.py`).
1a. **Vibrational-state default:** with `VSKIP`, TAPE3 must be bit-identical to LNFL v3.2. Without it, the H₂O example must give 15,557 lines, the 16 extra lines must carry indices of 0 and untagged MOL values, and an NLTE LBLRTM run must treat them as LTE.
2. **Extra-broadening unit tests:** synthetic HDF rows covering every combination of NaN and non-NaN γ, n and δ for slots 1, 2 and self. Check the ADDFLAG/ADDDATA values against the rules in §3.
3. **Side-file parity:** for CO₂ and O₂, compare the HITRAN-filled slots with the current `co2_co2`/`o2_o2`/`co2_h2o`/`o2_h2o` values. Report every difference, because these are real spectroscopic changes that users should know about.
4. **LBLRTM radiances:** run the standard LBLRTM IR and MW run_examples with IBRD on, comparing the legacy F160 with side files against HDF5. Report the per-channel radiance and BT differences, attributed by molecule.
4a. **Line coupling:**
   - Check unit-level that the pseudo-record (Y at the four temperatures, G = 0) round-trips through LBLRTM's interpolation.
   - Check the sign convention against an LBLRTM run of a P/R line where both HITRAN and AER give a Y.
   - Quantify the 15 µm Q-branch radiance change (618, 667, 720, 741 cm⁻¹) between the HDF-only TAPE3 and an AER-line-file TAPE3. This is a known, intentional consequence of the "HDF or nothing" rule.
5. **Edge cases:** VMIN/VMAX falling inside an HDF chunk; an empty selection; molecule > 47; a file with no extra-broadening columns; a NaN `gamma_self`; S below the `real*4` range.

## 7. Open items

None. All design questions are resolved:
- Multi-molecule files are globally sorted by ν with the same `/lbl` layout.
- CO₂ broadening of H₂O is not in HITRAN, so it comes only from the `wv_co2_brd_param` fallback.
- The coupling temperature exponent follows the `n_Y_SDV_air_296` rule.
- A missing shift uses δ_air.
- O₂ coupling is deferred.

## 8. Implementation status (Dec 2026)

Implemented in `lnfl/` on branch `claude/lnfl-hdf5`: plan steps 1, 1a, 2, 3, 3a and 6, plus the build part of step 4.

**Where it differs from §4:**
- **Required members** are `par_line`, `molec_id` and `nu`. `local_iso_id` is not needed, because the isotopologue comes from `par_line`.
- **Reading members.** Members are read one at a time, each through a one-member compound type, into a window of 8,192 rows. A 256 MiB chunk cache means each gzip chunk is still decompressed once per window. `trans_id`, `n_air` and `delta_air` are not read: the air values come from `par_line`, as in the TAPE3 line itself.
- **Order of `HDFBRD` and `BRDMATCH`.** `HDFBRD` runs *after* `BRDMATCH` and overwrites any slot HITRAN has. This has the same effect as "side files fill only empty slots", and leaves `BRDMATCH` unchanged.
- **Carrying the row.** The row index travels with each line through `/HDFROW/`, `MOVE` and `BLKOUT`. `BLKOUT` writes it to a scratch unit (13) next to TAPE10, and it is read back block by block.
- **Batch size.** In HDF5 mode `RDFIL1_f160` reads 25 records per call instead of 50. Each line can add a coupling record, so this keeps the `/MANE/` arrays (52) from overflowing. The batch size does not change the output.
- **Build.** `make HDF5=1` compiles `src/lnfl_hdf.f90` with `h5fc`. Plain `make` links `src/lnfl_hdf_stub.f90` instead, and the `HDF5` keyword then stops with a message. No preprocessor is used.

**Findings while implementing:**
- **Exponent convention.** HITRAN n is stored as 1 − n (§2). *To confirm:* whether AER's side files store n or 1 − n. LNFL copies their exponent column unchanged, and the files are not public, so this could not be checked here. If they hold n, legacy EXBRD runs have been applying the wrong temperature dependence.
- **v3.2 bug, fixed.** `RDWVCO2` dimensioned `/WV_CO2_BRD/` at 320,000 but `BRDMATCH` at 270,000. So the H₂O-by-CO₂ widths, exponents and shifts written to TAPE3 came from the wrong memory (fixed in a separate commit; see the release notes).
- **Sentinel in ADDFLAG.** Text runs without EXBRD write −654321 in ADDFLAG(1) of the first line of each block. This is the storage-length marker `LSTW2`, which is EQUIVALENCEd to it. HDF5 runs clear the slots, so they write 0 there. Otherwise, HDF5 runs of the H₂O example are identical to text runs.

**Validation done** (scripts in `tools/`):
- **Text-input regression.** `F160` runs, with and without `VSKIP`/`NLTE`, are unchanged. This includes the synthetic coupled-record file (`-1`/`-5` records at block boundaries). With `VSKIP` the output is bit-identical to v3.2.
- **Core identity (§6-1).** For the H₂O example (both profiles) and the H₂O+CO₂ example with NOCPL, the core fields of the HDF5 TAPE3 equal those of the `F160` TAPE3 from the extracted `par_line` records. Only ADDFLAG/ADDDATA differ: the sentinel, plus the HITRAN slots. The two H₂O profiles, with different column orders, give the same TAPE3.
- **Independent check.** `check_hdf_tape3.py` recomputes every slot and coupling record from the HDF5 file with h5py/numpy. Everything matches for:
  - the H₂O+CO₂ file: 21,001 CO₂ lines with H₂O and self slots, and 14,157 coupled lines, all with n_Y = `n_Y_SDV_air_296`;
  - a synthetic edge-case file: three members dropped, columns reversed, NaN or zero `y_air`, `Y_SDV_air_296` ≠ `y_air` (giving n_air for all 5,085 coupled lines), NaN n/δ, molecules 48 and 55 (222 rows skipped), and VMIN inside the file (binary search).
- **Side-file precedence.** With synthetic side files and `EXBRD`, H₂O-by-CO₂ comes from `wv_co2_brd_param`. The 50 CO₂ self entries from `co2_co2_brd_param` are replaced by HITRAN, and TAPE6 counts both.

**Added later (Dec 2026):**
- **AER coupling tables.** Where the file has `lm_flag` = 1, 3 or 5 and the `lm_air_*`/`lm_self_*` columns, LNFL writes those Y,G records exactly, taking precedence over `y_air`. These columns come from `tools/par2hdf.py` when it converts the AER line file. AER's Y(T) is often not a power law (fit errors up to 45% on the built-in records) and has G ≠ 0, so `y_air` with an exponent could not carry it. In HDF5 mode `RDFIL1_f160` now reads 17 records per call, because a `-5` line takes three entries.
- **TAPE7 coupling records** for HDF5 input carry the molecule number in columns 1–2. Without it, LNFL skips the record on input, so TAPE7 could not be read back.
- **Converter, subset and merge tools:** see `docs/hdf_tools.md`.
- **LNFL v3.2 limitation found while testing:** its F160 text reader cannot read coupling records. Records without a molecule number are dropped; with one, it crashes, because the F160 flag field cannot be negative. So the AER line file is read in the 100-character format.
- **F160 coupling (fixes the above).** `RDFIL1_f160` now reads coupling records after 160-character lines. The records that follow a line give its flag. Each read is extended so a group stays together, and a record is kept only if its line is. The same AER lines in 100- and 160-character form give identical TAPE3 and TAPE7.
- **Bug fixes found with synthetic `-5` lines:**
  - 100-character `RDFIL1`/`RDFIL2`: a `-5` line below VMIN made LNFL read the next line as a coupling record (crash), and a strength-rejected `-5` line kept its foreign record.
  - HDF5: `lm_flag` 3/5 wrote one record too many, which for 5 overflowed the block arrays.
- **Labels.** The AER O₂ band label is kept whole: `par2hdf.py` copies text it cannot map as quanta, and the F160 reader keeps text in columns 98–107 (blank in HITRAN for classes 2, 5, 6).
- **Einstein A.** `par2hdf.py --trans r2` computes A from the HITRAN-96 R² that old 100-character records hold. On the AER CO₂ coupling lines this agrees with HITRAN A × S/S_HITRAN to 0.1%.

**Still to do:**
- §6-3 side-file parity, which needs AER's side files.
- §6-4/4a LBLRTM and CLBLM radiance runs, including the 15 µm Q-branch comparison.
- `MRG2` together with `HDF5`, which is not yet exercised.
- Docker/CI (step 4).
