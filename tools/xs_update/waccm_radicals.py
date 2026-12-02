#!/usr/bin/env python3
"""2020 global-mean default profiles for BrONO2, Cl2O2 (ClOOCl) and OClO from
CESM2-WACCM CCMI-2022 refD2 r1i1p1f1 monthly zonal means (CEDA, OGL v3):
  https://data.ceda.ac.uk/badc/ccmi/data/post-cmip6/ccmi-2022/NCAR/CESM2-WACCM/refD2/r1i1p1f1/AmonZ/<var>/gnz/v20230407/
  <var>_AmonZ_CESM2-WACCM_refD2_r1i1p1f1_gnz_201501-209912.nc
Annual (2020) and cos(lat)-weighted mean, fill values (>1e10, below ground) masked,
log-pressure interpolation onto the CLBLM US Standard pressure grid (PMATM(:,6));
1000 hPa value used below 1000 hPa, 0 above the model top (0.03 hPa). Output in ppmv.
usage: waccm_radicals.py DIR scene_ModelAtm.f90 > profiles.json
"""
import json, re, sys
import numpy as np, netCDF4 as nc
d, fn = sys.argv[1], sys.argv[2]
src = open(fn).read()
m = re.search(r'DATA PMATM\(1:NumZMD ,6\)\s*/&?(.*?)/', src, re.S)
p6 = [float(x) for x in re.findall(r'[-+]?\d*\.\d+(?:[EeDd][-+]?\d+)?', m.group(1).replace('&', ' '))]
res = {}
for v in ['brono2', 'cl2o2', 'oclo']:
    ds = nc.Dataset('%s/%s_AmonZ_CESM2-WACCM_refD2_r1i1p1f1_gnz_201501-209912.nc' % (d, v))
    var = ds.variables[v]; var.set_auto_mask(False)
    x = np.ma.masked_where(np.array(var[60:72], float) > 1e10, np.array(var[60:72], float))  # 2020
    lat = ds.variables['lat'][:]; plev = np.array(ds.variables['plev'][:]) / 100.
    W = np.ma.array(np.broadcast_to(np.cos(np.deg2rad(lat)), x.shape), mask=x.mask)
    gm = (np.ma.sum(x * W, axis=(0, 2)) / np.ma.sum(W, axis=(0, 2))).filled(np.nan)
    lp, g = np.log(plev[::-1]), gm[::-1]
    res[v] = [gm[0] * 1e6 if p >= plev.max() else (0.0 if p < plev.min() else float(np.interp(np.log(p), lp, g)) * 1e6) for p in p6]
json.dump(res, sys.stdout, indent=1)
