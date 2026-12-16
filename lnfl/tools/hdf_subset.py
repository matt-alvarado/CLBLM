#!/usr/bin/env python3
"""Subset a HITRAN HDF5 line file by molecule, isotopologue and wavenumber.

Usage:
  hdf_subset.py INPUT.hdf5 OUTPUT.hdf5 [--mol LIST] [--iso SPEC ...]
                [--numin V] [--numax V] [--gzip L]

  --mol 1,2,7        keep these HITRAN molecule IDs (all isotopologues,
                     unless --iso narrows a molecule)
  --iso 2:1,2        keep isotopologues 1 and 2 (local_iso_id) of molecule 2;
                     repeat for other molecules (--iso 2:1 --iso 1:1-3).
                     A molecule named only in --iso is added to the selection.
  --numin, --numax   wavenumber range [cm-1], inclusive (column nu)

With no selection options the whole file is copied. Rows keep their order
and every column of the input. The input must be sorted by nu for the
wavenumber limits to use a binary search; otherwise use --unsorted, which
scans the whole file.
"""
import argparse
import sys

import numpy as np

import hitran_hdf as hh


def int_list(text):
    out = []
    for part in text.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-')
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('input')
    ap.add_argument('output')
    ap.add_argument('--mol', type=int_list, default=None)
    ap.add_argument('--iso', action='append', default=[],
                    help='MOL:ISO[,ISO|ISO-ISO]; may be repeated')
    ap.add_argument('--numin', type=float, default=None)
    ap.add_argument('--numax', type=float, default=None)
    ap.add_argument('--unsorted', action='store_true',
                    help='input is not sorted by nu: scan every row')
    ap.add_argument('--gzip', type=int, default=4)
    ap.add_argument('--block', type=int, default=200000)
    a = ap.parse_args()

    isos = {}
    for spec in a.iso:
        if ':' not in spec:
            ap.error('--iso needs MOL:ISO, e.g. 2:1,2')
        m, i = spec.split(':', 1)
        isos.setdefault(int(m), set()).update(int_list(i))
    mols = set(a.mol or []) | set(isos)

    f, d = hh.open_lbl(a.input)
    n = d.shape[0]
    i0, i1 = 0, n
    if not a.unsorted:
        if a.numin is not None:
            i0 = hh.first_row_ge(d, a.numin)
        if a.numax is not None:
            i1 = hh.first_row_ge(d, np.nextafter(a.numax, np.inf))

    attrs = dict(d.attrs)
    attrs['subset_of'] = a.input
    attrs['subset'] = ' '.join(sys.argv[3:])
    w = hh.Writer(a.output, d.dtype, gzip=a.gzip, attrs=attrs)
    for _, rows in hh.blocks(d, i0, i1, a.block):
        keep = np.ones(len(rows), bool)
        if a.numin is not None:
            keep &= rows['nu'] >= a.numin
        if a.numax is not None:
            keep &= rows['nu'] <= a.numax
        if mols:
            mid = rows['molec_id'].astype(int)
            keep &= np.isin(mid, list(mols))
            for m, iset in isos.items():
                sel = mid == m
                keep &= ~sel | np.isin(rows['local_iso_id'].astype(int), list(iset))
        w.append(rows[keep])
    nout = w.n
    w.close()
    f.close()
    print('%s: %d of %d rows -> %s' % (a.input, nout, n, a.output))
    return 0


if __name__ == '__main__':
    sys.exit(main())
