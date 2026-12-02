"""Add ETHANOL to the user cross-section profile (record 3.7/3.8) of an LBLRTM TAPE5.
Ethanol = the package default (ATom) profile, mapped from altitude to each level's
pressure with the US Standard troposphere (z = 44.3308*(1-(p/1013.25)**0.190263) km);
zero above 7 km, constant below the surface value."""
import re, sys, numpy as np
ALT=np.arange(0,8.0)   # km
PPMV=np.array([1.817e-05,4.177e-05,3.743e-05,6.750e-06,2.759e-06,7.430e-07,1.413e-07,0.0])
def etoh_at(p_mb):
    z=44.3308*(1-(p_mb/1013.25)**0.190263)
    if z>=7.0: return 0.0
    return float(np.interp(max(z,0.0),ALT,PPMV))
def add(src,dst):
    L=open(src).read().split('\n')
    # names line: first line after the count record that contains CCL4 and F11
    k=[i for i,l in enumerate(L) if 'CCL4' in l and 'F11' in l]
    assert len(k)==1,(src,k); k=k[0]
    m=re.fullmatch(r'\s*(\d+)\s+0\s+([01])\s*',L[k-1]); assert m,(src,L[k-1])
    n=int(m.group(1)); ixsbin=int(m.group(2)); assert n<7
    L[k-1]='%5d%5d%5d'%(n+1,0,ixsbin)
    L[k]=L[k].rstrip().ljust(10*n)[:10*n]+'%-10s'%'ETHANOL'
    flds=[L[k][j*10:j*10+10].strip() for j in range(n+1)]; assert all(flds) and flds[-1]=='ETHANOL',flds
    m=re.fullmatch(r'\s*(\d+)\s+(\d)(.*)',L[k+1]); assert m and m.group(2)=='1',(src,L[k+1])   # IZORP=1: pressure levels
    layx=int(m.group(1)); i=k+2; vals=[]
    for lev in range(layx):
        pl=L[i]; p=float(pl[0:10]); assert re.fullmatch(r'\s*[A]*\s*',pl[15:15+n]+' '),(src,pl)
        L[i]=pl[:15].ljust(15)+pl[15:15+n].ljust(n).replace(' ','A')+'A'
        q=etoh_at(p); vals.append((p,q))
        dl=L[i+1].rstrip(); assert len(dl)<=10*n+1,(src,dl)
        L[i+1]=dl.ljust(10*n)+'%10.3E'%q
        i+=2
    open(dst,'w').write('\n'.join(L))
    return n,layx,vals
if __name__=='__main__':
    n,layx,v=add(sys.argv[1],sys.argv[2])
    nz=[x for x in v if x[1]>0]
    print('%s: %d XS molecules -> %d, %d levels, ethanol nonzero on %d levels (%.1f-%.1f mb), max %.1f ppt'%(sys.argv[1],n,n+1,layx,len(nz),nz[-1][0],nz[0][0],1e6*max(q for _,q in v)))
