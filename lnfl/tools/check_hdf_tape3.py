#!/usr/bin/env python3
"""Check an LNFL TAPE3 made with the HDF5 keyword against the HDF5 file.

Usage: check_hdf_tape3.py FILE.hdf5 TAPE3 VMIN VMAX MOLECULES [--nocpl]

Recomputes, independently of LNFL and with h5py/numpy, what each TAPE3
entry should hold from the HITRAN columns:
  - extra-broadening slots (ADDFLAG/ADDDATA) per the HDF5 mapping rules
  - line-coupling records: Y(T) = y_air*(296/T)**nY at 200/250/296/340 K,
    nY = n_Y_SDV_air_296 if Y_SDV_air_296 == y_air else n_air, G = 0
and reports every mismatch. Assumes no strength rejection and no TAPE2
merge, so TAPE3 holds the selected rows in file order.
"""
import os, sys
import numpy as np
import h5py

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tape3_diff import lines  # noqa: E402

h5, t3, vmin, vmax, mols = sys.argv[1:6]
nocpl = '--nocpl' in sys.argv
vmin, vmax = float(vmin), float(vmax)
mols = [int(m) for m in mols.split(',')]

d = h5py.File(h5, 'r')['lbl']
names = d.dtype.names


def col(n):
    return d[n].astype(float) if n in names else np.full(d.shape, np.nan)


mol = d['molec_id'][:].astype(int)
par = d['par_line'][:]
nu_par = np.array([float(p[3:15]) for p in par])
sel = np.isin(mol, mols) & (nu_par >= vmin) & (nu_par <= vmax)
idx = np.nonzero(sel)[0]
g = {n: col(n)[idx] for n in ['gamma_self', 'n_self', 'delta_self', 'gamma_H2O',
                              'n_H2O', 'gamma_CO2', 'n_CO2', 'delta_CO2',
                              'y_air', 'n_Y_SDV_air_296', 'Y_SDV_air_296']}
m = mol[idx]
n_air = np.array([float(p[55:59]) for p in par[idx]])
d_air = np.array([float(p[59:67]) for p in par[idx]])

T = lines(t3)
main = T['iflg'] >= 0
print('rows selected: %d, TAPE3 main lines: %d, coupling records: %d'
      % (len(idx), main.sum(), (~main).sum()))
assert main.sum() == len(idx), 'line count mismatch'
im = np.nonzero(main)[0]
f32 = np.float32
bad = 0

# expected slots
ef = np.zeros((len(idx), 7), int)
ed = np.zeros((len(idx), 21), np.float32)
tmp = T['tmpalf'][im]
psh = T['pshift'][im]


def put(rows, k, gam, n, dl):
    ef[rows, k] = 1
    ed[rows, 3 * k] = f32(gam[rows])
    ed[rows, 3 * k + 1] = np.where(np.isnan(n[rows]), tmp[rows], f32(1.0 - n[rows]))
    ed[rows, 3 * k + 2] = np.where(np.isnan(dl[rows]), psh[rows], f32(dl[rows]))


for k in range(7):  # self slot
    r = (m == k + 1) & ~np.isnan(g['gamma_self']) & \
        (~np.isnan(g['n_self']) | ~np.isnan(g['delta_self']))
    put(r, k, g['gamma_self'], g['n_self'], g['delta_self'])
r = (m != 1) & ~np.isnan(g['gamma_H2O'])
put(r, 0, g['gamma_H2O'], g['n_H2O'], np.full(len(idx), np.nan))
r = (m != 2) & ~np.isnan(g['gamma_CO2'])
put(r, 1, g['gamma_CO2'], g['n_CO2'], g['delta_CO2'])

nf = (T['addflag'][im] != ef).any(axis=1).sum()
nd = (T['adddata'][im] != ed).any(axis=1).sum()
print('ADDFLAG mismatches: %d, ADDDATA mismatches: %d' % (nf, nd))
bad += nf + nd

# expected coupling
y = g['y_air']
cpl = ~np.isnan(y) & (y != 0) & (not nocpl)
nY = np.where(~np.isnan(g['n_Y_SDV_air_296']) & (g['Y_SDV_air_296'] == y),
              g['n_Y_SDV_air_296'], n_air)
flag = T['iflg'][im]
nfl = ((flag == 1) != cpl).sum()
print('coupled main lines: TAPE3 %d, expected %d, flag mismatches %d'
      % ((flag == 1).sum(), cpl.sum(), nfl))
bad += nfl
if nfl == 0 and cpl.any():
    ic = im[cpl] + 1                       # coupling record follows its line
    assert (T['iflg'][ic] == -1).all()
    yv = y[cpl]
    nv = nY[cpl].astype(np.float32)
    exp = {}
    for tk, t in (('vnu', 200.), ('alf', 250.), ('tmpalf', 340.)):
        exp[tk] = f32(yv) * (f32(296.) / f32(t)) ** nv
    got_y296 = T['mol'][ic].view(np.float32)
    worst = 0.
    for tk in exp:
        rel = np.abs(T[tk][ic] - exp[tk]) / np.maximum(np.abs(exp[tk]), 1e-30)
        worst = max(worst, rel.max())
    n296 = (got_y296 != f32(yv)).sum()
    gz = sum(int((T[k][ic] != 0).sum()) for k in ('str', 'epp', 'hwhms', 'pshift'))
    print('coupling records: max rel. error of Y(200/250/340) %.2e, '
          'Y(296) mismatches %d, non-zero G %d' % (worst, n296, gz))
    bad += n296 + gz + (worst > 1e-6)
    nsdv = (nY[cpl] != n_air[cpl]).sum()
    print('   of which nY from n_Y_SDV_air_296: %d, from n_air: %d'
          % (nsdv, cpl.sum() - nsdv))
print('RESULT:', 'PASS' if bad == 0 else 'FAIL')
sys.exit(0 if bad == 0 else 1)
