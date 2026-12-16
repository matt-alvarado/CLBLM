#!/usr/bin/env python3
"""Convert a 100- or 160-character HITRAN-format line file, including the AER
line file with its line-coupling records, to a HITRANonline-style HDF5 file
that LNFL reads with the HDF5 keyword.

Usage:
  par2hdf.py INPUT OUTPUT.hdf5 [--format auto|f100|f160]
             [--lnfl-source PATH] [--block N] [--gzip L]

Input records
  Header records starting with '>' or '%' and blank records are skipped.
  A line whose flag (columns 99-100) is -1 or -3 is followed by one coupling
  record, and one flagged -5 by two (foreign, then self). This is the layout
  LNFL reads:
      (2X, 4(E13.6, E11.4), I2) = Y, G at 200, 250, 296 and 340 K, flag

100-character lines (the format LNFL reads without F160) are rebuilt as
160-character par_line records, using LNFL's own tables (read from lnfl.f):
  - the vibrational indices (columns 68-73) become the 15-character global
    labels. An index LNFL has no label for is written as 'LNFLv<index>',
    right-justified, and counted.
  - the 9-character local quanta become 15-character fields in the layout
    LNFL's F160 parser expects for the molecule's class. LNFL reads them back
    to the same 9 characters.
  - columns 92-98 (error/reference codes) go to columns 128-134.
  Columns 26-35 are copied unchanged. In old 100-character files they may
  hold a transition moment rather than the Einstein A, so the structured
  column `a` is left empty (NaN) for 100-character input.

Coupling (flag -1 or -5) is written to the columns LNFL reads:
  y_air = Y(296), Y_SDV_air_296 = Y(296), and n_Y_SDV_air_296 = n from a
  least-squares fit of Y(T) = Y(296)*(296/T)**n to the four temperatures.
  When the Y values change sign, n is left NaN (LNFL then uses n_air).
  For -5 lines the self record goes to y_self, Y_SDV_self_296 and
  n_Y_SDV_self_296, which LNFL does not read.
  G cannot be represented this way, and a Y(T) that is not a power law is
  only approximated. The original table is kept in lm_air_Y_200 ...
  lm_air_G_340 and lm_self_* (with lm_flag = 1, 3 or 5), so nothing is lost.
  -3 lines (the special O2 zero-frequency band) keep only the lm_* columns.
  y_air stays empty for them, so LNFL does not couple them.
The fit statistics are printed at the end.
"""
import argparse
import re
import sys

import numpy as np

import hitran_hdf as hh

TEMPS = (200., 250., 296., 340.)
LM_COLS = ['lm_%s_%s_%d' % (kind, v, t) for kind in ('air', 'self')
           for t in (200, 250, 296, 340) for v in ('Y', 'G')]

DTYPE = np.dtype(
    [('par_line', 'S160'), ('molec_id', '<i2'), ('local_iso_id', '<i2')]
    + [(n, '<f8') for n in hh.CORE_FLOAT]
    + [(p + s, '<i2') for s in ('-err', '-ref') for p in hh.ERR_PARAMS]
    + [(n, '<f8') for n in ('y_air', 'Y_SDV_air_296', 'n_Y_SDV_air_296',
                            'y_self', 'Y_SDV_self_296', 'n_Y_SDV_self_296')]
    + [('lm_flag', '<i2')]
    + [(n, '<f8') for n in LM_COLS])

_E = r'[ -]?\d?\.\d+[EeDd][+-]\d\d'
CPL_RE = re.compile(r'^..(\s*' + _E + r'){8}\s*-?\d')


def is_coupling(rec):
    return len(rec) > 3 and rec[2] in ' -' and CPL_RE.match(rec) is not None


def read_coupling(rec):
    rec = rec.ljust(100)
    vals = []
    for a, b in ((2, 15), (15, 26), (26, 39), (39, 50),
                 (50, 63), (63, 74), (74, 87), (87, 98)):
        vals.append(float(rec[a:b].replace('D', 'E')))
    return vals            # Y200 G200 Y250 G250 Y296 G296 Y340 G340


