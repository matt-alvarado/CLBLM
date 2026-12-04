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
def run(j):
    name,exe,v1,v2,mol=j; d=S+'/b6t/runs/'+name; os.makedirs(d)
    for src,dst in [(B+'/'+exe,'lblrtm'),(T3[exe[0]],'TAPE3'),(XS+'/FSCDXS','FSCDXS'),(XS+'/xs','xs'),(ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(src,os.path.join(d,dst))
    open(d+'/TAPE5','w').write(tape5(v1,v2,mol)); t=time.time()
    p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True); open(d+'/stdout','w').write(p.stdout+p.stderr)
    return name,p.returncode,round(time.time()-t),(p.stdout+p.stderr).strip()[-80:].replace('\n',' | ')
J=[]
for x in 'vi':
    J += [(x+'_new_full_ch3cn',x+'_new',700.,3900.,'CH3CN'),(x+'_new_full_ref',x+'_new',700.,3900.,None)]
for x in 'vi':
    J += [(x+'_base_full_ch3cn',x+'_base',700.,3900.,'CH3CN')]
    for lo,hi,tag in ((3860.,3900.,'b6'),(700.,790.,'b1')):
        J += [(x+'_new_%s_ch3cn'%tag,x+'_new',lo,hi,'CH3CN'),(x+'_new_%s_ref'%tag,x+'_new',lo,hi,None)]
    for b in ('base','new'):
        J += [(x+'_%s_noxs'%b,x+'_'+b,1040.,1050.,None),(x+'_%s_etoh'%b,x+'_'+b,1040.,1100.,'ETHANOL')]
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(run,J): print(*r,flush=True)
