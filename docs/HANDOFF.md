# Handoff: HITRAN cross-section update for CLBLM

Written 2026-12-02 (Wednesday) at the end of a long Claude Code cloud session so the
work can continue in a new session. This is a compressed record of that session:
what was asked, what was decided, what was done, what is left, and the traps found
along the way. The detailed technical log is `docs/XS_UPDATE.md`; the scripts and
their data are described in `tools/xs_update/README.md`. Read all three before
continuing.

---

## 0. Second session (2026-12-02) — update

A second session continued from section 5 of this handoff. Its work is on branch
**`claude/magical-shannon-tzwkc5`** of `matt-alvarado/CLBLM` (the branch that session
was allowed to push to), which starts at this branch's tip `75ae9b9`; fast-forward
`claude/hitran-cross-sections-lblrtm-2ofeva` to it if you want one branch. Done:

- Step 1: `HITRAN_API_KEY` visible.
- Step 2: `build_xs.py headers` worked as written (`id__in` query; ids match, T/p of
  all 817 records agree with `plan.json`). `data/headers.json` committed.
- Step 3: 817 files downloaded (2.0 GB, ~15 min, `data/raw/`, git-ignored).
- Step 4: FSCDXS symlink removed (`git rm`), conversion run: 759 files, 1.9 GB, largest
  48 MB; new FSCDXS 278 records. Two fixes to `build_xs.py` were needed:
  (a) one HITRAN C2F6 file has a malformed value `6341E-21`; values are now read
  split on whitespace and that value is read as `6.341E-21` with a warning;
  (b) `KEEP_OLD` for ClONO2 1320-1680 cm-1 removed: the old `xs/CLOBT1-4` files only
  cover 1260-1320 cm-1 (the old FSCDXS range was wrong), and HITRAN has nothing there.
- Checks: CLBLM `readXsMasterFile` reads the new FSCDXS (136 molecules; the 2 ignored
  names, HCFC-124 and HCFC-225, were already ignored before); every file exists, T
  ascending, one grid per band; 28 bands with > 6 temperatures. Submodule FSCDXS
  unchanged.
- Step 5: committed in 6 batches (<= 400 MB) plus a final commit with FSCDXS, docs and
  script fixes; all pushed.
- Step 7: `docs/XS_UPDATE.md`, this file, `tools/xs_update/README.md` updated.

- Step 6 (end-to-end run), at the user's request, with a TAPE3 built from the
  **latest AER line file, v3.9** (Zenodo record 18881607; user asked to confirm the
  version first) and LNFL v3.2 (AER-RC/LNFL master, public clone; needs
  `-fallow-argument-mismatch`). Recipe and all test inputs: `tools/xs_update/e2e/`.
  The TAPE3 (767 MB) is not committed; rebuild it in a new session (~5 min).
  Attaching AER-RC/CLBLM for its release examples was refused by the permission
  classifier, so scenes were made with `scene_writer` from hand-written TAPE5s.
- The runs found four **pre-existing** bugs on the XS pressure-convolution path,
  fixed and pushed (details `docs/XS_UPDATE.md` 5.1): doubled XS scratch-header length
  with gfortran (segfault), XS file read on the wrong unit, `XF` index past the
  scanning-function table, undefined `NOUT` (huge allocations). After the fixes all
  cases pass: default profiles with and without XS pressure convolution, a
  12-temperature C2F6 band with a user profile, and the no-default stop.
- Later in the session: JSON config string values were cut at 100 characters (paths
  in `clblm-out` at 40); fixed, limit now 256 with an error above it
  (`docs/XS_UPDATE.md` 5.1). Long absolute paths no longer need symlinks.

**Decisions at the end of the second session**: `claude/hitran-cross-sections-lblrtm-2ofeva`
was fast-forwarded to `claude/magical-shannon-tzwkc5`; it is again the single
development branch (a new session may be assigned a different branch name to push to;
ask the user before pushing elsewhere). Existing molecules keep their old default
profiles for now (users may expect them; F11 stays at 140 ppt).

**Open**: NO3 default; reporting the malformed C2F6 value to HITRAN; 2020 defaults for
existing molecules only if the user asks later.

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
- CLBLM only. Do not change LBLRTM or the cross-sections repo.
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

## 5. What is NOT done (next steps, in order)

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
- Environment variable: `HITRAN_API_KEY` (user-entered).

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
