import netCDF4 as nc, numpy as np, sys, glob
S=sys.argv[1]
def load(t, kind='rad'):
    f=glob.glob('%s/e2e/v2_%s/clblm_out/%s/%s*_mono_*.nc'%(S, t, t, 'rad' if kind=='rad' else 'tx-total'))[0]
    d=nc.Dataset(f); a={a:getattr(d,a) for a in d.ncattrs()}
    var=[v for v in d.variables if d.variables[v].ndim>=1 and d.variables[v].size>1000][0]
    y=np.array(d.variables[var][:]).squeeze()
    v=np.linspace(a.get('v1',700.),a.get('v2',1300.),y.size)
    return v,y,a,var
def bt(v,r):  # radiance W/(cm2 sr cm-1) -> K
    c1=1.191042e-12; c2=1.4387770
    return c2*v/np.log(1+c1*v**3/np.maximum(r,1e-30))
vR,rR,aR,var=load('R'); print('R', var, {k:aR[k] for k in list(aR)[:8]})
for t in ['A0','A1','B']:
    try: v,r,a,_=load(t)
    except Exception as e: print(t,'missing',e); continue
    _,tx,_,_=load(t,'tx')
    d=bt(v,r)-bt(vR,rR)
    print('==',t,'min dBT %.2f K at %.2f; mean dBT %.3f K'%(d.min(),v[d.argmin()],d.mean()))
    for lo,hi,lab in [(760,780,'CHCl3 773'),(795,815,'BrONO2 803'),(840,860,'F11 850'),(880,900,'ISOP 893'),(955,1010,'PFC-318'),(1060,1100,'CH2F2 1090'),(1105,1130,'C2F6 1117'),(1240,1260,'C2F6 1250')]:
        m=(v>=lo)&(v<=hi); print('   %-12s mean dBT %8.4f K  min %8.4f K'%(lab,d[m].mean(),d[m].min()))
