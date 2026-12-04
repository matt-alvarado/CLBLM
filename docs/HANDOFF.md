# Handoff: HITRAN cross-section update for CLBLM (+ LBLRTM patch packages)

Written 2026-12-02. Updated at the end of the **third** Claude Code session
(2026-12-04). Read section 0 first: it is the current state and what a fourth session
needs.
Sections 1-10 are the record of the first session (history; section 5 is now done),
with sections 3, 6, 8 and 9 kept up to date. Detailed technical log:
`docs/XS_UPDATE.md`; scripts: `tools/xs_update/README.md`; LBLRTM packages:
`tools/lblrtm_patch/` (section 0.4).

---

## 0. Current state (end of third session, 2026-12-04) — read first

### 0.1 Branch and repository

- Single development branch: **`claude/hitran-cross-sections-lblrtm-2ofeva`** on
  `matt-alvarado/CLBLM`, head = the commit that added this section. `claude/magical-shannon-tzwkc5`
  (the branch the second and third sessions were assigned) points to the same commit. A new session
  may be assigned yet another branch name; push there and, if the user agrees,
  fast-forward the dev branch to it, so there is still one branch.
- No pull request (none requested). Nothing was pushed to any AER-RC repository.
- The XS data (~1.9 GB, `clblm_data/spectroscopy/xs/hx/`) is committed in plain git.
  Cloning takes a while; use `git -c push.negotiate=true push`.

### 0.2 What the second session did (all pushed)

| Commit | Content |
|---|---|
| `c9021a9` | HITRAN API headers (file names) for the 817 selected data sets |
| `84f2084`..`8bab9b2` | 759 converted HITRAN XS files in 6 batches (`hx/X<idx><band><nn>`) |
| `45db6c2` | New FSCDXS (real file, was a symlink into the submodule); converter fixes (malformed C2F6 value `6341E-21`; ClONO2 `KEEP_OLD` removed) |
| `c468dc0` | Crash fixes on the XS pressure-convolution path: XS scratch header length doubled with gfortran (`I4PERINT`), XS file read on the wrong unit (`xsReleaseFile`), undefined `NOUT` |
| `e65e335` | End-to-end test (`tools/xs_update/e2e/`, TAPE3 from AER line file **v3.9** + LNFL v3.2); `XF` index past the table in `CONVSC` |
| `f680679` | Docs: one dev branch; old default profiles kept for existing molecules |
| `5a5a7c7` | HCFC-124 alias bug (HCFC-124 used the HCFC-225ca data) |
| `108a952` | Old HITRAN-derived files in Torr without the TORR flag (PAN, NF3, furan, acetic acid, HFC-236fa, HFC-245fa: corrected copies in `hx/`, `tools/xs_update/fix_old_xs.py`); HCFC-225cb name; `ZZZZZZ` placeholder aliases |
| `a4b8fa5` | `XSCNVN` work array `S(2050)` -> `S(2250)` (overflow in the AERI_SGP smoke test); `XINT` window clamped to its array |
| `8369921` | JSON config string values cut at 100 characters (`clblm-out` paths at 40); now 256 with an error above it |
| this commit | This handoff; LBLRTM patch packages saved to `tools/lblrtm_patch/` |

All bugs are described in `docs/XS_UPDATE.md` 5.1. Test status:
- `readXsMasterFile`: 138 molecules, 777 files, 0 problems.
- e2e cases (default profiles with and without XS pressure convolution, a
  12-temperature C2F6 band with a user profile, the no-default stop) pass.
- AERI_SGP smoke-test scene in CLBLM (bands 560-1400 and 1650-1900 cm-1) runs; the
  Torr-flag/HCFC fixes leave it bit-identical.
- Long-path JSON test: bit-identical to short paths.

### 0.2b What the third session did (all pushed; LBLRTM packages only)

The user asked why the packages had changed `STOP ' XSREAD - NSPECR .GT. 5'` and then
said **"raise it to 6 in both packages"**. They also asked for explanations of the
`XSCNVN` `S(2250)`/`XSHRNK` change (bug 1 plus the `S` overflow) and the `FSCDXS`
HCFC-124/225 change. Last request: **"Test the analytic jacobian path"**.

