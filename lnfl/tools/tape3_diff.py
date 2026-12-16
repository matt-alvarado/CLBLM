#!/usr/bin/env python3
"""Compare two LNFL TAPE3 files field by field.

Usage: tape3_diff.py TAPE3_A TAPE3_B [--show N]

Each TAPE3 block is a 5-word header record followed by a record of 250
lines: VNU (real*8), STR, ALF, EPP, MOL, HWHMS, TMPALF, PSHIFT, IFLG
(4-byte), ADDFLAG(7), ADDDATA(21), SDEP. Records are Fortran sequential
records with 4-byte little-endian length markers. The file header record
(first record) holds a run-time stamp and is skipped.

Prints, for each field, how many line entries differ, and the first N
differing lines.
"""
import struct, sys
import numpy as np

NL = 250
LINE_DT = [('vnu', '<f8', NL), ('str', '<f4', NL), ('alf', '<f4', NL),
           ('epp', '<f4', NL), ('mol', '<i4', NL), ('hwhms', '<f4', NL),
           ('tmpalf', '<f4', NL), ('pshift', '<f4', NL), ('iflg', '<i4', NL),
           ('addflag', '<i4', (NL, 7)), ('adddata', '<f4', (NL, 21)),
           ('sdep', '<f4', NL)]
LINE_BYTES = np.dtype(LINE_DT).itemsize


def records(path):
    data = open(path, 'rb').read()
    pos = 0
    while pos < len(data):
        (n,) = struct.unpack('<i', data[pos:pos + 4])
        yield data[pos + 4:pos + 4 + n]
        pos += n + 8


def lines(path):
    out = []
    for rec in records(path):
        if len(rec) == LINE_BYTES:
            out.append(np.frombuffer(rec, dtype=LINE_DT)[0])
    if not out:
        raise SystemExit('%s: no line records' % path)
    cols = {}
    for name, _, _ in LINE_DT:
        cols[name] = np.concatenate([b[name] for b in out]) if out else None
    # drop block padding (VNU = 0 and IFLG = 0)
    keep = ~((cols['vnu'] == 0) & (cols['iflg'] == 0))
    return {k: v[keep] for k, v in cols.items()}


def main():
    a, b = sys.argv[1], sys.argv[2]
    show = int(sys.argv[sys.argv.index('--show') + 1]) if '--show' in sys.argv else 5
    A, B = lines(a), lines(b)
    print('lines (incl. coupling records): %d vs %d' % (len(A['vnu']), len(B['vnu'])))
    if len(A['vnu']) != len(B['vnu']):
        print('different number of entries; field comparison not possible')
        return 1
    ndiff = 0
    for name, _, _ in LINE_DT:
        x, y = A[name], B[name]
        d = (x != y)
        if d.ndim > 1:
            d = d.any(axis=1)
        n = int(d.sum())
        ndiff += n
        print('%-8s %8d differ' % (name, n))
        for i in np.nonzero(d)[0][:show]:
            print('    line %6d  vnu %.6f  mol %d  iflg %d' %
                  (i, A['vnu'][i], A['mol'][i], A['iflg'][i]))
            print('        A:', x[i])
            print('        B:', y[i])
    return 0 if ndiff == 0 else 2


if __name__ == '__main__':
    sys.exit(main())
