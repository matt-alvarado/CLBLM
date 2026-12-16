"""Shared code for the HITRAN HDF5 line-file tools (par2hdf, hdf_subset,
hdf_merge).

The files use the HITRANonline HDF5 layout that LNFL's HDF5 keyword reads:
one compound dataset, /lbl, one row per transition, sorted by wavenumber,
with a 160-character `par_line` and structured columns named as in
HITRANonline (molec_id, local_iso_id, nu, sw, gamma_air, ...). Missing
floating-point values are NaN; missing integers are 0.

Requires numpy and h5py.
"""
import os
import re

import h5py
import numpy as np

DATASET = 'lbl'

# ---------------------------------------------------------------------------
# HITRAN 160-character record (par_line): 0-based [start, end) columns
# ---------------------------------------------------------------------------
PAR_SPANS = {
    'molec_id':   (0, 2),
    'local_iso_id': (2, 3),
    'nu':         (3, 15),
    'sw':         (15, 25),
    'a':          (25, 35),
    'gamma_air':  (35, 40),
    'gamma_self': (40, 45),
    'elower':     (45, 55),
    'n_air':      (55, 59),
    'delta_air':  (59, 67),
    'gp':         (146, 153),
    'gpp':        (153, 160),
}
QUANTA_SPAN = (67, 127)          # global upper/lower, local upper/lower
GLOBAL_U, GLOBAL_L = (67, 82), (82, 97)
LOCAL_U, LOCAL_L = (97, 112), (112, 127)
# parameters with HITRAN error and reference codes, in par_line order
ERR_PARAMS = ['nu', 'sw', 'gamma_air', 'gamma_self', 'n_air', 'delta_air']
ERR_COL0 = 127                   # 6I1 error codes, columns 128-133
REF_COL0 = 133                   # 6I2 reference codes, columns 134-145
LM_FLAG_COL = 145                # line-mixing flag, column 146

ISO_CHARS = {'0': 10, 'A': 11, 'B': 12}

# Columns written for every converted line (core values come from par_line)
CORE_FLOAT = ['nu', 'sw', 'a', 'gamma_air', 'gamma_self', 'elower',
              'n_air', 'delta_air', 'gp', 'gpp']

# Parameter groups accepted by hdf_merge --params
PARAM_GROUPS = {
    'core': ['nu', 'sw', 'a', 'gamma_air', 'gamma_self', 'elower',
             'n_air', 'delta_air'],
    'broadening': ['gamma_air', 'n_air', 'delta_air', 'gamma_self', 'n_self',
                   'delta_self', 'gamma_H2O', 'n_H2O', 'gamma_CO2', 'n_CO2',
                   'delta_CO2'],
    'coupling': ['y_air', 'Y_SDV_air_296', 'n_Y_SDV_air_296', 'y_self',
                 'Y_SDV_self_296', 'n_Y_SDV_self_296'],
}


def missing_value(dt):
    """Fill value for a missing entry of numpy dtype dt."""
    if dt.kind == 'f':
        return np.nan
    if dt.kind in 'iu':
        return 0
    if dt.kind == 'S':
        return b''
    raise ValueError('unsupported dtype %s' % dt)


def empty_rows(dtype, n):
    """n rows of structured dtype with every field set to its missing value."""
    out = np.zeros(n, dtype=dtype)
    for name in dtype.names:
        dt = dtype[name]
        out[name] = missing_value(dt)
    return out


# ---------------------------------------------------------------------------
# Vectorised fixed-column parsing
# ---------------------------------------------------------------------------
def to_matrix(recs, width=160):
    """Array of byte strings -> uint8 matrix (n, width), blank padded."""
    recs = np.asarray(recs, dtype='S%d' % width)
    m = np.frombuffer(recs.tobytes(), dtype=np.uint8).reshape(len(recs), width)
    m = m.copy()
    m[m == 0] = ord(' ')
    return m


def col_bytes(mat, a, b):
    """Columns [a, b) of each row as an array of S(b-a) byte strings."""
    return np.ascontiguousarray(mat[:, a:b]).view('S%d' % (b - a)).ravel()


def col_float(mat, a, b):
    """Fortran-style real field -> float64; blank -> NaN."""
    s = np.char.strip(col_bytes(mat, a, b))
    s = np.char.replace(s, b'D', b'E')
    s = np.char.replace(s, b'd', b'E')
    s = np.where(s == b'', b'nan', s)
    return s.astype(np.float64)


def col_int(mat, a, b, blank=0):
    """Fortran-style integer field -> int64; blank -> `blank`."""
    s = np.char.strip(col_bytes(mat, a, b))
    out = np.full(len(s), blank, dtype=np.int64)
    ok = s != b''
    if ok.any():
        out[ok] = s[ok].astype(np.int64)
    return out


