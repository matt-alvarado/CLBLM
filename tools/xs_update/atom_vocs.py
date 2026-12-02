#!/usr/bin/env python3
"""Default profiles for short-lived VOCs from the NASA ATom merged data (2016-2018).

Inputs
  ATOM_DIR/MER-WAS_DC8_ATom-[1-4].nc, MER-TOGA_DC8_ATom-[1-4].nc   ATom merges
      (ORNL DAAC dataset 1581, doi:10.3334/ORNLDAAC/1581; needs an Earthdata token)
  scene_ModelAtm.f90                               (US Standard pressure grid)
Method
  1. All four ATom deployments (one per season) are pooled -> annual.
  2. Each sample is assigned an altitude on the US Standard atmosphere from its static
     pressure, then binned on the CLBLM levels (0..12 km, 1 km spacing; bin k holds
     samples within +-0.5 km of level k; 0 km uses samples below 0.5 km).
  3. In each bin, medians are taken per 10-degree latitude band (robust to plumes), and
     the bands are averaged with cos(latitude) weights -> global mean profile.
  4. Above the highest usable bin (<= ZTOPMAX, >= MINN samples in >= MINBANDS bands) the
     mixing ratio is held constant up to a nominal global-mean tropopause (ZTROP) and then
     decays with a global-mean age of air: x(z) = x(ztop)*exp(-age(z)/tau).
  5. Below-detection-limit samples (-8888) count as 0; missing samples are dropped.
Output: JSON {name: [50 values in ppmv]} plus sample counts.
usage: atom_vocs.py ATOM_DIR scene_ModelAtm.f90 > atom_profiles.json
"""
import glob, json, re, sys
import numpy as np

ATOM, MODELATM = sys.argv[1:3]
MINN = 30
MINBANDS = 12     # latitude bands with data required for a level to be used
ZTOPMAX = 11.     # km; the 11.5-12.5 km bin is above the ATom profiling ceiling (cruise legs only)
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


def load(merge):
    """ATom merged netCDF (ORNL DAAC 1581, one file per deployment): returns a list of
    dicts with pressure (hPa), latitude and the merge's species variables (pptv).
    Flags: -8888 = below detection limit -> 0; -99999 (or other < -1000) = missing."""
    import netCDF4 as nc
    out = []
    for fn in sorted(glob.glob('%s/MER-%s_DC8_ATom-*.nc' % (ATOM, merge))):
        d = nc.Dataset(fn)
        def get(path):
            g, n = path.split('/')
            v = d[g][n]; v.set_auto_mask(False)
            x = np.array(v[:], float)
            x[np.isclose(x, -8888.)] = 0.0
            x[x < -1000] = np.nan
            return x
        rec = {'p': get('Hskping/Static_Pressure'), 'lat': get('Hskping/Latitude')}
        for g in d.groups:
            if g == merge:
                for n in d[g].variables:
                    rec[n] = get('%s/%s' % (g, n))
        out.append(rec)
    return out


def zbin(pres_hpa):
    # US Standard altitude for each pressure (log-p interpolation)
    lp = np.log(P6[::-1]); z = ALT[::-1]
    return np.interp(np.log(pres_hpa), lp, z)


ZTROP = 14.       # km; nominal global-mean tropopause (area-weighted, tropics ~16-17 km)


def meanage(ztop):
    """Global-mean age of air (years) vs altitude: 0 up to ZTROP, linear to 4.5 yr at
    30 km, 5 yr above 35 km (observed mid-latitude mean ages, Waugh and
    Hall, Rev. Geophys. 40, 1010, 2002). The CCMI-2022 CESM2-WACCM 'meanage' output
    was not usable (constant at all levels in both refD1 and refD2)."""
    return np.interp(ALT, [max(ztop, ZTROP), 30., 35., 120.], [0., 4.5, 5., 5.])


merges = {m: load(m) for m in ('WAS', 'TOGA')}
result, info = {}, {}
for name, (merge, vars_, scale, tau) in SPECIES.items():
    zs, lats, vals = [], [], []
    for rec in merges[merge]:
        cand = vars_ if vars_ else TOGA_CAND[name]
        col = [c for c in cand if c in rec]
        if not col: continue
        x = rec[col[0]] * scale
        ok = np.isfinite(x) & np.isfinite(rec['p']) & np.isfinite(rec['lat']) & (rec['p'] > 50)
        zs.append(zbin(rec['p'][ok])); lats.append(rec['lat'][ok]); vals.append(np.maximum(x[ok], 0.))
    if not vals:
        info[name] = 'no data'; continue
    z = np.concatenate(zs); la = np.concatenate(lats); v = np.concatenate(vals)
    prof = np.full(50, np.nan); counts = []
    for k in range(50):
        if ALT[k] > ZTOPMAX + 1e-6: break
        sel = np.abs(z - ALT[k]) <= 0.5 if k else z < 0.5
        if sel.sum() < MINN:
            counts.append(int(sel.sum())); continue
        num = den = 0.; nb = 0
        for b in range(-90, 90, 10):
            s2 = sel & (la >= b) & (la < b + 10)
            if s2.sum() >= 3:
                w = np.cos(np.deg2rad(b + 5)); num += w * np.median(v[s2]); den += w; nb += 1
        prof[k] = num / den if nb >= MINBANDS else np.nan
        counts.append(int(sel.sum()))
    ok = np.where(np.isfinite(prof))[0]
    ktop = ok.max()
    AGE = meanage(ALT[ktop])
    for k in range(ktop + 1, 50):
        prof[k] = prof[ktop] * np.exp(-AGE[k] * 365.25 / tau)   # = prof[ktop] up to ZTROP
    for k in range(ktop):          # fill interior gaps (log-linear)
        if not np.isfinite(prof[k]):
            prof[k] = np.interp(ALT[k], ALT[ok], prof[ok])
    unit = 1e-6   # ATom VOCs are in pptv -> ppmv
    prof[prof * unit < 1e-30] = 0.0
    result[name] = [float(x) * unit for x in prof]
    info[name] = dict(n=int(len(v)), top_km=float(ALT[ktop]), counts=counts, tau_days=tau)
json.dump(dict(profiles=result, info=info), sys.stdout, indent=1)
