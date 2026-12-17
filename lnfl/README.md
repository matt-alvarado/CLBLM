# LNFL for CLBLM

LNFL converts a HITRAN-format line list into the binary `TAPE3` line file
read by CLBLM (and LBLRTM).

This directory starts from LNFL v3.2 as published in
[AER-RC/LNFL](https://github.com/AER-RC/LNFL) (commit `e79c278`) together with
the platform utility routines from `aer_rt_utils` (commit `13f3a75`). It adds
direct input of HITRANonline HDF5 exports (TAPE5 keyword `HDF5`); see
[`docs/hdf5_plan.md`](docs/hdf5_plan.md) for the design.

## Building

```bash
make HDF5=1
```

This builds `./lnfl` with gfortran and the HDF5 reader, using the `h5fc`
wrapper from the Fortran HDF5 library (Debian/Ubuntu: `libhdf5-dev`). Plain
`make` builds without HDF5; the `HDF5` keyword then stops with a message. See
the comments in `Makefile` for other compilers.

## Reading a HITRANonline HDF5 export

Export lines from HITRANonline in HDF5 format, with any output profile that
includes `par_line`, `molec_id` and `nu` (the "HDF everything" profile is
fine). Put `HDF5` in the TAPE5 record 3 options in place of `F160`, and give
the file name on the command line (or link it to `TAPE1`):

```bash
./lnfl hitran_export.hdf5
```

Each row's `par_line` goes through the 160-character parser, so the core TAPE3
values are those of the equivalent `.par` file. From the other columns LNFL
also writes:

- **Extra broadening** (the ADDFLAG/ADDDATA slots LBLRTM uses with IBRD and
  CLBLM uses with `speciesBroad`): self (`gamma_self`, `n_self`,
  `delta_self`) for molecules 1–7, broadening by H2O (`gamma_H2O`, `n_H2O`)
  and by CO2 (`gamma_CO2`, `n_CO2`, `delta_CO2`). A missing exponent or shift
  takes the line's air value. With `EXBRD` the legacy side files fill only
  what HITRAN leaves empty.
- **Line coupling** from `y_air`: Y(T) = y_air·(296/T)^n, with n =
  `n_Y_SDV_air_296` when `Y_SDV_air_296` equals `y_air`, otherwise n_air, and
  G = 0. Where the file has an AER coupling table (`lm_flag`, `lm_air_*`,
  `lm_self_*`, written by `tools/par2hdf.py`), that table is written
  instead, Y and G exactly. LNFL's built-in coupling table (`cpl`) is not
  used with `HDF5`. `NOCPL` still removes all coupling.

A 160-character text TAPE1 (`F160`) can now also carry line coupling: the
same Y,G records as in 100-character files follow the line (see `F160` in
`docs/lnfl_instructions`).

To make or edit such files, see [`docs/hdf_tools.md`](docs/hdf_tools.md):
`tools/par2hdf.py` converts a text line file (including the AER line file
with its coupling records), `tools/hdf_subset.py` selects molecules,
isotopologues and a wavenumber range, and `tools/hdf_merge.py` merges new
parameters into a file by quantum numbers.

Molecules above HITRAN ID 47 are skipped. TAPE6 lists which optional columns
the file had, how many slots came from HITRAN or side files, and how many
lines were coupled.

## Running

See `docs/lnfl_instructions` for the `TAPE5` format and file assignments, and
the "Instructions and Tips for Running LNFL" section of the top-level
`README.md`.

## Layout

| Path | Contents |
|---|---|
| `src/lnfl.f` | LNFL source |
| `src/lnfl_hdf.f90` | HDF5 reader (`make HDF5=1`) |
| `src/lnfl_hdf_stub.f90` | stand-in used when building without HDF5 |
| `src/util_*.f90` | platform utility routines (from `aer_rt_utils`) |
| `tools/run_lnfl.py` | run LNFL on a test case and hash TAPE3 |
| `tools/tape3_diff.py` | compare two TAPE3 files field by field |
| `tools/check_hdf_tape3.py` | check an HDF5-made TAPE3 against the HDF5 file (h5py) |
| `tools/par2hdf.py` | convert a 100/160-character line file (e.g. the AER line file) to HDF5 |
| `tools/hdf_subset.py` | subset an HDF5 line file by molecule, isotopologue, wavenumber |
| `tools/hdf_merge.py` | merge new line parameters into an HDF5 line file |
| `tools/hitran_hdf.py` | shared code for the three scripts above |
| `tools/extract_par.py` | write the `par_line` records of an HDF5 export as a `.par` file |
| `docs/` | LNFL instructions, release notes, HDF5 design plan |
| `data/spd_dep_param` | speed-dependence parameter file shipped with LNFL |

LNFL is distributed under the AER license in `LICENSE.md`.
