import os, shutil, subprocess, aj
from concurrent.futures import ProcessPoolExecutor
SRC=aj.S+'/b6t/aj/runs/v_new_xs'
def go(j):
    name,exe,n=j; d=aj.S+'/b6t/aj/runs/'+name
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d+'/AJ')
    for f in os.listdir(SRC):
        if f.startswith(('ODint_','RDDNlayer_','AJ_')): shutil.copy(SRC+'/'+f,d)
    for src,dst in [(aj.B+'/'+exe,'lblrtm'),(aj.T3[exe[0]],'TAPE3'),(aj.XS+'/FSCDXS','FSCDXS'),(aj.XS+'/xs','xs'),(aj.ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(src,os.path.join(d,dst))
    one=aj.step2(800.,900.,0,1).replace('%%%%%\n','')
    open(d+'/TAPE5','w').write(one*n+'%%%%%\n')
    p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True); open(d+'/stdout','w').write(p.stdout+p.stderr)
    msg=[l for l in (p.stdout+p.stderr).split('\n') if 'error' in l.lower() or 'STOP' in l]
    return name,p.returncode,msg[:2]
J=[('ajx%d_%s'%(n,b),'v_'+b,n) for n in (6,7) for b in ('stock','base','new')]
with ProcessPoolExecutor(3) as ex:
    for r in ex.map(go,J): print(r)
