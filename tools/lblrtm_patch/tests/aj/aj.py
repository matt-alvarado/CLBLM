"""Analytic-Jacobian (IEMIT=3) test: step 1 OD run, step 2 Jacobian run, per binary."""
import os, sys, subprocess, shutil
S=os.environ['LBLTEST']  # scratch root, see README.md
B=S+'/b6b/bin'; XS=S+'/xsrepo'; T3={'v':S+'/lnfl/run_full/TAPE3','i':S+'/lnfl/run_iso/TAPE3'}
ABSCO=S+'/lbl/data/absco-ref_wv-mt-ckd.nc'
def r12(ihirac,ilblf4,icntnm,iemit,iatm,imrg,iod,ixsect):
    f=[ihirac,ilblf4,icntnm,0,iemit,0,0,0,0,iatm]
    return ''.join('    %1d'%i for i in f)+'   %2d'%imrg+'    %1d'%0+'    %1d'%iod+'    %1d'%ixsect
def step1(v1,v2,xs):
    L=['$ AJ step 1: layer ODs (IOD=3), uplooking US std', r12(1,1,1,0,1,1,3,1 if xs else 0),
       '%10.3f%10.3f'%(v1,v2),
       '%5d%5d%5d%5d%5d%5d%5d'%(6,2,0,0,0,7,2), '%10.3f%10.3f%10.3f'%(0.,100.,0.), '']
    if xs:
        L += ['%5d%5d%5d'%(2,0,0), '%-10s%-10s'%('CCL3F','CH3CN'), '%5d%5d %-50s'%(2,0,'F11 260 ppt, CH3CN 150 ppt'),
              '%10.3f     AA'%0., '%10.3E%10.3E'%(2.6e-4,1.5e-4), '%10.3f     AA'%100., '%10.3E%10.3E'%(2.6e-4,1.5e-4)]
    L.append('%%%%%'); return '\n'.join(L)+'\n'
def step2(v1,v2,nspcrt,ixsect):
    L=['$ AJ step 3: analytic Jacobian, downwelling', r12(1,1,1,3,0,40,3,ixsect),
       '%10.3f%10.3f'%(v1,v2), '%10.3f%10.3f'%(0.,0.), '%5d'%nspcrt, '%-55s'%'ODint_', '%%%%%']
    return '\n'.join(L)+'\n'
def step_rad(v1,v2,laytot):
    L=['$ AJ step 2: downwelling layer radiances', r12(0,0,1,1,0,40,0,0),
       '%10.3f%10.3f'%(v1,v2), '%10.3f%10.3f'%(0.,0.), '%-55s %4d'%('ODint_',laytot), '%%%%%']
    return '\n'.join(L)+'\n'
def run(name,exe,v1,v2,xs,nspcrt):
    d=S+'/b6t/aj/runs/'+name
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d+'/AJ')
    for src,dst in [(B+'/'+exe,'lblrtm'),(T3[exe[0]],'TAPE3'),(XS+'/FSCDXS','FSCDXS'),(XS+'/xs','xs'),(ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(src,os.path.join(d,dst))
    out=[]
    for k,t5 in ((1,step1(v1,v2,xs)),(2,None),(3,step2(v1,v2,nspcrt,1 if xs else 0))):
        if t5 is None: t5=step_rad(v1,v2,len([f for f in os.listdir(d) if f.startswith('ODint_')]))
        open(d+'/TAPE5','w').write(t5)
        p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True)
        open(d+'/stdout%d'%k,'w').write(p.stdout+p.stderr); shutil.copy(d+'/TAPE6',d+'/TAPE6_step%d'%k)
        out.append('step%d rc=%d %s'%(k,p.returncode,(p.stdout+p.stderr).strip()[-60:].replace('\n',' | ')))
        if p.returncode: break
    return name,out
if __name__=='__main__':
    print(run(*sys.argv[1:3],800.,900.,True,0))
