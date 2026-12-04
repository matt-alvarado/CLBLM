import os, sys, subprocess, time
from concurrent.futures import ProcessPoolExecutor
S=os.environ['LBLTEST']  # scratch root, see README.md
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lbl
B=S+'/b6b/bin'; XS=S+'/xsrepo'
T3={'v':S+'/lnfl/run_full/TAPE3','i':S+'/lnfl/run_iso/TAPE3'}
ABSCO=S+'/lbl/data/absco-ref_wv-mt-ckd.nc'
def tape5(v1,v2,mol):
    L=['$ 6-band test %s'%mol, lbl.rec12(1 if mol else 0), '%10.3f%10.3f'%(v1,v2),
       '%10.3f%10.3f%10.3f%10.3f%10.3f%10.3f%10.3f'%(0.,1.,0.,0.,0.,0.,0.),
       '%5d%5d%5d%5d%5d%5d%5d'%(6,2,0,0,0,7,0), '%10.3f%10.3f%10.3f'%(0.,100.,0.), '']
    if mol=='CH3CN':   # user profile, 150 ppt constant, km levels
        L += ['%5d%5d%5d'%(1,0,0), '%-10s'%'CH3CN', '%5d%5d %-50s'%(2,0,'CH3CN 150 ppt'),
              '%10.3f     A'%0., '%10.3E'%1.5e-4, '%10.3f     A'%100., '%10.3E'%1.5e-4]
    elif mol=='ETHANOL':
        L += ['%5d%5d%5d'%(1,1,0), '%-10s'%'ETHANOL']
    L.append('%%%%%'); return '\n'.join(L)+'\n'
def _run(j):
    name,exe,v1,v2,mol=j; d=S+'/b6t/runs/'+name; os.makedirs(d)
    for src,dst in [(B+'/'+exe,'lblrtm'),(T3[exe[0]],'TAPE3'),(XS+'/FSCDXS','FSCDXS'),(XS+'/xs','xs'),(ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(src,os.path.join(d,dst))
    open(d+'/TAPE5','w').write(tape5(v1,v2,mol)); t=time.time()
    p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True); open(d+'/stdout','w').write(p.stdout+p.stderr)
    return name,p.returncode,round(time.time()-t),(p.stdout+p.stderr).strip()[-80:].replace('\n',' | ')