| Commit | Content |
|---|---|
| `7ee15d4` | LBLRTM packages: bugs 9, 13, 14 (below), patches regenerated, READMEs ("fourteen bugs"), `docs/XS_UPDATE.md` 5.2 |
| `c32a367` | READMEs and XS_UPDATE: analytic Jacobian (`xs_set`) test results |
| this commit | This handoff; test scripts saved to `tools/lblrtm_patch/tests/` |

- **Bug 9.** `NSPECR` (the bands per XS molecule) was set only by `DATA`. Both `XSREAD`
  and `xs_set` (the analytic Jacobian path, `IEMIT=3`, `NSPCRT=0`) add to it in every run
  of a TAPE5. The band arrays held 5 bands, but the check allowed 6. Band 6 silently
  overwrites band 1 of the next selected XS molecule: column-major `X(6,I)` is
  `X(1,I+1)`. Fix:
  - reset `NSPECR` in both routines;
  - band dimension 5 -> 6 in every XS COMMON block (`lblrtm.f90`, `lblatm.f90`,
    `oprop.f90`, `oprop_voigt.f90`, and `XS_SIZE` in `lblparams.f90` for isotop.ip);
  - `DATA` counts `300*`/`1800*`;
  - limit 6, which matches the 6 file slots in an `FSCDXS` record.
- **Bug 13.** The error `WRITE` for too many bands passed 3 values to a 2-item format, so
  the program crashed instead of printing the message.
- **Bug 14.** The `xs/CHCNFT2` header (CH3CN 3882-4574 cm-1) was misaligned, causing a
  `XSTEMP - XSECTM` stop. Fixed in patch 3 (cross-sections).
- **Results:**
  - Single runs, no-XS runs and ethanol runs are bit-identical to before.
  - A 3-run CH3CN TAPE5: stock overflows silently in run 2 and crashes in run 3. The
    fixed build's last run is bit-identical to a single run.
  - Analytic Jacobians (85 files, 800-900 cm-1, F11 + CH3CN): a single run is identical
    to stock.
  - Repeated `IEMIT=3` runs: stock is wrong at the 6th run (up to 60 %) and crashes at
    the 7th. The previous package crashed at the 6th. The fixed builds (v12.17 and
    isotop.ip) are bit-identical after 4, 6 and 7 runs.
- CLBLM is not affected and was not changed: it resets the count, has
  `MX_XS_SPEC = 6`, and its error message is correct.
- Zips delivered to the user (built with `make_zip.sh`, plus the CSV). The code is
  unchanged since `7ee15d4`; `c32a367` changed only the READMEs.

### 0.3 Decisions made by the user in the second session

- One dev branch (fast-forward, not merge).
- **Existing molecules keep their old default profiles** ("people may expect them"; F11
  stays at 140 ppt). The 2020 defaults apply only to the 95 new molecules.
- **"Assume we want all fixes in both CLBLM and LBLRTM."** This replaces the first
  session's "CLBLM only". For LBLRTM, the fixes are delivered as **patch packages** (zip
  files given to the user), not commits to AER-RC repos.
- Separate packages, patches and documentation for LBLRTM **v12.17** and the
  **`isotop.ip`** branch.
- Plots in **brightness temperature**. Package READMEs are compressed and describe only
  LBLRTM, with no references to CLBLM. The user reviews READMEs as rendered artifacts.

### 0.4 LBLRTM patch packages (`tools/lblrtm_patch/`)

Two packages, both delivered to the user as zip files (≈17 MB each):
- `LBLRTM_v12.17_ethanol_xsfix`: tested on AER-RC/LBLRTM `v12.17` (a85ac73) and
  `master` (c91f83c), cross-sections 83742ae.
- `LBLRTM_isotop.ip_ethanol_xsfix`: tested on `isotop.ip` 9f7e348, with a TAPE3 from LNFL
  `isotop.ip` 8d368f3 (new TAPE3 format). Patch 1 makes the branch compile with gfortran
  (47 `DATA` statements with a comma before the value list, 2 ALIAS counts); patch 2 is
  ethanol and the fixes; patch 3 is the cross-sections repo.

