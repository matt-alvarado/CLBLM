# HDF5 line-file tools

Three scripts in `lnfl/tools/` make and edit line files in the HITRANonline
HDF5 layout that LNFL reads with the `HDF5` keyword:

| Script | Does |
|---|---|
| `par2hdf.py` | converts a 100- or 160-character HITRAN-format file, including the AER line file with its line-coupling records, to HDF5 |
| `hdf_subset.py` | keeps only some molecules, isotopologues and a wavenumber range |
| `hdf_merge.py` | replaces lines of a base file with matching lines (same quantum numbers) from a second file |

They need Python 3 with `numpy` and `h5py`, and share `hitran_hdf.py`. Each
has `--help`.

## File layout

One compound dataset, `/lbl`, one row per transition, sorted by `nu`:

- `par_line`: the 160-character HITRAN record. LNFL takes the core line
  parameters from it.
- Structured columns, named as in HITRANonline: `molec_id`, `local_iso_id`,
  `nu`, `sw`, `a`, `gamma_air`, `gamma_self`, `elower`, `n_air`, `delta_air`,
  `gp`, `gpp`, the `-err`/`-ref` codes, and broadening and coupling columns.
- Missing floating-point values are NaN; missing integers are 0.

HITRANonline exports already have this layout. The scripts write gzip-compressed
datasets in 1024-row chunks.

## par2hdf.py: text line file to HDF5

```bash
python3 par2hdf.py aer_v_3.8.1 aer_v_3.8.1.hdf5
```

- **Format:** 100- or 160-character, detected from the first data record
  (`--format` overrides). Header records (`>` or `%`) are skipped.
- **Coupled lines:** a line flagged `-1` or `-3` in columns 99–100 is followed
  by one record of Y and G at 200, 250, 296 and 340 K; a line flagged `-5` by
  two (foreign, then self). This is the layout LNFL reads.
- **100-character lines** become 160-character `par_line` records, using the
  tables in `src/lnfl.f`:
  - The vibrational indices become HITRAN global labels.
  - The 9-character local quanta become the 15-character fields LNFL's F160
    parser reads back to the same 9 characters.
  - The error/reference codes go to columns 128–134.
  - An index with no label (e.g. 0) is written as `LNFLv<index>` and counted.
  - Columns 26–35 are copied unchanged. Old 100-character files may hold a
    transition moment there, so the `a` column is left empty for them.
- **Coupling:** the table is stored as given, in `lm_flag`, `lm_air_Y_200` …
  `lm_air_G_340` and `lm_self_*`. LNFL writes these records to TAPE3 exactly
  (Y and G), so a converted AER file gives the same TAPE3 as the text file.
  For other tools, the converter also fills:
  - `y_air` and `Y_SDV_air_296` with Y(296);
  - `n_Y_SDV_air_296` with a power-law fit to Y(T). It is left empty when Y
    changes sign.

  It prints how many lines have non-zero G and how well the fit does. On the
  AER records in LNFL's built-in table, the fit misses Y(T) by up to 45%. That
  is why LNFL uses the table itself.
- `-3` lines (the special O₂ zero-frequency band) keep only the table.

## hdf_subset.py: select molecules, isotopologues, wavenumbers

```bash
python3 hdf_subset.py hitran.hdf5 co2_main.hdf5 --mol 1 --iso 2:1 --numin 500 --numax 800
```

- `--mol 1,2,7` keeps all isotopologues of these molecules.
- `--iso 2:1,2` keeps isotopologues 1 and 2 of molecule 2. Repeat it for other
  molecules; a molecule named only in `--iso` is included.
- `--numin`/`--numax` keep an inclusive wavenumber range, found by binary
  search. `--unsorted` scans every row instead.
- Every column is kept.

## hdf_merge.py: merge new parameters into a base file

```bash
# take everything from the new file, and add its lines that are new
python3 hdf_merge.py base.hdf5 new.hdf5 out.hdf5

# take only the air-broadening parameters, for lines already in the base
python3 hdf_merge.py base.hdf5 new.hdf5 out.hdf5 \
        --params gamma_air,n_air,delta_air --only-existing
```

**Matching.** A line of the new file matches a base line with the same
molecule, isotopologue and quanta: the four 15-character fields of `par_line`,
columns 68–127, compared with runs of blanks collapsed. The wavenumbers must
also be within `--tol` (1.0 cm⁻¹ by default, as in LNFL's `MRG2`). Lines that
share quanta are paired by nearest wavenumber.

`--match lnfl` compares the local quanta in LNFL's reduced 9-character form,
as `MRG2` does. It is a fallback for converted 100-character files, which hold
only that form. For H₂O and CO₂, plain matching of a converted file against
HITRAN2024 already pairs every line except the HITRAN2024 placeholder state,
which has no LNFL index.

**What is replaced.**
- **Default (`--params all`):** every column of the new file replaces the base
  value, `par_line` included. Columns the new file lacks keep the base values.
- **`--params`:** a list of column names or groups (`core`, `broadening`,
  `coupling`). Each parameter brings its `-err`/`-ref` columns. For parameters
  stored in `par_line` (`nu`, `sw`, `a`, `gamma_air`, `gamma_self`, `elower`,
  `n_air`, `delta_air`, `gp`, `gpp`), the `par_line` field and its codes are
  replaced too, because LNFL reads those values from `par_line`.
- **`--skip-missing`:** keeps a base value where the new value is missing.

**Lines not in the base.** By default they are added, with all their columns.
`--only-existing` drops them.

**Coupling.** If a line takes `y_air` (or another coupling column) but not the
`lm_*` table, its `lm_*` columns are cleared, so LNFL uses the merged values
rather than the old table.

**Output.** The columns are the base file's, plus the new file's columns that
are used. Rows are written in wavenumber order. `--report FILE` lists every
pair and every unmatched line. The base file must be sorted by `nu`. The new
file is read into memory; the base file is processed in blocks.

## Checks done

- **par2hdf.** An F100 file written by LNFL (TAPE7 from the H₂O+CO₂ HITRAN2024
  export, 14,157 coupled lines) gives, after conversion, the same TAPE3 core
  fields as LNFL reading the text. TAPE7 main records match through column 98,
  so the rebuilt quanta and vibrational indices round-trip.
- **AER coupling tables.** The 443 records of LNFL's built-in table (G ≠ 0,
  sign changes, the `-3` O₂ band) give a TAPE3 identical to the text file's,
  apart from the old ADDFLAG marker.
- **Tables.** The vibrational and rotational tables read by `hitran_hdf.py`
  equal those compiled from `lnfl.f`.
- **hdf_subset.** Four selections equal a direct h5py filter.
- **hdf_merge.** Tested with a synthetic merge file: changed `gamma_air` and
  codes, extra and missing columns, shifted ν, and five new lines.
  - `--params gamma_air` changes only `gamma_air`, its codes and `par_line`
    columns 36–40, 130 and 138–139.
  - `all` makes merged lines equal the new file. Columns the new file lacks
    keep the base values.
  - Output does not depend on block size.
  - Merging `y_air` clears the `lm_*` table on those lines only.
  - LNFL reads every output, and `check_hdf_tape3.py` passes on them.
