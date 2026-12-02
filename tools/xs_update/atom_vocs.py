#!/usr/bin/env python3
"""Default profiles for short-lived VOCs from the NASA ATom merged data (2016-2018).

Inputs
  ATOM_DIR/MER-WAS/*.ict, ATOM_DIR/MER-TOGA/*.ict   ATom DC-8 merges (ESPO archive)
  WACCM meanage file (CCMI-2022 CESM2-WACCM refD2 AmonZ meanage, 2015-2099)
  scene_ModelAtm.f90                               (US Standard pressure grid)
Method
  1. All four ATom deployments (one per season) are pooled -> annual.
  2. Each sample is assigned an altitude on the US Standard atmosphere from its static
     pressure, then binned on the CLBLM levels (0..12 km, 1 km spacing; bin k holds
     samples within +-0.5 km of level k; 0 km uses samples below 0.5 km).
  3. In each bin, medians are taken per 10-degree latitude band (robust to plumes), and
     the bands are averaged with cos(latitude) weights -> global mean profile.
  4. Above the highest bin with >= MINN samples the mixing ratio decays with the WACCM
     2020 global-mean age of air: x(z) = x(ztop) * exp(-(age(z)-age(ztop))/tau).
  5. Values below the detection limit / missing are dropped; negative values set to 0.
Output: JSON {name: [50 values in ppmv]} plus sample counts.
usage: atom_vocs.py ATOM_DIR MEANAGE_NC scene_ModelAtm.f90 > atom_profiles.json
"""
import glob, json, re, sys
import numpy as np

ATOM, AGEFILE, MODELATM = sys.argv[1:4]
MINN = 30
# CLBLM name: (merge, variable(s) to sum, scale, lifetime in days for the decay above ATom)
SPECIES = {
    'ETHANE':    ('WAS', ['Ethane_WAS'], 1.0, 76),      # WMO 2022 Annex
    'PROPANE':   ('WAS', ['Propane_WAS'], 1.0, 15),
    'BUTANE':    ('WAS', ['nButane_WAS'], 1.0, 6.5),
    'ISOBUTANE': ('WAS', ['iButane_WAS'], 1.0, 7.0),
    'PENTANE':   ('WAS', ['nPentane_WAS'], 1.0, 4.0),
    'BENZENE':   ('WAS', ['Benzene_WAS'], 1.0, 10.0),
    'TOLUENE':   ('WAS', ['Toluene_WAS'], 1.0, 29.0),
    'O-XYLENE':  ('WAS', ['oXylene_WAS'], 1.0, 0.85),   # 1/(k_OH*1e6), k = 1.36e-11
    # m- and p-xylene are measured together; split 2:1 (m:p), see XS_UPDATE.md
    'M-XYLENE':  ('WAS', ['mpXylene_WAS'], 2.0 / 3.0, 0.5),
    'P-XYLENE':  ('WAS', ['mpXylene_WAS'], 1.0 / 3.0, 0.8),
    'DMS':       ('WAS', ['DMS_WAS'], 1.0, 1.7),
    'CHCL3':     ('WAS', ['CHCl3_WAS'], 1.0, 183),      # WMO 2022 Annex
    'DCE12':     ('WAS', ['CH2ClCH2Cl_WAS'], 1.0, 82),  # WMO 2022 Annex
    'METHANOL':  ('TOGA', None, 1.0, 12.9),             # k_OH = 9.0e-13
    'ETHANOL':   ('TOGA', None, 1.0, 4.1),              # WMO 2022 Annex
    'ACETALD':   ('TOGA', None, 1.0, 0.8),
}
TOGA_CAND = {'METHANOL': ['CH3OH_TOGA', 'Methanol_TOGA', 'MeOH_TOGA'],
             'ETHANOL': ['C2H5OH_TOGA', 'Ethanol_TOGA', 'EtOH_TOGA'],
             'ACETALD': ['CH3CHO_TOGA', 'Acetaldehyde_TOGA']}

src = open(MODELATM).read()
def block(pat):
    m = re.search(pat + r'\s*/&?(.*?)/', src, re.S)
    return np.array([float(x) for x in re.findall(r'[-+]?\d*\.\d+(?:[EeDd][-+]?\d+)?', m.group(1).replace('&', ' '))])
ALT = block(r'DATA ALT\(1:NumZMD\)'); P6 = block(r'DATA PMATM\(1:NumZMD ,6\)')


