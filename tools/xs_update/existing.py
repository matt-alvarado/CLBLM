import re,sys,json,os
root=sys.argv[1]
out={}
cur=None
for ln in open(os.path.join(root,'FSCDXS')).read().splitlines()[2:]:
    if not ln.strip() or ln[0] in '*%': continue
    name=ln[:10].strip()
    v1=ln[10:20]; v2=ln[20:30]
    nt=int(ln[40:45]); files=[ln[60+10*i:70+10*i].strip() for i in range(nt)]; files=[f for f in files if f]
    for f in files:
        h=open(os.path.join(root,f)).readline().rstrip('\n')
        T=P=None
        w=h.split()
        for i,t in enumerate(w[1:],1):
            if re.fullmatch(r'\d+',t) and int(t)>50:
                T=float(w[i+1]); P=float(w[i+2]); break
        out.setdefault(name,[]).append(dict(file=f,v1=v1.strip(),v2=v2.strip(),T=T,P=P,src=h[70:].strip()))
json.dump(out,open(sys.argv[2],'w'),indent=1)
for k,v in out.items():
    print(k, sorted(set((x['T'],x['P']) for x in v)))