def records(path):
    """Yield (main_record, [coupling records]) from a text line file."""
    stats = {'header': 0, 'orphan_cpl': 0, 'missing_cpl': 0}
    pending = None
    need = 0
    with open(path, encoding='latin-1') as f:
        for raw in f:
            rec = raw.rstrip('\r\n')
            if rec.strip() == '':
                continue
            if rec[0] in '>%':
                stats['header'] += 1
                continue
            if is_coupling(rec):
                if pending is not None and need > 0:
                    pending[1].append(rec)
                    need -= 1
                else:
                    stats['orphan_cpl'] += 1
                continue
            if pending is not None:
                if need > 0:
                    stats['missing_cpl'] += 1
                yield pending
            flag = rec.ljust(100)[98:100].strip()
            need = {'-1': 1, '-3': 1, '-5': 2}.get(flag, 0)
            pending = (rec, [])
    if pending is not None:
        if need > 0:
            stats['missing_cpl'] += 1
        yield pending
    records.stats = stats


def detect_format(path):
    with open(path, encoding='latin-1') as f:
        for raw in f:
            rec = raw.rstrip('\r\n')
            if rec.strip() == '' or rec[0] in '>%' or is_coupling(rec):
                continue
            return 'f160' if len(rec[100:].strip()) > 0 else 'f100'
    raise SystemExit('no line records found in ' + path)


