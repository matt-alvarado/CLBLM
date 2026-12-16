#!/usr/bin/env python3
"""Merge new line parameters into a HITRAN HDF5 line file.

Usage:
  hdf_merge.py BASE.hdf5 MERGE_IN.hdf5 OUTPUT.hdf5
               [--params LIST] [--only-existing] [--match full|lnfl]
               [--tol DNU] [--skip-missing] [--report FILE]

Each line of MERGE_IN is matched to a line of BASE with the same molecule,
isotopologue and quantum numbers (the four quanta fields of par_line,
columns 68-127). A matched BASE line takes the MERGE_IN values; the output is
BASE with those replacements, written in wavenumber order.

  --params LIST    parameters to take from MERGE_IN, comma separated
                   (default: all). Names are HDF5 column names (gamma_air,
                   n_self, y_air, ...) or groups:
                     core       nu sw a gamma_air gamma_self elower n_air
                                delta_air
                     broadening gamma_air n_air delta_air gamma_self n_self
                                delta_self gamma_H2O n_H2O gamma_CO2 n_CO2
                                delta_CO2
                     coupling   y_air Y_SDV_air_296 n_Y_SDV_air_296 y_self
                                Y_SDV_self_296 n_Y_SDV_self_296 and the
                                lm_* coupling-table columns
                   A parameter's -err and -ref columns come with it. For the
                   parameters stored in par_line (the core set, gp, gpp), the
                   par_line field and its error/reference codes are replaced
                   too, so LNFL (which reads par_line) sees the new value.
                   With 'all', every MERGE_IN column replaces BASE's,
                   par_line included; columns MERGE_IN lacks keep BASE values.
  --only-existing  drop MERGE_IN lines that match no BASE line. By default
                   they are added to the output, with every MERGE_IN column.
  --match full     (default) compare the quanta fields with runs of blanks
                   collapsed.
  --match lnfl     compare the global quanta and the local quanta reduced to
                   LNFL's 9-character form, as LNFL's MRG2 merge does. Use
                   this when one file was converted from a 100-character
                   line file (par2hdf.py), whose local quanta are rebuilt
                   from that reduced form.
  --tol DNU        a match also needs |nu_base - nu_merge| <= DNU cm-1
                   (default 1.0, as in LNFL's MRG2). When several lines share
                   quanta, they are paired by nearest wavenumber.
  --skip-missing   keep the BASE value where the MERGE_IN value is missing
                   (NaN), instead of replacing it with the missing value.
  --report FILE    write every match and every unmatched MERGE_IN line, as
                   tab-separated text.

Coupling: when a line takes y_air, Y_SDV_air_296, n_Y_SDV_air_296 or y_self
from MERGE_IN but not the lm_* table columns, its lm_* columns (an AER
coupling table from par2hdf.py, which LNFL would otherwise prefer) are
cleared, so LNFL uses the merged values.

BASE must be sorted by nu (as HITRANonline and par2hdf.py files are).
MERGE_IN is read into memory; BASE is processed in blocks.
"""
import argparse
import sys

import numpy as np

import hitran_hdf as hh

CPL_FIELDS = {'y_air', 'Y_SDV_air_296', 'n_Y_SDV_air_296',
              'y_self', 'Y_SDV_self_296', 'n_Y_SDV_self_296'}
PAR_PARAMS = [p for p in hh.PAR_SPANS if p not in ('molec_id', 'local_iso_id')]


def expand_params(text, merge_fields):
    if text.strip().lower() == 'all':
        return None
    out = []
    for name in [t.strip() for t in text.split(',') if t.strip()]:
        if name in hh.PARAM_GROUPS:
            names = list(hh.PARAM_GROUPS[name])
            if name == 'coupling':
                names += [f for f in merge_fields if f.startswith('lm_')]
            out += [n for n in names if n in merge_fields]
        elif name in merge_fields:
            out.append(name)
        else:
            raise SystemExit('parameter %s is not a column of MERGE_IN' % name)
    # error and reference codes travel with their parameter
    for p in list(out):
        for s in ('-err', '-ref'):
            if p + s in merge_fields and p + s not in out:
                out.append(p + s)
    seen = set()
    return [p for p in out if not (p in seen or seen.add(p))]


