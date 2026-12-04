import os, sys, subprocess
from concurrent.futures import ProcessPoolExecutor
S=os.environ['LBLTEST']  # scratch root, see README.md
sys.path.insert(0,S+'/b6t'); import t6help as h
def run(j):
    name,exe,nrun,v1,v2=j; d=S+'/b6t/runs/'+name; os.makedirs(d)
    for src,dst in [(h.B+'/'+exe,'lblrtm'),(h.T3[exe[0]],'TAPE3'),(h.XS+'/FSCDXS','FSCDXS'),(h.XS+'/xs','xs'),(h.ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(src,os.path.join(d,dst))
    one=h.tape5(v1,v2,'CH3CN').replace('%%%%%\n','')
    open(d+'/TAPE5','w').write(one*nrun+'%%%%%\n')
    p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True); open(d+'/stdout','w').write(p.stdout+p.stderr)
    return name,p.returncode,(p.stdout+p.stderr).strip()[-70:].replace('\n',' | ')
J=[]
for x in 'vi':
    for b in ('base','new'):
        J += [(x+'_%s_multi1'%b,x+'_'+b,1,700.,1200.),(x+'_%s_multi2'%b,x+'_'+b,2,700.,1200.),(x+'_%s_multi3'%b,x+'_'+b,3,700.,1200.)]
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(run,J): print(*r,flush=True)