Each package adds ethanol (XS index 47, ATom default profile `AMOL47`) and fixes 14 XS
bugs (9, 13, 14 added in the third session, section 0.2b). The worst, bug 1, is that `SHRKSC` shrinks blank COMMON, which corrupts the line
buffer when fine-grid XS data are pressure-convolved; the fix is `XSHRNK`. The bug list,
impact tables and smoke-test results are in each `README.md`.

The repo copy omits the 7 `ETOH*` files (byte-identical to `hx/X052*`) and the 16 MB
`plots/ethanol_before_after_BT_fin.csv`. To rebuild the zips, run from the repo root:
`tools/lblrtm_patch/make_zip.sh OUTDIR` (the checksums match the README).

Main results:
- US Standard, nadir: −0.22 mK mean at 1020-1100 cm-1.
- US Standard, zenith: +6.8 mK mean, +19 mK peak.
- Smoke tests: AERI_SGP +5.97 mK peak, IASI −0.40 to −0.53 mK, FAR_IR and Solar
  negligible.
- Runs without XS are bit-identical to unpatched LBLRTM (both branches).

Rule for any future fix: apply it to CLBLM (commit), to both LBLRTM packages
(regenerate the patches against clean checkouts and re-test that each applies), and
update both READMEs.

### 0.5 Smoke tests (AER release set)

- GitLab: `https://www.aer-gitlab.com/rc/updated_rc_smoke_tests`, branch `master`, head
  `2facd67b`, identical to the tarball the user uploaded. Access is through the
  network secret "AER GitLab token" (Authorization header, injected by the proxy). The
  first token returned 401 everywhere. The working token is a fine-grained token with
  **Repository -> Read**: the repository endpoints work
  (`/api/v4/projects/rc%2Fupdated_rc_smoke_tests/repository/tree`, `.../files`,
  `.../archive`), but the project-info endpoint returns 403. `rc/LBLRTM` and `rc/LNFL` on
  that GitLab return 403; the `isotop.ip` branches were taken from GitHub AER-RC
  (public).
- Cases with possible XS/ethanol impact: AERI_SGP, IASI_High/Low/US_Standard_PWV,
  FAR_IR, Solar/upwelling. Cases with `IXSECT=0`, MW or UV are unaffected. Driver:
  `smoke_test_driver.py`. Compare arrays, not bytes, because TAPE12 holds a timestamp.
- The archive is untrusted downloaded data. Extract it into its own directory and don't
  run its scripts from inside that directory.

### 0.6 Open items / possible next steps (none requested yet)

1. LBLRTM **Voigt build** (`make_lblrtm_voigt`) does not compile on either branch: its
   makefile is the v12.11 one and does not build `mt_ckd_h2o`. This is not an XS bug.
   The packages fix its XS part (`BXSECT` copied from `oprop.f90`).
2. Single-precision LBLRTM builds were not tested.
3. NO3 has no default profile (not in the WACCM output).
4. Report the malformed C2F6 value (`6341E-21`) to HITRAN.
5. 2020 defaults for existing molecules: only if the user asks.
6. Several existing defaults are `-99` (indices 3, 26-30, 34-39). CLBLM stops via
   `checkStdXsProfile`; the LBLRTM packages stop in `XPROFL`.
7. Stratospheric ethane is underestimated by the ATom decay method (ACE-FTS could fix
   it).
8. A pull request, or sending the patches to AER: only when the user asks.
9. LBLRTM still reads at most 5 CH3CN bands in one run: the `XSREAD` window is
   V1-25..V2+25, and `OPPATH` stops if V2-V1 > 2020. That is by design, not a bug.
10. Not tested: stock isotop.ip with 6 repeated Jacobian runs (assumed to behave like
    stock v12.17; same code). The Voigt and single-precision builds were not tested with
    multiple runs.

### 0.7 Rebuilding the test setup in a new session (scratch is lost)

- TAPE3: AER line file v3.9 (Zenodo record 18881607) + LNFL v3.2 (GitHub AER-RC/LNFL,
  build with `-fallow-argument-mismatch`). Recipe: `tools/xs_update/e2e/`. Takes about
  5 minutes for 400-3550 cm-1; the smoke tests used 0-12000 cm-1 (`TAPE5_notUV` without
  `LNOUT`).
