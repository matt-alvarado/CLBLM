# LNFL for CLBLM

LNFL converts a HITRAN-format line list into the binary `TAPE3` line file
read by CLBLM (and LBLRTM).

This directory starts from LNFL v3.2 as published in
[AER-RC/LNFL](https://github.com/AER-RC/LNFL) (commit `e79c278`) together with
the platform utility routines from `aer_rt_utils` (commit `13f3a75`). Work is
under way to add direct input of HITRANonline HDF5 exports; see
[`docs/hdf5_plan.md`](docs/hdf5_plan.md).

## Building

```bash
make
```

This builds `./lnfl` with gfortran. See the comments in `Makefile` for other
compilers.

## Running

See `docs/lnfl_instructions` for the `TAPE5` format and file assignments, and
the "Instructions and Tips for Running LNFL" section of the top-level
`README.md`.

## Layout

| Path | Contents |
|---|---|
| `src/lnfl.f` | LNFL source |
| `src/util_*.f90` | platform utility routines (from `aer_rt_utils`) |
| `docs/` | LNFL instructions, release notes, HDF5 design plan |
| `data/spd_dep_param` | speed-dependence parameter file shipped with LNFL |

LNFL is distributed under the AER license in `LICENSE.md`.