def pair(cands_b, cands_m, nu_m, tol):
    """Greedy nearest-wavenumber pairing of base and merge rows of one key."""
    pairs = []
    for b, nub in cands_b:
        for m in cands_m:
            dnu = abs(nub - nu_m[m])
            if dnu <= tol:
                pairs.append((dnu, b, m))
    pairs.sort()
    used_b, used_m, out = set(), set(), []
    for dnu, b, m in pairs:
        if b in used_b or m in used_m:
            continue
        used_b.add(b)
        used_m.add(m)
        out.append((b, m, dnu))
    return out


def patch_par(par_b, par_m, params):
    """Copy the par_line fields of params (and their codes) from par_m."""
    b = bytearray(bytes(par_b).ljust(160))
    m = bytes(par_m).ljust(160)
    for p in params:
        if p in PAR_PARAMS:
            s, e = hh.PAR_SPANS[p]
            b[s:e] = m[s:e]
        if p in hh.ERR_PARAMS:
            k = hh.ERR_PARAMS.index(p)
            b[hh.ERR_COL0 + k] = m[hh.ERR_COL0 + k]
            r = hh.REF_COL0 + 2 * k
            b[r:r + 2] = m[r:r + 2]
    return bytes(b)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('base')
    ap.add_argument('merge_in')
    ap.add_argument('output')
    ap.add_argument('--params', default='all')
    ap.add_argument('--only-existing', action='store_true')
    ap.add_argument('--match', choices=['full', 'lnfl'], default='full')
    ap.add_argument('--tol', type=float, default=1.0)
    ap.add_argument('--skip-missing', action='store_true')
    ap.add_argument('--report', default=None)
    ap.add_argument('--lnfl-source', default=None)
    ap.add_argument('--gzip', type=int, default=4)
    ap.add_argument('--block', type=int, default=200000)
    a = ap.parse_args()

    tables = hh.LnflTables(a.lnfl_source) if a.match == 'lnfl' else None
    fb, db = hh.open_lbl(a.base)
    fm, dm = hh.open_lbl(a.merge_in)
    for f, d in ((a.base, db), (a.merge_in, dm)):
        for req in ('par_line', 'nu', 'molec_id', 'local_iso_id'):
            if req not in d.dtype.names:
                raise SystemExit('%s has no %s column' % (f, req))
    M = dm[:]
    mfields = list(M.dtype.names)
    params = expand_params(a.params, mfields)
    take = mfields if params is None else params

    # output columns: BASE's, then MERGE_IN columns that will be used
    extra_src = mfields if not a.only_existing else take
    out_fields = list(db.dtype.names)
    descr = [(n, db.dtype[n]) for n in out_fields]
    for n in extra_src:
        if n not in out_fields:
            descr.append((n, M.dtype[n]))
            out_fields.append(n)
    odt = np.dtype(descr)
    lm_cols = [n for n in out_fields if n.startswith('lm_')]
    clear_lm = (bool(lm_cols) and any(p in CPL_FIELDS for p in take)
                and not any(p.startswith('lm_') for p in take))

    # keys of MERGE_IN
    mkeys = hh.quanta_keys(M['par_line'], a.match, tables)
    bykey = {}
    for i, k in enumerate(mkeys):
        bykey.setdefault(k, []).append(i)

    # pass 1: candidate BASE rows
    cand = {}
    nb = db.shape[0]
    last = -np.inf
    for i0, rows in _field_blocks(db, ['par_line', 'nu'], a.block):
        nu = rows['nu']
        if nu[0] < last or np.any(np.diff(nu) < 0):
            raise SystemExit('BASE is not sorted by nu')
        last = nu[-1]
        keys = hh.quanta_keys(rows['par_line'], a.match, tables)
        for j, k in enumerate(keys):
            if k in bykey:
                cand.setdefault(k, []).append((i0 + j, float(nu[j])))

    nu_m = M['nu']
    rep = {}                  # base row -> merge row
    matched = np.zeros(len(M), bool)
    n_shared_b = n_shared_m = 0
    report = []
    for k, cb in cand.items():
        cm = bykey[k]
        if len(cb) > 1:
            n_shared_b += len(cb)
        if len(cm) > 1:
            n_shared_m += len(cm)
        for b, m, dnu in pair(cb, cm, nu_m, a.tol):
            rep[b] = m
            matched[m] = True
            report.append(('match', b, m, dnu))
    unmatched = np.nonzero(~matched)[0]
    near_miss = sum(1 for m in unmatched if mkeys[m] in cand)

    # rows to add, in wavenumber order
    if a.only_existing:
        add = M[:0]
    else:
        add = M[unmatched]
        add = add[np.argsort(add['nu'], kind='stable')]
    add = hh.convert_rows(add, odt)

    # pass 2: write
    attrs = dict(db.attrs)
    attrs.update({'merged_from': a.merge_in, 'merge_options': ' '.join(sys.argv[4:])})
    w = hh.Writer(a.output, odt, gzip=a.gzip, attrs=attrs)
    pending = np.zeros(0, odt)
    ia = 0
    for i0, rows in hh.blocks(db, 0, nb, a.block):
        out = hh.convert_rows(rows, odt)
        for b in [r for r in range(i0, i0 + len(rows)) if r in rep]:
            j, m = b - i0, rep[b]
            mrow = M[m]
            for f in take:
                if f not in out_fields or f == 'par_line' and params is not None:
                    continue
                v = mrow[f]
                if a.skip_missing and M.dtype[f].kind == 'f' and np.isnan(v):
                    continue
                out[f][j] = v
            if params is not None:
                out['par_line'][j] = patch_par(out['par_line'][j],
                                               mrow['par_line'], take)
            if clear_lm:
                for c in lm_cols:
                    out[c][j] = hh.missing_value(odt[c])
        i1 = i0 + len(rows)
        if i1 < nb:
            nxt = float(db[i1]['nu'])
            ka = ia + int(np.searchsorted(add['nu'][ia:], nxt, side='left'))
            cutoff = nxt - a.tol
        else:
            ka, cutoff = len(add), np.inf
        allr = np.concatenate([pending, out, add[ia:ka]])
        ia = ka
        allr = allr[np.argsort(allr['nu'], kind='stable')]
        k = int(np.searchsorted(allr['nu'], cutoff, side='left'))
        w.append(allr[:k])
        pending = allr[k:]
    w.append(pending)
    nout, unsorted = w.n, w.unsorted
    w.close()

    if a.report:
        with open(a.report, 'w') as fr:
            fr.write('# status\tbase_row\tmerge_row\tnu_base\tnu_merge\tdnu\tkey\n')
            for st, b, m, dnu in sorted(report, key=lambda r: r[2]):
                fr.write('%s\t%d\t%d\t%.6f\t%.6f\t%.6f\t%s\n' % (
                    st, b, m, db[b]['nu'], nu_m[m], dnu,
                    mkeys[m].decode('latin-1')))
            for m in unmatched:
                st = 'added' if not a.only_existing else 'dropped'
                fr.write('%s\t-\t%d\t-\t%.6f\t-\t%s\n' % (
                    st, m, nu_m[m], mkeys[m].decode('latin-1')))
    fb.close()
    fm.close()

    print('BASE     %s: %d lines' % (a.base, nb))
    print('MERGE_IN %s: %d lines' % (a.merge_in, len(M)))
    print('  parameters taken      : %s' % ('all columns' if params is None
                                            else ', '.join(take)))
    print('  matching              : %s quanta, |dnu| <= %g cm-1' % (a.match, a.tol))
    print('  BASE lines replaced   : %d' % len(rep))
    print('  MERGE_IN unmatched    : %d (%s)' % (
        len(unmatched), 'dropped' if a.only_existing else 'added'))
    if near_miss:
        print('    of which same quanta as a BASE line but outside --tol or '
              'already paired: %d' % near_miss)
    if n_shared_b or n_shared_m:
        print('  lines sharing quanta (paired by nearest nu): BASE %d, '
              'MERGE_IN %d' % (n_shared_b, n_shared_m))
    if clear_lm:
        print('  lm_* coupling tables cleared on replaced lines '
              '(merged coupling values take over)')
    print('OUTPUT   %s: %d lines%s' % (a.output, nout,
          '' if not unsorted else '  WARNING: %d out-of-order rows' % unsorted))
    return 0


def _field_blocks(d, fields, size):
    n = d.shape[0]
    for i0 in range(0, n, size):
        i1 = min(i0 + size, n)
        yield i0, d.fields(fields)[i0:i1]


if __name__ == '__main__':
    sys.exit(main())