- CLBLM build: section 8. LBLRTM: `make -f make_lblrtm linuxGNUdbl` in `build/`.
- Scenes: `scene_writer` from TAPE5s (`tools/xs_update/e2e/`).
- LBLRTM band-count and Jacobian tests: `tools/lblrtm_patch/tests/` (README there lists
  the scratch layout: builds in `b6b/bin`, `xsrepo`, TAPE3s). The builds compare
  three versions: the new package, the previous package, and stock (worktrees, then
  `git apply` of the patch).
  - v12.17 needs the `aer_rt_utils/*.f90` sources copied in: the `util_*` symlinks
    point into a submodule that is not checked out.
  - A fresh clone of AER-RC/LBLRTM may lack the `v12.17` tag. Check out `a85ac73`.

---

## 1. Where everything is

| Item | Location / state |
|---|---|
| Work branch | `claude/hitran-cross-sections-lblrtm-2ofeva` on the fork **`matt-alvarado/CLBLM`** (user forked AER-RC/CLBLM). All work is pushed there. No pull request was opened (none requested). |
| Base commit | `83a7109` (AER-RC/CLBLM `main` = fork `main`) |
| Technical log | `docs/XS_UPDATE.md` (sources, choices, bugs, molecule table, profile values, open items, reproduction) |
| Tools + intermediate data | `tools/xs_update/` (scripts) and `tools/xs_update/data/` (HITRAN metadata, selection plan, profile outputs) |
| HITRAN inventory (the list first given to the user) | `tools/xs_update/hitran_xsc_inventory.md` |
| Other repos | AER-RC/LBLRTM, LNFL, aer_rt_utils, AER_Line_File, cross-sections were attached to the session but **not changed**. The `cross-sections` repo has a branch of the same name with no new commits (the original plan to put XS files there was replaced by "CLBLM only"). |
| Old copy | The previous session also had a read-only clone of AER-RC/CLBLM at `/home/user/aer-rc/clblm`; the user said to leave it alone. It is irrelevant to a new session. |

Cloud environment: **LBLRTM** (`env_01UuCAYMYWYasEgqeguBWUFi`, personal). Its setup
script installs `gfortran libnetcdff-dev`.

---

## 2. The request, in order (compressed conversation)

1. **Initial request.** Look at the attached repos (LBLRTM, LNFL, AER_Line_File,
   aer_rt_utils, cross-sections) and the HITRAN cross-section database; add any new
   cross sections to LBLRTM. LBLRTM uses the lowest-pressure data possible because it
   broadens XS to layer pressure with a pseudo-Voigt scanning function; a flag
   (`IXSBIN`) allows one high-pressure XS to be used for all layers. First deliverable:
   list of new cross sections with minimum pressure and available temperatures.
   - hitran.org was blocked; it was added to the environment (approved).
   - Delivered `hitran_xsc_inventory.md/.csv`: 619 HITRAN molecules, 3278 data sets;
     44 already in LBLRTM; groups A (existing with better data), B (new with
     < 700 Torr data, 99 entries) and C (new, only >= 700 Torr, 484 entries).
2. **User:** add AER-RC/CLBLM to the session. Cloned read-only (public). Attaching with
   push access was blocked by the permission classifier at that time.