def iso_number(chars):
    """HITRAN isotopologue character ('1'..'9', '0'=10, 'A'=11, 'B'=12)."""
    out = np.zeros(len(chars), dtype=np.int64)
    for i, c in enumerate(chars):
        c = c.decode() if isinstance(c, bytes) else c
        if c in ISO_CHARS:
            out[i] = ISO_CHARS[c]
        elif c.strip().isdigit():
            out[i] = int(c)
    return out


def par_columns(mat):
    """Structured values from a matrix of 160-character records."""
    cols = {
        'molec_id': col_int(mat, 0, 2),
        'local_iso_id': iso_number(col_bytes(mat, 2, 3)),
    }
    for name in CORE_FLOAT:
        cols[name] = col_float(mat, *PAR_SPANS[name])
    for k, p in enumerate(ERR_PARAMS):
        cols[p + '-err'] = col_int(mat, ERR_COL0 + k, ERR_COL0 + k + 1)
        cols[p + '-ref'] = col_int(mat, REF_COL0 + 2 * k, REF_COL0 + 2 * k + 2)
    return cols


# ---------------------------------------------------------------------------
# LNFL quantum-number tables (read from lnfl.f, the single source of truth)
# ---------------------------------------------------------------------------
DEFAULT_LNFL_SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   '..', 'src', 'lnfl.f')

# Per rotational class: (cup index, 15-char local field index) pairs giving
# LNFL's 9-character local quanta (formats 950-956 in RDFIL1_f160).
_LOCAL_MAP_UPPER = {
    0: [(i, i) for i in range(9)],
    1: [(0, 1), (1, 2), (2, 4), (3, 5), (4, 7), (5, 8), (6, 12), (7, 13), (8, 14)],
    2: [(k, 10 + k) for k in range(5)],
    3: [(0, 3), (1, 4), (2, 5), (3, 6), (5, 8), (6, 9), (7, 13), (8, 14)],
    4: [(0, 1), (1, 2), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (8, 10)],
    5: [(k, 10 + k) for k in range(5)],
    6: [(k, 10 + k) for k in range(5)],
}
_LOCAL_MAP_LOWER = {
    0: [(i, i) for i in range(9)],
    1: _LOCAL_MAP_UPPER[1],
    2: [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9)],
    3: _LOCAL_MAP_UPPER[3],
    4: _LOCAL_MAP_UPPER[4],
    5: [(0, 1), (1, 3), (2, 4), (3, 5), (4, 7), (5, 8), (6, 12), (7, 13), (8, 14)],
    # b_62 is CHARACTER*3 read with A4 and written with A4 (format 956/966)
    6: [(3, 3), (5, 6), (6, 7), (7, 8), (8, 9)],
}


# a Fortran character constant: '...' or "..." with doubled quotes inside
_FSTR = r"'((?:[^']|'')*)'|\"((?:[^\"]|\"\")*)\""


class LnflTables:
    """Vibrational-label and rotational-class tables from lnfl.f."""

    def __init__(self, path=None):
        path = path or DEFAULT_LNFL_SOURCE
        src = open(path).read()
        self.nclass_v = self._ints_after(src, r'data \(nclass_v\(m\),m=1,nmol\)')
        self.nclass_r = self._ints_after(src, r'data \(nclass_r\(m\),m=1,nmol\)')
        nlvl = self._ints_after(src, r'data \(n_lvl_v\(j\),j=1,10\)')
        self.h_vib = {}
        for m in re.finditer(r"data \( *h_vib\((\d+),lvl\),lvl=1, *(\d+) *\) */", src):
            cl, n = int(m.group(1)), int(m.group(2))
            body = src[m.end():]
            labels = []
            for line in body.splitlines():
                if line[:1] in 'cC*!':
                    continue
                text = line[6:]
                toks = re.findall(_FSTR, text)
                labels += [x.replace("''", "'") if x else
                           y.replace('""', '"') for x, y in toks]
                # the list ends at a '/' outside the quoted labels
                if '/' in re.sub(_FSTR, '', text):
                    break
            if len(labels) != n or n != nlvl[cl - 1]:
                raise RuntimeError('vibrational table %d: read %d labels, '
                                   'expected %d' % (cl, len(labels), n))
            self.h_vib[cl] = labels
        self.vib_index = {cl: {} for cl in self.h_vib}
        for cl, labels in self.h_vib.items():
            for i, lab in enumerate(labels, 1):
                # LNFL takes the last matching entry
                self.vib_index[cl][lab] = i

    @staticmethod
    def _ints_after(src, pattern):
        m = re.search(pattern, src, re.I)
        if not m:
            raise RuntimeError('pattern not found in lnfl.f: ' + pattern)
        vals = []
        for line in src[m.end():].splitlines():
            if line[:1] in 'cC*!':
                continue
            text = line[6:] if len(line) > 6 else ''
            vals += [int(v) for v in re.findall(r'-?\d+', text.split('/')[0])]
            if '/' in text:
                break
        return vals

    def vib_label(self, mol, index):
        """15-character global label for LNFL vibrational index, or None."""
        if not 1 <= mol <= len(self.nclass_v):
            return None
        labels = self.h_vib.get(self.nclass_v[mol - 1], [])
        if 1 <= index <= len(labels):
            return labels[index - 1]
        return None

    def rot_class(self, mol):
        if 1 <= mol <= len(self.nclass_r):
            return self.nclass_r[mol - 1]
        return 0

    # local quanta: 15-character HITRAN field <-> LNFL 9-character form
    def local_to_lnfl(self, mol, field, upper):
        mp = (_LOCAL_MAP_UPPER if upper else _LOCAL_MAP_LOWER)[self.rot_class(mol)]
        out = [' '] * 9
        for c, f in mp:
            out[c] = field[f]
        return ''.join(out)

    def lnfl_to_local(self, mol, short, upper):
        mp = (_LOCAL_MAP_UPPER if upper else _LOCAL_MAP_LOWER)[self.rot_class(mol)]
        out = [' '] * 15
        short = short.ljust(9)
        for c, f in mp:
            out[f] = short[c]
        return ''.join(out)


