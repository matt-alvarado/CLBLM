import re
AW={'C':12.011,'H':1.008,'O':15.999,'N':14.007,'F':18.998,'Cl':35.45,'Br':79.904,'S':32.06,'I':126.904}
def mass(formula):
    f=re.sub(r'\((E|Z|cis|trans)\)$','',formula.strip())
    f=re.sub(r'\(\d,\d\)$','',f)
    f=f.replace('=','').replace('≡','').replace('–','').replace('-','').replace(':','')
    def parse(s,i=0):
        tot={}
        while i<len(s):
            c=s[i]
            if c=='(':
                sub,i=parse(s,i+1)
                m=re.match(r'\d+',s[i:]); n=int(m.group()) if m else 1; i+=len(m.group()) if m else 0
                for k,v in sub.items(): tot[k]=tot.get(k,0)+v*n
            elif c==')': return tot,i+1
            else:
                m=re.match(r'(Cl|Br|[A-Z])(\d*)',s[i:])
                if not m: raise ValueError(s[i:])
                tot[m.group(1)]=tot.get(m.group(1),0)+(int(m.group(2)) if m.group(2) else 1); i+=len(m.group())
        return tot,i
    t,_=parse(f)
    return sum(AW[k]*v for k,v in t.items()),t
