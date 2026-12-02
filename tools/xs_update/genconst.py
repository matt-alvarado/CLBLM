import json,re,sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from molmass import mass
d=sys.argv[1]; fn=sys.argv[2]; outmap=sys.argv[3]
plan=json.load(open(d+'/plan.json'))
names=json.load(open(sys.argv[4]))
NDEF0=44
MX_XS=150
s=open(fn).read()
# existing alias lists: trim to first 44 entries
lines=s.split('\n')
# collect existing alias names to check clashes
exist=set(re.findall(r"'\s*([^' ]+)\s*'", s[s.index('DATA (ALIAS(1,I)'):s.index('!XSMASS IS MASS')]))
lnames={'H2O','CO2','O3','N2O','CO','CH4','O2','NO','SO2','NO2','NH3','HNO3','OH','HF','HCL','HBR','HI','CLO','OCS','H2CO','HOCL','N2','HCN','CH3CL','H2O2','C2H2','C2H6','PH3','COF2','SF6','H2S','HCOOH','HO2','O','CLONO2','NO+','HOBR','C2H4','CH3OH','CH3BR','CH3CN','CF4','C4H2','HC3N','H2','CS','SO3'}
new=[]
for mid,p in plan.items():
    if mid not in names: continue
    a1,a2=names[mid]
    for a in (a1,a2):
        if a and (a in exist or a.upper() in lnames): raise SystemExit('clash '+a)
    m,_=mass(p['formula'].replace('m-','').replace('o-','').replace('p-',''))
    new.append((mid,a1,a2,m,p['name']))
N=NDEF0+len(new)
assert N<=MX_XS
# 1) MX_XS and new params
s=s.replace("integer, parameter :: MXMOL=47, MXTRAC=41, MX_XS=50, MAX_ISO=20, MXISOTPL=10 !MXSPC=5,",
"""integer, parameter :: MXMOL=47, MXTRAC=41, MX_XS=%d, MAX_ISO=20, MXISOTPL=10 !MXSPC=5,
   ! MX_XS_TEMP IS THE MAXIMUM NUMBER OF TEMPERATURE FILES PER CROSS-SECTION SPECTRAL REGION
   ! MX_XS_SPEC IS THE MAXIMUM NUMBER OF SPECTRAL REGIONS PER CROSS-SECTION MOLECULE
   ! NXS_DEF    IS THE NUMBER OF CROSS-SECTION MOLECULES DEFINED IN THE ALIAS TABLE BELOW
   integer, parameter :: MX_XS_TEMP=12, MX_XS_SPEC=6, NXS_DEF=%d"""%(MX_XS,N),1)
# 2) trim existing DATA lists from 50 to 44 entries
blk_start=s.index('   DATA (ALIAS(1,I),I=1,mx_xs)/'); blk_end=s.index('   !XSMASS IS MASS OF EACH CROSS-SECTION')
blk=s[blk_start:blk_end]
newblk=''
for k in range(1,5):
    a=blk.index('DATA (ALIAS(%d,I),I=1,mx_xs)/'%k)
    b=blk.index('/',blk.index("'",a)) if False else None
    # find the closing '/' that ends the DATA (last '/' before next DATA or end)
    nxt=blk.find('DATA (ALIAS(%d,I)'%(k+1)); nxt=len(blk) if nxt<0 else nxt
    body=blk[a:nxt]
    vals=re.findall(r"(\d+\*)?'([^']*)'",body)
    flat=[]
    for rep,v in vals:
        flat+= [v]*(int(rep[:-1]) if rep else 1)
    assert len(flat)==50,(k,len(flat))
    flat=flat[:NDEF0]
    out='   DATA (ALIAS(%d,I),I=1,%d)/                                         &\n'%(k,NDEF0)
    for i in range(0,NDEF0,4):
        chunk=', '.join("'%-10s'"%x if x.strip() else "' ZZZZZZZZ '" for x in flat[i:i+4])
        sep=' /' if i+4>=NDEF0 else ',       &'
        out+='       '+chunk+sep+'\n'
    newblk+=out
newblk+="""
   ! Cross-section molecules added from HITRAN (hitran.org/xsc), 2026-12.
   ! Each DATA statement gives ALIAS(1:4,I); unused aliases are ' ZZZZZZZZ '.
"""
for i,(mid,a1,a2,m,nm) in enumerate(new):
    I=NDEF0+1+i
    al=[a1,a2 or ' ZZZZZZZZ ',' ZZZZZZZZ ',' ZZZZZZZZ ']
    newblk+="   DATA ALIAS(:,%3d) / %s / ! %s\n"%(I,', '.join("'%-10s'"%x for x in al),nm[:50])
newblk+="""   ! Unused slots
   integer ,PARAMETER, private :: NXS_FREE4 = 4*(MX_XS-NXS_DEF)
   DATA ((ALIAS(J,I),J=1,4),I=NXS_DEF+1,MX_XS) / NXS_FREE4*' ZZZZZZZZ ' /

"""
s=s[:blk_start]+newblk+s[blk_end:]
# 3) XSMASS
a=s.index('   real ,PARAMETER :: XSMASS(MX_XS) = [&'); b=s.index(']',a)+1
old=s[a:b]
vals=[v for v in re.findall(r'[-0-9.]+',old.split('[',1)[1])]
vals=[float(v) for v in vals if v not in ('-',)]
assert len(vals)==50,len(vals)
vals=vals[:NDEF0]+[round(x[3],3) for x in new]
txt='   real ,PARAMETER :: XSMASS_DEF(NXS_DEF) = [&\n'
for i in range(0,len(vals),4):
    sep='       &' if i+4<len(vals) else ' ]'
    txt+='        '+', '.join('%10.3f'%v for v in vals[i:i+4])+(',' if i+4<len(vals) else '')+sep+'  ! %3d - %3d\n'%(i+1,min(i+4,len(vals)))
txt+='   real ,PARAMETER :: XSMASS(MX_XS) = [ XSMASS_DEF, spread(0.0, 1, MX_XS-NXS_DEF) ]'
s=s[:a]+txt+s[b:]
open(fn,'w').write(s)
json.dump({mid:dict(index=NDEF0+1+i,alias1=a1,alias2=a2,mass=m,name=nm) for i,(mid,a1,a2,m,nm) in enumerate(new)},open(outmap,'w'),indent=1)
print('defined',N)
