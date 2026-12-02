# End-to-end CLBLM test of the HITRAN cross-section update (2026-12-02)

Inputs used for the first full CLBLM runs with the new XS data. Results and the
bugs they exposed are in `docs/XS_UPDATE.md` (sections 5.1 and 7).

## Line file (TAPE3)
- AER line file **v3.9** (latest on Zenodo, record 18881607, published 2026-03-05,
  `aer_v_3.9.tgz`, md5 `2364f426c98eb21de820a5e704a791c5`; concept DOI
  10.5281/zenodo.3837549).
- LNFL from AER-RC/LNFL `master` (e79c278, LNFL v3.2), built with
  `make -f make_lnfl all P_TYPE=sgl FC_TYPE=gnu PLTFRM=linux FC=gfortran
  FCFLAG="-frecord-marker=4 -fallow-argument-mismatch" UTIL_FILE=util_gfortran.f90`
  from `build/` (the stock `linuxGNUsgl` target fails with current gfortran:
  BUFIN/BUFOUT argument mismatches).
- `LNFL_TAPE5`: 400-3550 cm-1, all 47 molecules, `EXBRD`; `TAPE1` = 
  `aer_v_3.9/line_file/aer_v_3.9`; the `extra_brd_params/*` files linked into the run
  directory. The line-coupling records are already in the main file (`lncpl_lines` is
  an extract of them), so no `MRG2` merge. Output: 767 MB, 4,892,186 lines, ~4.5 min.
  Not committed (too large); rebuild with the above.

## Scenes and runs
`scene_writer TAPE5_x scenes_x.nc`, then `clblm` with `clblm_config.x.json` copied to
`clblm_config.json` (scene paths assume `user_archive/scene_files/`). US standard
atmosphere, nadir from 100 km, 700-1300 cm-1, mono radiance and total transmittance.

| Case | XS molecules | Profiles | `x-sections-p-convolution` |
|---|---|---|---|
| R | none | - | - |
| A0 | F11, PFC-318, BRONO2, CH2F2, CHCL3, ISOP, PROPANE | standard (defaults) | true (default) |
| A1 | same scene as A0 | standard | false (like LBLRTM IXSBIN=1) |
| B | C2F6 | user, 4.9 ppt constant | true |
| C | HFE-7100 | standard (none exists) | scene_writer must stop |

`analyze.py SCRATCH` compares brightness temperatures of each case with R; it expects
the outputs in `SCRATCH/e2e/v2_<case>/clblm_out/<case>/` (edit the glob for other
layouts).