class Converter:
    def __init__(self, fmt, tables):
        self.fmt = fmt
        self.t = tables
        self.n_novib = 0
        self.fit = {'cpl': 0, 'g_nonzero': 0, 'n_nan': 0, 'misfit': [],
                    'flag3': 0, 'self': 0}

    def par_line(self, rec):
        rec = rec.ljust(160 if self.fmt == 'f160' else 100)
        if self.fmt == 'f160':
            par = rec[:160]
            # LNFL's coupled-line flag sits in columns 99-100
            if par[98:100] in ('-1', '-3', '-5'):
                par = par[:98] + '  ' + par[100:]
            return par
        mol = int(rec[0:2]) if rec[0:2].strip() else 0
        labels = []
        for a in (67, 70):
            txt = rec[a:a + 3].strip()
            iv = int(txt) if txt.lstrip('-').isdigit() else 0
            lab = self.t.vib_label(mol, iv)
            if lab is None:
                self.n_novib += 1
                lab = ('LNFLv%d' % iv).rjust(15)
            labels.append(lab)
        lu = self.t.lnfl_to_local(mol, rec[73:82], True)
        ll = self.t.lnfl_to_local(mol, rec[82:91], False)
        # HITRAN writes the intensity with an E exponent
        rec = rec[:15] + rec[15:25].replace('D', 'E') + rec[25:]
        par = (rec[0:67] + labels[0] + labels[1] + lu + ll + rec[91:98]).ljust(160)
        return par

    def coupling(self, flag, cpl, row):
        if not cpl:
            return
        row['lm_flag'] = abs(int(flag))
        air = read_coupling(cpl[0])
        for k, v in enumerate(air):
            row[LM_COLS[k]] = v
        if len(cpl) > 1:
            self.fit['self'] += 1
            slf = read_coupling(cpl[1])
            for k, v in enumerate(slf):
                row[LM_COLS[8 + k]] = v
        if flag == '-3':
            self.fit['flag3'] += 1
            return
        self.fit['cpl'] += 1
        self._fit(air, row, 'y_air', 'Y_SDV_air_296', 'n_Y_SDV_air_296')
        if len(cpl) > 1:
            self._fit(slf, row, 'y_self', 'Y_SDV_self_296', 'n_Y_SDV_self_296',
                      count=False)

    def _fit(self, v, row, cy, cys, cn, count=True):
        y = np.array(v[0::2])
        g = np.array(v[1::2])
        y296 = y[2]
        row[cy] = y296
        row[cys] = y296
        if count and np.any(g != 0):
            self.fit['g_nonzero'] += 1
        if y296 == 0:
            return
        r = np.delete(y, 2) / y296
        x = np.log(296. / np.delete(np.array(TEMPS), 2))
        if np.all(r > 0):
            n = float(np.sum(np.log(r) * x) / np.sum(x * x))
            row[cn] = n
            if count:
                yfit = y296 * (296. / np.array(TEMPS)) ** n
                self.fit['misfit'].append(np.max(np.abs(yfit - y)) /
                                          np.max(np.abs(y)))
        elif count:
            self.fit['n_nan'] += 1

    def block(self, items):
        pars = [self.par_line(rec) for rec, _ in items]
        mat = hh.to_matrix([p.encode('latin-1') for p in pars])
        cols = hh.par_columns(mat)
        rows = hh.empty_rows(DTYPE, len(items))
        rows['par_line'] = hh.col_bytes(mat, 0, 160)
        for k, v in cols.items():
            rows[k] = v
        if self.fmt == 'f100':
            rows['a'] = np.nan
        for i, (rec, cpl) in enumerate(items):
            if cpl:
                self.coupling(rec.ljust(100)[98:100].strip(), cpl, rows[i])
        return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('input')
    ap.add_argument('output')
    ap.add_argument('--format', choices=['auto', 'f100', 'f160'], default='auto')
    ap.add_argument('--lnfl-source', default=None,
                    help='lnfl.f to take the quantum-number tables from '
                         '(default: ../src/lnfl.f next to this script)')
    ap.add_argument('--block', type=int, default=200000,
                    help='lines converted per block (default 200000)')
    ap.add_argument('--gzip', type=int, default=4)
    a = ap.parse_args()

    fmt = detect_format(a.input) if a.format == 'auto' else a.format
    conv = Converter(fmt, hh.LnflTables(a.lnfl_source))
    w = hh.Writer(a.output, DTYPE, gzip=a.gzip,
                  attrs={'source_file': a.input, 'source_format': fmt,
                         'created_by': 'lnfl/tools/par2hdf.py',
                         'coupling': 'y_air=Y(296); n_Y_SDV_air_296 fitted; '
                                     'original Y,G in lm_* columns'})
    items = []
    for item in records(a.input):
        items.append(item)
        if len(items) >= a.block:
            w.append(conv.block(items))
            items = []
    if items:
        w.append(conv.block(items))
    n, unsorted = w.n, w.unsorted
    w.close()

    if unsorted:
        print('input not sorted by wavenumber (%d inversions): sorting output'
              % unsorted)
        import h5py
        with h5py.File(a.output, 'r+') as f:
            d = f[hh.DATASET]
            data = d[:]
            d[:] = data[np.argsort(data['nu'], kind='stable')]

    st = records.stats
    fit = conv.fit
    print('%s: %d lines (%s format) -> %s' % (a.input, n, fmt, a.output))
    print('  header records skipped        : %d' % st['header'])
    if fmt == 'f100':
        print('  vibrational indices without an LNFL label: %d' % conv.n_novib)
    print('  coupled lines (-1/-5)         : %d (of which -5 with self: %d)'
          % (fit['cpl'], fit['self']))
    if fit['cpl']:
        mf = np.array(fit['misfit']) if fit['misfit'] else np.zeros(1)
        print('    with non-zero G (dropped for LNFL; kept in lm_*): %d'
              % fit['g_nonzero'])
        print('    Y changes sign, n_Y left NaN (LNFL uses n_air): %d'
              % fit['n_nan'])
        print('    power-law fit, max |Y_fit-Y|/max|Y|: median %.2e, '
              '95%% %.2e, max %.2e' % (np.median(mf), np.percentile(mf, 95),
                                       mf.max()))
    if fit['flag3']:
        print('  -3 lines (O2 band; lm_* only, not coupled by LNFL): %d'
              % fit['flag3'])
    if st['missing_cpl'] or st['orphan_cpl']:
        print('  WARNING: %d flagged lines lacked coupling records, %d coupling '
              'records had no flagged line (ignored)'
              % (st['missing_cpl'], st['orphan_cpl']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
