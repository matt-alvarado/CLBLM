"""Run LBLRTM (US standard, IATM=1) and read TAPE12 (dbl build).
usage in python: run(name, exe, v1, v2, xs=[...], ixsbin=0, look='down')"""
import os, subprocess, struct, numpy as np, shutil
S=os.path.dirname(os.path.abspath(__file__))
TAPE3=os.path.join(S,'..','lnfl','run','TAPE3')
ABSCO=os.path.join(S,'..','lbl','data','absco-ref_wv-mt-ckd.nc')
def rec12(ixsect):
    v=[1,1,1,0,1,0,0,0,0,1]
    return ''.join('    %1d'%i for i in v)+'   '+'  '+''.join('    %1d'%i for i in (0,0,ixsect))+'0'+'   0'+' '+'   0'
def tape5(v1,v2,xs,ixsbin,look):
    L=['$ LBLRTM ethanol test %s %s'%(look,' '.join(xs)), rec12(1 if xs else 0),
       '%10.3f%10.3f'%(v1,v2)]
    L.append('%10.3f%10.3f%10.3f%10.3f%10.3f%10.3f%10.3f'%(288.2 if look=='down' else 0.,1.,0.,0.,0.,0.,0.))
    L.append('%5d%5d%5d%5d%5d%5d%5d'%(6,2,0,0,0,7,0))
    L.append('%10.3f%10.3f%10.3f'%((100.,0.,180.) if look=='down' else (0.,100.,0.)))
    L.append('')   # record 3.3A defaults
    if xs:
        L.append('%5d%5d%5d'%(len(xs),1,ixsbin))
        L.append(''.join('%-10s'%n for n in xs[:7]))
        for i in range(7,len(xs),8): L.append(''.join('%-10s'%n for n in xs[i:i+8]))
    L.append('%%%%%')
    return '\n'.join(L)+'\n'
def run(name, exe, xsdir, v1, v2, xs=(), ixsbin=0, look='down'):
    d=os.path.join(S,'runs',name)
    if os.path.exists(d): raise SystemExit('exists: '+d)
    os.makedirs(d)
    for src,dst in [(exe,'lblrtm'),(TAPE3,'TAPE3'),(os.path.join(xsdir,'FSCDXS'),'FSCDXS'),
                    (os.path.join(xsdir,'xs'),'xs'),(ABSCO,'absco-ref_wv-mt-ckd.nc')]:
        os.symlink(os.path.abspath(src),os.path.join(d,dst))
    open(os.path.join(d,'TAPE5'),'w').write(tape5(v1,v2,list(xs),ixsbin,look))
    p=subprocess.run(['./lblrtm'],cwd=d,capture_output=True,text=True)
    open(os.path.join(d,'stdout'),'w').write(p.stdout+p.stderr)
    return d, p.returncode
def records(path):
    b=open(path,'rb').read(); i=0
    while i<len(b):
        n=struct.unpack('<i',b[i:i+4])[0]; yield b[i+4:i+4+n]; i+=8+n
def read12(d):
    recs=list(records(os.path.join(d,'TAPE12')))[1:]
    v=[];r=[];t=[]; k=0
    while k<len(recs):
        h=recs[k]
        if len(h)!=32: k+=1; continue
        v1,v2,dv=struct.unpack('<3d',h[:24]); n=struct.unpack('<q',h[24:32])[0]
        if n<=0: break
        rad=np.frombuffer(recs[k+1],'<f8')[:n]; tr=np.frombuffer(recs[k+2],'<f8')[:n]
        v.append(v1+dv*np.arange(n)); r.append(rad); t.append(tr); k+=3
    return np.concatenate(v),np.concatenate(r),np.concatenate(t)
def bt(v,r): return 1.4387770*v/np.log(1+1.191042e-12*v**3/np.maximum(r,1e-30))