# ---------------------------------------------------------------------------
# Matching keys
# ---------------------------------------------------------------------------
def _norm(b):
    return b' '.join(b.split())


def quanta_keys(par, mode='full', tables=None):
    """Matching key for each par_line (bytes S160 array).

    full : molecule, isotopologue and the four HITRAN quanta fields, each with
           runs of blanks collapsed (blank-insensitive, order-sensitive).
    lnfl : molecule, isotopologue, global labels, and the local quanta reduced
           to LNFL's 9-character form (what LNFL's MRG2 matching compares).
           Use this when one file came from a 100-character line file.
    """
    keys = []
    for p in par:
        p = bytes(p).ljust(160)
        head = p[0:3]
        gu, gl = p[GLOBAL_U[0]:GLOBAL_U[1]], p[GLOBAL_L[0]:GLOBAL_L[1]]
        lu, ll = p[LOCAL_U[0]:LOCAL_U[1]], p[LOCAL_L[0]:LOCAL_L[1]]
        if mode == 'lnfl':
            mol = int(head[0:2] or 0)
            lu = tables.local_to_lnfl(mol, lu.decode('latin-1'), True).encode('latin-1')
            ll = tables.local_to_lnfl(mol, ll.decode('latin-1'), False).encode('latin-1')
        keys.append(b'|'.join([head, _norm(gu), _norm(gl), _norm(lu), _norm(ll)]))
    return keys


# ---------------------------------------------------------------------------
# HDF5 reading and writing
# ---------------------------------------------------------------------------
class Writer:
    """Append rows to /lbl of a new HDF5 file."""

    def __init__(self, path, dtype, chunk=1024, gzip=4, attrs=None):
        self.f = h5py.File(path, 'w')
        self.d = self.f.create_dataset(DATASET, shape=(0,), maxshape=(None,),
                                       dtype=dtype, chunks=(chunk,),
                                       compression='gzip', compression_opts=gzip,
                                       shuffle=True)
        for k, v in (attrs or {}).items():
            self.d.attrs[k] = v
        self.n = 0
        self.last_nu = -np.inf
        self.unsorted = 0

    def append(self, rows):
        if len(rows) == 0:
            return
        nu = rows['nu']
        self.unsorted += int((np.diff(nu) < 0).sum()) + int(nu[0] < self.last_nu)
        self.last_nu = nu[-1]
        self.d.resize((self.n + len(rows),))
        self.d[self.n:self.n + len(rows)] = rows
        self.n += len(rows)

    def close(self):
        self.f.close()


def open_lbl(path):
    f = h5py.File(path, 'r')
    if DATASET not in f:
        raise SystemExit('%s: no /%s dataset' % (path, DATASET))
    return f, f[DATASET]


def blocks(dset, start=0, stop=None, size=200000):
    stop = dset.shape[0] if stop is None else stop
    for i0 in range(start, stop, size):
        i1 = min(i0 + size, stop)
        yield i0, dset[i0:i1]


def first_row_ge(dset, value):
    """First row whose nu >= value (nu sorted)."""
    lo, hi = 0, dset.shape[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if dset[mid]['nu'] < value:
            lo = mid + 1
        else:
            hi = mid
    return lo


def convert_rows(rows, dtype):
    """Copy structured rows into dtype; fields missing from rows -> missing."""
    out = empty_rows(dtype, len(rows))
    for name in dtype.names:
        if name in rows.dtype.names:
            out[name] = rows[name]
    return out