def read_ict(fn):
    L = open(fn, errors='replace').read().splitlines()
    nh = int(L[0].split(',')[0])
    names = [h.strip() for h in L[nh - 1].split(',')]
    miss = [float(x) for x in L[11].split(',')] if len(L) > 11 else []
    data = np.genfromtxt(L[nh:], delimiter=',')
    if data.ndim == 1:
        data = data[None, :]
    data[data <= -7777] = np.nan        # ICARTT missing / LOD / ULOD flags
    return names, data


def load(merge):
    rows = []; names0 = None
    for fn in sorted(glob.glob('%s/MER-%s/*.ict' % (ATOM, merge))):
        names, d = read_ict(fn)
        rows.append((names, d))
    return rows


def zbin(pres_hpa):
    # US Standard altitude for each pressure (log-p interpolation)
    lp = np.log(P6[::-1]); z = ALT[::-1]
    return np.interp(np.log(pres_hpa), lp, z)


def meanage():
    import netCDF4 as nc
    d = nc.Dataset(AGEFILE); v = d.variables['meanage']; v.set_auto_mask(False)
    x = np.ma.masked_where(np.array(v[60:72], float) > 1e10, np.array(v[60:72], float))
    lat = d.variables['lat'][:]; plev = np.array(d.variables['plev'][:]) / 100.
    W = np.ma.array(np.broadcast_to(np.cos(np.deg2rad(lat)), x.shape), mask=x.mask)
    gm = (np.ma.sum(x * W, axis=(0, 2)) / np.ma.sum(W, axis=(0, 2))).filled(np.nan)
    lp, g = np.log(plev[::-1]), gm[::-1]
    out = []
    for p in P6:
        if p >= plev.max(): out.append(gm[0])
        elif p < plev.min(): out.append(gm[-1])
        else: out.append(float(np.interp(np.log(p), lp, g)))
    return np.array(out)   # years


AGE = meanage()
merges = {m: load(m) for m in ('WAS', 'TOGA')}
result, info = {}, {}
for name, (merge, vars_, scale, tau) in SPECIES.items():
    zs, lats, vals = [], [], []
    for names, d in merges[merge]:
        cand = vars_ if vars_ else TOGA_CAND[name]
        col = [names.index(c) for c in cand if c in names]
        if not col: continue
        ip = names.index('Static_Pressure') if 'Static_Pressure' in names else names.index('Pres')
        il = names.index('Latitude') if 'Latitude' in names else names.index('G_LAT')
        x = d[:, col[0]] * scale
        ok = np.isfinite(x) & np.isfinite(d[:, ip]) & np.isfinite(d[:, il]) & (d[:, ip] > 50)
        zs.append(zbin(d[ok, ip])); lats.append(d[ok, il]); vals.append(np.maximum(x[ok], 0.))
    if not vals:
        info[name] = 'no data'; continue
    z = np.concatenate(zs); la = np.concatenate(lats); v = np.concatenate(vals)
    prof = np.full(50, np.nan); counts = []
    for k in range(50):
        if ALT[k] > 13.5: break
        sel = np.abs(z - ALT[k]) <= 0.5 if k else z < 0.5
        if sel.sum() < MINN:
            counts.append(int(sel.sum())); continue
        num = den = 0.
        for b in range(-90, 90, 10):
            s2 = sel & (la >= b) & (la < b + 10)
            if s2.sum() >= 3:
                w = np.cos(np.deg2rad(b + 5)); num += w * np.median(v[s2]); den += w
        prof[k] = num / den if den else np.nan
        counts.append(int(sel.sum()))
    ok = np.where(np.isfinite(prof))[0]
    ktop = ok.max()
    for k in range(ktop + 1, 50):
        prof[k] = prof[ktop] * np.exp(-max(AGE[k] - AGE[ktop], 0.) * 365.25 / tau)
    for k in range(ktop):          # fill interior gaps (log-linear)
        if not np.isfinite(prof[k]):
            prof[k] = np.interp(ALT[k], ALT[ok], prof[ok])
    unit = 1e-6   # ATom VOCs are in pptv -> ppmv
    result[name] = [float(x) * unit for x in prof]
    info[name] = dict(n=int(len(v)), top_km=float(ALT[ktop]), counts=counts, tau_days=tau)
json.dump(dict(profiles=result, info=info, age_years=list(map(float, AGE))), sys.stdout, indent=1)
