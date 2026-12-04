# LBLRTM band-count and analytic-Jacobian tests (bugs 9, 13, 14)

These are the scratch scripts from the third session, saved here so the tests can be
rebuilt. They are not part of the patch packages. Set `LBLTEST` to a scratch root that
has this layout (paths are hard-coded relative to it):

| Path under `$LBLTEST` | Content |
|---|---|
| `b6b/bin/{v_new,v_base,v_stock,i_new,i_base}` | LBLRTM dbl builds: v12.17 patched / previous package / unpatched; isotop.ip patched / previous package |
| `xsrepo/` | cross-sections repo 83742ae + patch (`FSCDXS`, `xs/`) |
| `lnfl/run_full/TAPE3`, `lnfl/run_iso/TAPE3` | TAPE3 for v12.17 (LNFL v3.2, AER v3.9) and for isotop.ip (LNFL isotop.ip) |
| `lbl/data/absco-ref_wv-mt-ckd.nc` | MT_CKD file from the LBLRTM repo |
| `b6t/`, `b6t/aj/` | copies of these scripts; runs go to `b6t/runs*` and `b6t/aj/runs/` |

`lbl.py` (TAPE5 writer and TAPE12 reader) also expects `../lnfl/run/TAPE3` and
`../lbl/data/` next to its own folder; adjust if needed.

- `t6.py`, `t6help.py`: CH3CN user profile (150 ppt). Single-run cases at band 1 and
  band 6 (4340-4370 cm-1), plus no-XS and ethanol regression runs.
- `multi.py`, `multi_lib.py`, `r2.py`: a 3-run TAPE5 with CH3CN at 700-1200 cm-1 (3 bands
  per run). The last run must be bit-identical to a single run.
- `aj/aj.py`: analytic Jacobians at 800-900 cm-1 with F11 and CH3CN. Step 1 writes the
  ODs (`IMRG=1, IOD=3, IPUNCH=2`). Step 2 writes the radiances (`IMRG=40`, `ODint_` +
  `laytot`). Step 3 writes the Jacobians (`IEMIT=3, IMRG=40, IHIRAC=1, ILBLF4=1,
  IOD=3, NSPCRT=0`). Step 3 needs an `AJ/` directory and writes 85 files `AJ/*RDderivDNW_00_*`.
- `aj/multi_aj.py` (`multi_aj_i.py` for isotop.ip): step 3 repeated n times in one TAPE5.
  Stock LBLRTM gives wrong Jacobians at n=6 and crashes at n=7; the fixed builds are
  bit-identical to a single run.
- `aj/ajread.py`: `panels(file)` reads the Jacobian files (panels of 2400 points, f8).
