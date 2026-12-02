# tools/xs_update — scripts for the HITRAN cross-section update

These scripts produced the CLBLM cross-section (XS) update on branch
`claude/hitran-cross-sections-lblrtm-2ofeva`. Background, choices and results are in
`docs/XS_UPDATE.md`; the session handoff is `docs/HANDOFF.md`.

All scripts are plain Python 3 (numpy; netCDF4 for the profile scripts). Most take a
working directory `WORK`; `data/` in this folder is a ready-made `WORK` holding the
intermediate files from 2026-12-02, so later steps can run without re-fetching.

## Data files (`data/`)

| File | Made by | Content |
|---|---|---|
| `meta.json` | `fetch_meta.py` | HITRANonline XS metadata for all 619 molecules (per data set: id, IR/UV, range, T, p, resolution, npts, broadener) |
| `existing.json` | `existing.py` | T/p of every file referenced by the existing `cross-sections/FSCDXS` |
| `rows.json` | `report.py` | per-molecule summary used for the inventory (min p, T at min p, LBLRTM name) |
| `refs.json` | `fetch_refs.py` | HITRAN literature reference id + citation per data set (for the 137 target molecules) |
| `plan.json` | `plan2.py` | the selection: per molecule, bands (v1, v2, native dv, resolution, source ref, role) and the files (HITRAN id, T, p) in each band |
| `newmap.json` | `genconst.py` | new molecules: HITRAN molecule id -> CLBLM ALIAS index (45-139), aliases, mass |
| `atom_profiles.json` | `atom_vocs.py` | ATom-derived VOC profiles (ppmv on the 50 CLBLM levels) before the CHCl3/1,2-DCE AGAGE rescaling |
| `waccm2020_profiles.json` | `waccm_radicals.py` | WACCM 2020 profiles (ppmv) for BrONO2, Cl2O2, OClO |

Not committed (large or re-downloadable): HITRAN `.xsc` files (`data/raw/`, made by
`build_xs.py download`), ATom netCDF merges, WACCM netCDF files, AGAGE/WMO/Droste PDFs.

## Scripts

| Script | Purpose | Usage |
|---|---|---|
| `fetch_meta.py` | Pull HITRANonline XS metadata (public `/xsc/get-meta`); needs `xsc.html` (the `/xsc/` page) in WORK | `python3 fetch_meta.py WORK` |
| `existing.py` | Read T/p of existing AER XS files listed in FSCDXS | `python3 existing.py XSREPO WORK/existing.json` |
| `report.py` | Inventory table (CSV) of HITRAN vs LBLRTM | `python3 report.py WORK OUTDIR` |
| `md.py` | Inventory in Markdown | `python3 md.py WORK OUT.md` |
| `fetch_refs.py` | Literature reference per HITRAN data set | `python3 fetch_refs.py WORK` |
| `plan2.py` | Selection of data sets (rules in its docstring and `docs/XS_UPDATE.md` 4.1) | `python3 plan2.py WORK` |
| `molmass.py` | Molecular mass from a HITRAN formula string | imported |
| `newnames.json` | ALIAS names chosen for the new molecules | input to `genconst.py` |
| `genconst.py` | Generated the ALIAS/XSMASS tables in `src/common/clblm_ConstParam.f90` (already applied; one-shot) | `python3 genconst.py WORK clblm_ConstParam.f90 WORK/newmap.json newnames.json` |
| `build_xs.py` | HITRAN API headers -> download -> convert to AER format + new FSCDXS | `HITRAN_API_KEY` env; `python3 build_xs.py headers WORK`, `download WORK`, `convert WORK clblm_data/spectroscopy/xs cross-sections --dv native` |
| `fix_old_xs.py` | Corrected copies of old submodule files in `hx/` (Torr files without TORR flag: PAN, NF3, furan, acetic acid, HFC-236fa, HFC-245fa; HCFC-225cb name/columns) and FSCDXS repointing; run after `build_xs.py convert` | `python3 fix_old_xs.py ../../clblm_data/spectroscopy/xs` |
| `gen_xsprof.py` | Inserted the default-profile DATA block (2020 long-lived species, -99 no-default entries) into `scene_ModelAtm.f90` (already applied; **one-shot**, do not re-run on the edited file) | `python3 gen_xsprof.py scene_ModelAtm.f90 clblm_ConstParam.f90` |
| `waccm_radicals.py` | WACCM 2020 global-mean profiles for BrONO2, Cl2O2, OClO from CCMI-2022 CESM2-WACCM refD2 AmonZ | `python3 waccm_radicals.py WACCM_DIR scene_ModelAtm.f90 > waccm.json` |
| `atom_vocs.py` | ATom-derived short-lived VOC profiles from the ORNL DAAC merges | `python3 atom_vocs.py ATOM_NC_DIR scene_ModelAtm.f90 > atom.json` |
| `hitran_xsc_inventory.md` | The inventory given to the user (all HITRAN XS vs LBLRTM) | — |
| `e2e/` | End-to-end CLBLM test: LNFL TAPE5 (AER v3.9 line file), scene TAPE5s, CLBLM configs, analysis script; see `e2e/README.md` | — |

## Notes for `build_xs.py`

- `headers` works against the live HITRAN API (tested 2026-12-02; output
  `data/headers.json`, committed, contains no key). It never prints the request URL
  because the API key is part of the path.
- HITRAN `.xsc` values are read split on whitespace, not in fixed 10-character
  columns, because one file has a malformed value (`docs/XS_UPDATE.md` 5.1).
- `convert` also writes `data/manifest.json` (one record per output file: molecule,
  band, range, npts, T, p, HITRAN id and reference).
- `convert` writes AER format 91 files with pressure in Torr and `SOURCE(3)='      TORR'`,
  re-grids every band onto one grid (finest native spacing with `--dv native`;
  `--dv res4` would use resolution/4), and merges the result into a copy of the
  existing FSCDXS. Remove the `clblm_data/spectroscopy/xs/FSCDXS` symlink before
  running so the submodule's FSCDXS is not overwritten.
- `UPDATE`, `EXIST_INDEX`, `FLAG`, `FLAG_BAND` and `KEEP_OLD` at the top encode which
  existing molecules are replaced and the line/XS preference flags. `KEEP_OLD` is now
  empty: the ClONO2 1320-1680 cm-1 piece it used to name does not exist in the old
  files (`docs/XS_UPDATE.md` 4.4).
- HFE-356mmz1 and methyl trifluoroacetate have T = 0 in HITRAN; 296 K is written.