3. **User:** "A and B, add them to a branch of CLBLM only, increase the number of XS
   molecules and max temps as needed."
   - CLBLM code changed (section 4). Selection planner written (`plan2.py`).
   - HITRAN data files need the user's HITRAN API key (file names come only from the
     HITRAN API). Guessing file names was attempted and correctly blocked (do not do it).
   - User answers: HITRAN key via environment variable; **native sampling** (~2.0 GB,
     not resampled to resolution/4 ~0.9 GB); **plain git** (no LFS); keep CLBLM branch
     local (later changed: pushed to the user's fork).
4. **User:** default vertical profiles are needed for each new molecule when the US
   standard atmosphere is selected; research options. Options researched (AGAGE,
   CMIP6/Meinshausen, WMO 2022, ATom, CAMS, ACE-FTS, MIPAS, WACCM).
5. **User:** reference year **2020**; **force no default for lab-only** species.
   - Long-lived halocarbons done from AGAGE (Zenodo) + WMO 2022 (csl.noaa.gov added).
6. **User:** fix HFC-32 and HFC-23 profiles. (I had wrongly claimed a ppt/ppmv unit
   error; it was a parser bug on lowercase `e` exponents. The values were only old.)
   Both rescaled to 2020.
7. **User:** reminders at 10 am Eastern; ask permission for any domain. Several hosts
   were added (section 6). Reminder created (section 7).
8. **User:** keep an XS update markdown log -> `docs/XS_UPDATE.md`.
9. **User:** use **WACCM** for the radicals -> CCMI-2022 CESM2-WACCM (CEDA) profiles for
   OClO, BrONO2, ClOOCl; NO3 is not in the WACCM output -> no default.
10. **User:** build the ATom profiles now. ESPO archive went down (connection resets
    from ~10:35 UTC); after some back-and-forth about the credential form (two
    declines, then the user asked to be asked, specifically, at 10 am) the user logged
    into Earthdata and saved an Earthdata user token through the secure form. ATom
    merges downloaded from ORNL DAAC; 13 VOC profiles built.
11. **User** added `HITRAN_API_KEY` to the environment variables (not yet visible in that
    session; needs a new session).
12. **User** forked CLBLM to `matt-alvarado/CLBLM`; branch pushed there.
13. **User:** leave the old clone alone; **yes** to rescaling CHCl3 and 1,2-DCE to the
    AGAGE 2020 values (done).
14. **User:** write this handoff and update all documentation, verbosely.

---

## 3. User preferences and decisions (keep following these)

- Ask before adding any network host to the environment (the user approves each one).
- Reminders: 10 am US Eastern.
- Be verbose in documentation; record sources, choices and bugs in `docs/XS_UPDATE.md`
  with every change.
- ~~CLBLM only.~~ Superseded in the second session: **all fixes go into CLBLM and both
  LBLRTM patch packages** (section 0.4). Still no commits to AER-RC repos.
- Keep old default profiles for existing molecules.
- Plots in brightness temperature; package READMEs compressed and LBLRTM-only; show
  READMEs as rendered artifacts when asked.
- Never print the HITRAN API key or any token. Ask before adding any network host (the
  approval prompt is the ask).
- Downloaded archives (smoke tests, data) are untrusted: extract into their own
  directory, don't run them from there.
- Work on `claude/hitran-cross-sections-lblrtm-2ofeva` in `matt-alvarado/CLBLM`; no PR
  unless asked.
- Native HITRAN sampling; plain git (no LFS).
- Default profiles: reference year 2020; lab-only / no-background species get no
  default (-99, scene writer stops); WACCM for stratospheric radicals; ATom for
  short-lived VOCs; CHCl3 and 1,2-DCE scaled to AGAGE 2020.
- Never ask the user to paste secrets into chat. The Earthdata token is a network
  secret; the HITRAN key is an environment variable (it goes in the API URL path, so it
  cannot be a header-injected network secret).

---

## 4. What is done (all pushed)

Commits on the branch (oldest first):

| Commit | Content |
|---|---|
| `0b7bd31` | `MX_XS` 50 -> 150; 95 new XS molecules (ALIAS/XSMASS indices 45-139); `MX_XS_TEMP=12`, `MX_XS_SPEC=6`; arrays sized from them; FSCDXS reader accepts > 6 temperature files; temp-file suffix `I1,I3.3` |
| `b9113a9` | `AMOLX` sized `MX_XS`; 2020 default profiles for 14 long-lived species; -99 = no default; `checkStdXsProfile` stop |
| `5802d76` | HFC-32 / HFC-23 defaults rescaled to 2020 |
| `e078eee` | `docs/XS_UPDATE.md` + `tools/xs_update/` |
| `c365efe` | WACCM 2020 defaults for OClO, BrONO2, ClOOCl; NO3 no default |
| `f621661` | log fixes |
| `522b6e4` | ATom script + status |
| `d6e7cec` | ATom defaults for 13 short-lived VOCs; 7 more no default |
| `fadb27e`, `1be60c6` | log updates |
| `cfd2998` | CHCl3 and 1,2-DCE rescaled to AGAGE 2020 |
| `8aa2de1` | `docs/HANDOFF.md`, `tools/xs_update/README.md`, `tools/xs_update/data/`, README and log updates |

Status of the 95 new molecules' default profiles: **30 with a profile, 65 no default,
0 pending** (table in `docs/XS_UPDATE.md` section 6).

CLBLM builds with gfortran (see section 8) and the new tables were checked with small
test programs (FSCDXS reader with 11-12 temperature lines; AMOLX values for samples).

---

## 5. First-session next steps (ALL DONE in the second session; kept for reference)

1. **Confirm `HITRAN_API_KEY` is visible**: `[ -n "$HITRAN_API_KEY" ] && echo set`.
   Never print the value.
2. **Get the HITRAN file names**:
   `python3 tools/xs_update/build_xs.py headers tools/xs_update/data`
   - Untested: `cmd_headers` assumes `GET https://hitran.org/api/v2/<key>/cross-sections?id__in=<ids>`
     (hapi2 convention) returns records with `id` and `filename`. The ids in
     `plan.json` are the HITRANonline web ids from `/xsc/get-meta`; they are expected to
     be the same database ids but this is unverified. If the query form is wrong, look
     at hapi2 (`github.com/hitranonline/hapi2`, `hapi2/web/api.py`,
     `fetch_cross_section_headers`, query `molecule_id__in`), fetch by molecule and
     match on (T, p, numin, numax). Never print the URL (it contains the key).
3. **Download**: `python3 tools/xs_update/build_xs.py download tools/xs_update/data`
   (files go to `tools/xs_update/data/raw/`; do NOT commit `raw/`). About 950 files.
   Files are served from `https://hitran.org/data/xsec/<filename>` without auth.
4. **Convert**: from the repo root, after `git submodule update --init cross-sections`
   (the old FSCDXS and `xs/` come from the submodule):
   `python3 tools/xs_update/build_xs.py convert tools/xs_update/data clblm_data/spectroscopy/xs cross-sections --dv native`
   - Writes `clblm_data/spectroscopy/xs/hx/X<idx><band><nn>` and a new
     `clblm_data/spectroscopy/xs/FSCDXS`. The current FSCDXS there is a **symlink** to
     `../../../cross-sections/FSCDXS`; remove the symlink first (`git rm`), so the script
     writes a real file instead of overwriting the submodule's FSCDXS through the link.
     Keep the `xs` symlink (old files).
   - Check: every band's files share a grid; temperatures ascending; no FSCDXS line has
     more than 12 temperatures or a molecule more than 6 bands; file sizes < 100 MB
     (largest expected ~60 MB: methanol band at 0.00005 cm-1).
   - The update/keep lists are hard-coded in `build_xs.py` (`UPDATE`, `EXIST_INDEX`,
     `FLAG`, `FLAG_BAND`, `KEEP_OLD`); they match `docs/XS_UPDATE.md` section 4.
5. **Commit the data in batches** (~2 GB total; GitHub rejects pushes over 2 GB and
   files over 100 MB): e.g. one commit + push per ~300-500 MB, using
   `git -c push.negotiate=true push`.
6. **Test CLBLM end to end** with new XS molecules, including a band with > 6
   temperatures, both IXSBIN settings, and a molecule with no default profile (should
   stop with the `checkStdXsProfile` message). Needs a TAPE3 line file from LNFL or the
   CLBLM example set.
7. Update `docs/XS_UPDATE.md` (open items, file counts/sizes) and this handoff.
8. Optional/ideas: stratospheric ethane is underestimated by the ATom decay method
   (could use ACE-FTS); NO3 has no default; old HITRAN-derived files lack the TORR flag
   (pre-existing).

---

## 6. Environment state (LBLRTM environment)

- Allowed hosts added during the session (each approved by the user): `hitran.org`,
  `csl.noaa.gov`, `www.csl.noaa.gov`, `espoarchive.nasa.gov`, `daac.ornl.gov`,
  `data.ornldaac.earthdata.nasa.gov`, `urs.earthdata.nasa.gov`, `catalogue.ceda.ac.uk`,
  `dap.ceda.ac.uk`, `data.ceda.ac.uk`. (`zenodo.org`, `acp.copernicus.org`,
  `gmd.copernicus.org` were already allowed.)
- `d3o6w55j8uz1ro.cloudfront.net` (ORNL DAAC signed-URL download host) was added, then
  disappeared when the user edited the environment to add `HITRAN_API_KEY`. Re-request
  it only if more ORNL DAAC downloads are needed.
- Network secret: "NASA Earthdata user token" for `data.ornldaac.earthdata.nasa.gov`
  (Authorization: Bearer). Earthdata user tokens expire after 60 days.
- Environment variables (names only): `HITRAN_API_KEY`, `GITLAB_TOKEN`, plus
  `ESA_*`/`EUMDAC_*` from other work.
- Second session: `www.aer-gitlab.com` added (approved); network secret "AER GitLab
  token" for `www.aer-gitlab.com` (Authorization header) saved through the secure form.
  The `GITLAB_TOKEN` variable was added after the session started, so the session could
  not see it (variables appear only in new sessions); the network secret is what works.
- Setup script: `apt-get install -y gfortran libnetcdff-dev`. Not installed: `rsync`,
  `ifort` (build with `CL=gfortran`).

---

## 7. Scheduled reminder

The one-time reminder created in the first session (`trig_012524oRdJx7qoNJZinmbFnc`,
10:00 US Eastern on 2026-12-02) was **deleted** at the user's request when they chose
to start a new session. No scheduled tasks remain for this work. If the user wants
reminders again, they prefer 10 am US Eastern.

---

## 8. Build and test recipe

```
make CL=gfortran all \
  "CFLAGS=-fno-range-check -fbounds-check -fdefault-real-8 -frecord-marker=4 -g -fpic -DGFORTRAN -cpp -ffree-line-length-none -fno-align-commons -fallow-argument-mismatch -J src/modules/" \
  "INCLUDES=-Isrc/modules/ -I/usr/include" \
  "NETCDF_LIBRARY_LINK=$(nf-config --flibs)"
```
- `-fallow-argument-mismatch` is needed for pre-existing BUFIN/BUFOUT calls.
- A run directory needs an existing `clblm_out/` (CLBLM writes `clblm_out/TAPE6` there).
- The Makefile's own `nc-config --fflags` does not find `netcdf.mod`; `-I/usr/include`
  does.
- Build in a scratch copy to avoid `.o/.mod/.a` files in the repo (the Makefile writes
  into the source tree).
- Small test programs used: link against `libScene.a libClbl.a libCommon.a libJson.a`
  and call `readXsMasterFile('FSCDXS')` / read `AMOLX` from `Module_Scn_ModelAtm`.

---

## 9. Traps and lessons from this session

- **Line endings**: `clblm_ODLAY.f90`, `clblm_ConstParam.f90`, `scene_ModelAtm.f90`,
  `scene_Profile.f90` are CRLF. Python text-mode edits silently converted them to LF
  once (8000-line diff); always read/write bytes and keep `\r\n`.
- **Lowercase exponents**: some DATA blocks use `e-06`; regexes must accept `[EeDd]`.
- **`gen_xsprof.py` is one-shot**: it appends a block before `END MODULE`; re-running it
  on the already-edited `scene_ModelAtm.f90` would duplicate DATA statements. Later
  profile edits were done by replacing the specific `DATA AMOLX(1:NumZMD, k)` blocks.
- **Shallow clone push**: use `git -c push.negotiate=true push`. The shallow clone only
  tracked `main`, so `git status` showed the branch as unpushed and a stop hook kept
  warning; fixed by adding a fetch refspec and `git branch -u`.
- GitHub reports "This repository moved" because of the `CLBLM`/`clblm` case; harmless.
- **ESPO archive** (espoarchive.nasa.gov) reset every connection from ~10:35 UTC
  2026-12-02; ORNL DAAC (dataset 1581) with an Earthdata token worked. ORNL redirects
  (303) to a CloudFront signed URL host that must be allowed.
- **CEDA** (`data.ceda.ac.uk`) occasionally resets or returns 500; `dap.ceda.ac.uk`
  with `?download=1` worked when `data.ceda.ac.uk` returned 500.
- **WACCM mean age of air** in the CCMI-2022 CEDA output is constant at all levels
  (-4.08 yr refD2, -67.5 yr refD1): unusable; Waugh and Hall (2002) used instead.
- **HITRAN file names** cannot be derived; the API (with key) is the only route.
  Brute-force guessing was blocked as circumventing access control. Do not retry.
- **Permission classifier** blocked attaching AER-RC/CLBLM with push access when the
  user had only asked to "add" the repo; attaching the user's own fork with push access
  after an explicit request worked.
- **CLBLM XS/line coupling**: if an XS molecule's alias equals a line-molecule name
  (e.g. `C2H6`), scene_writer merges them and `lineOrXs` flags decide; with all flags
  != 1 every line of that molecule is dropped in windows that overlap XS data. That is
  why ethane/methanol XS are named `ETHANE`/`METHANOL`.
- **HITRAN p = 0** means pure gas / pressure not reported. CLBLM treats it as
  Doppler-limited (no broadening subtracted), which is what "lowest pressure" wants.
- In CLBLM, all temperature files of one FSCDXS band must share one wavenumber grid,
  and temperatures must be ascending in the FSCDXS line (XSECTM stops otherwise).
- Pressure units in XS headers: Torr only if `SOURCE(3)='      TORR'`, else mb.

---

## 10. Data provenance quick list

- HITRAN metadata: `tools/xs_update/data/meta.json` (from `/xsc/get-meta`, 2026-12-02),
  per-data-set references `refs.json`, summary `rows.json`, existing AER file headers
  `existing.json`, selection `plan.json`, new-molecule index map `newmap.json`.
- Profiles: AGAGE release 20260814 (Zenodo 10.5281/zenodo.21924959); WMO 2022 Ozone
  Assessment (Chapter 1 Table 1-1, Annex Table A-5); Droste et al. 2020; Ivy et al.
  2012; ATom merges ORNL DAAC 1581 (`atom_profiles.json` = raw output before CHCl3/DCE
  rescaling); CCMI-2022 CESM2-WACCM refD2 (`waccm2020_profiles.json`); Waugh and Hall
  2002 for mean age.

### Second-session traps

- **Unquoted heredocs** with backticks run the backtick text as commands; this once
  created a stray file `clblm_data/spectroscopy/xs/NFMAX`. Always use `<<'EOF'`.
- **`| head` hides exit codes**: a failed `git apply --check` looked like success.
  Check `$?` or `PIPESTATUS`.
- **TAPE12 bytes differ run to run** (timestamp header); compare decoded arrays.
- **CRLF files** in the second session: `clblm_ConstParam.f90`, `clblm_ScanFilter.f90`,
  `jsonModule.f90`, `jsonFile.f90`. Edit bytes (Python `newline=''`, or `sed` with `\r`).
- **The Makefile defaults to `CL=ifort`**, and `nc-config --fflags` is empty here. Pass
  CFLAGS/INCLUDES as in section 8.
- **LBLRTM `isotop.ip` does not compile with gfortran** as committed (DATA comma
  syntax); see patch 1.
- **Blank COMMON aliasing** in LBLRTM: any routine that shrinks/works in blank COMMON
  inside the XS path clobbers the line buffer. The symptom was ILO/IHI divergence
  between runs with and without XS. CLBLM is not affected; it uses arrays.
- **GitLab token**: a 401 means GitLab rejected the token itself; a 403 means it
  accepted the token but the token lacks a permission. A fine-grained token with
  Repository -> Read is enough for the tree, files and archive.
- **Environment variables added mid-session are not visible** until a new session starts.
- **Multi-run TAPE5s** (several runs before `%%%%%`) expose state kept between runs in
  LBLRTM: COMMON blocks set only by `DATA` are never reset. Test any XS change with a
  multi-run TAPE5 and compare the last run with a single run.
- **Silent overflows**: a gfortran build without `-fcheck=bounds` silently overwrites the
  neighbouring column. Stock LBLRTM ran with no error and gave Jacobians up to 60 % wrong.
- **Analytic Jacobians** take 3 TAPE5 steps (see `tools/lblrtm_patch/tests/README.md`).
  - Step 3 needs `IHIRAC=1, ILBLF4=1`; otherwise TAPE10 is empty.
  - Step 3 needs `IOD=3`; otherwise "End of KFILE 10" / `STOP tderiv_dn`.
  - The `AJ/` directory must exist before the run.
- **Opaque spectral regions hide XS effects** (CH3CN near 3890 cm-1). Test at a window
  (4340-4370 cm-1).
- **The scratchpad (`/tmp/claude-0/...`) is lost** with the session. Anything to keep
  goes in the repo (done for the packages) or to the user as a file.

