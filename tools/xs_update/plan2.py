"""Select HITRAN cross-section datasets for CLBLM (groups A and B).

Selection rules
 1. Use all IR+UV datasets of the molecule (UV only for BrO, OClO, NO3, NO2, SO2, HCHO,
    whose IR absorption is handled by line parameters). Drop T > 400 K.
 2. Group datasets whose spectral ranges overlap by >= 50% of the narrower range.
 3. Within a range group, split by literature source (HITRAN reference id) -> "series".
    HITRAN series with identical ranges and similar pressures but different reference
    ids are merged. Score each series by the span of its temperatures inside 180-310 K;
    series within 50 K (and >= 60%) of the best overlapping span are eligible, and among them the
    lowest pressure class wins (lowest pressure possible while keeping T coverage).
 4. In the chosen series, cluster temperatures within 2 K and keep the lowest-pressure
    spectrum of each cluster. Spectra that would shrink the common wavenumber range
    below 90% of the median width are dropped.
 5. Range groups are ranked by median pressure of their picks (then T count); better
    groups claim their wavenumber range, others only fill gaps (pieces < 10 cm-1 dropped).
"""
import json,sys,collections,re,statistics
TMAX=400.; TCLUS=2.0; MINPIECE=50.; MAXBANDS=6; OVERRIDE={}; TLO,THI=180.,310.
d=sys.argv[1]
r=json.load(open(d+'/meta.json')); rows=json.load(open(d+'/rows.json')); refs=json.load(open(d+'/refs.json'))
SKIP_IDS={'3','4'}            # O3, N2O
UVMOL={'130','133','132','10','9','20'}
def rr(res):
    m=re.match(r'\s*([0-9.]+)\s*cm-1',res or '')
    return float(m.group(1)) if m else 0.
targets=collections.OrderedDict()
for x in rows:
    mid=x['id']
    if mid in SKIP_IDS: continue
    isA=bool(x['lblrtm']); isB=(not isA) and x['pmin']<700
    if isA or isB: targets.setdefault(mid,('A' if isA else 'B'))
def ds_list(mid):
    out=[]
    for x in r[mid]['xsecs']:
        if mid in UVMOL and not x['type'].startswith('UV'): continue
        a,b=[float(s) for s in x['nu'].split(' - ')]
        T=float(x['T']); p=float(x['p'])
        if T>TMAX: continue
        n=int(x['npts'])
        out.append(dict(id=x['id'],v1=a,v2=b,T=T,p=p,npts=n,res=rr(x['res']),broad=x['broad'],
                        dv=(b-a)/max(n-1,1),ref=refs.get(mid,{}).get(x['id'],{}).get('ref','?')))
    return out
def overlap(a,b):
    o=min(a['v2'],b['v2'])-max(a['v1'],b['v1'])
    return o/max(1e-9,min(a['v2']-a['v1'],b['v2']-b['v1']))
def span(picks):
    ts=[min(max(x['T'],TLO),THI) for x in picks]
    return max(ts)-min(ts)
def series_picks(g):
    g=sorted(g,key=lambda x:x['T'])
    clus=[]
    for x in g:
        if clus and x['T']-clus[-1][0]['T']<=TCLUS: clus[-1].append(x)
        else: clus.append([x])
    # pressure tier inside the series: lowest pressure class whose temperatures span
    # within 30 K of the full span; clusters outside that tier's T range are kept
    # (lowest p) to extend coverage, clusters inside it but above the tier are dropped.
    cmin=[min(x['p'] for x in c) for c in clus]
    full=span([{'T':c[0]['T']} for c in clus])
    tier=None
    for k in range(5):
        lim=(1.,15.,60.,250.,1e9)[k]
        inn=[c for c,pm in zip(clus,cmin) if pm<=lim]
        if inn and span([{'T':c[0]['T']} for c in inn])>=full-30.-1e-9 and len(inn)>=min(3,len(clus)):
            tier=lim; break
    tlo=min(c[0]['T'] for c,pm in zip(clus,cmin) if pm<=tier); thi=max(c[-1]['T'] for c,pm in zip(clus,cmin) if pm<=tier)
    pick=[]
    for c,pm in zip(clus,cmin):
        if pm<=tier: pick.append(min([x for x in c if x['p']<=tier],key=lambda x:(x['p'],x['dv'])))
        elif c[0]['T']>thi or c[-1]['T']<tlo: pick.append(min(c,key=lambda x:(x['p'],x['dv'])))
    v1=max(x['v1'] for x in pick); v2=min(x['v2'] for x in pick)
    widths=sorted(x['v2']-x['v1'] for x in pick); med=widths[len(widths)//2]
    while len(pick)>1 and (v2-v1)<0.9*med:
        worst=min(pick,key=lambda x:x['v2']-x['v1']); pick.remove(worst)
        v1=max(x['v1'] for x in pick); v2=min(x['v2'] for x in pick)
    return pick,v1,v2
plan={}
for mid,grp in targets.items():
    v=r[mid]; ds=ds_list(mid)
    # candidates = (source ref, spectral sub-range) series
    cands=[]
    byref=collections.defaultdict(list)
    for x in ds: byref[x['ref']].append(x)
    # merge series that HITRAN splits over several reference ids: identical spectral
    # ranges, same broadener set and median pressures within a factor of 2
    keys=list(byref)
    def sig(g): return (frozenset((x['v1'],x['v2']) for x in g), frozenset(x['broad'] for x in g))
    merged=True
    while merged:
        merged=False
        for i in range(len(keys)):
            for j in range(i+1,len(keys)):
                a,b=byref[keys[i]],byref[keys[j]]
                pa=statistics.median(x['p'] for x in a); pb=statistics.median(x['p'] for x in b)
                ta={round(x['T']) for x in a}; tb={round(x['T']) for x in b}
                if sig(a)==sig(b) and not (ta&tb) and (max(pa,pb)<=2*min(pa,pb) or max(pa,pb)<1e-6):
                    nk=keys[i]+'+'+keys[j]; byref[nk]=a+b; del byref[keys[i]]; del byref[keys[j]]
                    keys=list(byref); merged=True; break
            if merged: break
    for ref,sg in byref.items():
        par=list(range(len(sg)))
        def f(i):
            while par[i]!=i: par[i]=par[par[i]]; i=par[i]
            return i
        for i in range(len(sg)):
            for j in range(i):
                if overlap(sg[i],sg[j])>=0.5: par[f(i)]=f(j)
        sub=collections.defaultdict(list)
        for i,x in enumerate(sg): sub[f(i)].append(x)
        for g in sub.values():
            rest=list(g)
            for it in range(3):      # picks, then up to 2 remainder passes from the same series
                if not rest: break
                pick,v1,v2=series_picks(rest)
                if v2-v1>=5.:
                    cands.append(dict(ref=ref,pick=pick,v1=v1,v2=v2,span=span(pick),
                                      pmed=statistics.median(x['p'] for x in pick),rem=it))
                ids={x['id'] for x in pick}
                rest=[x for x in rest if x['id'] not in ids and (x['v1']<v1-5 or x['v2']>v2+5)]
    if not cands:
        plan[mid]=dict(name=v['name'],formula=v['formula'],group=grp,lblrtm='',bands=[]); continue
    def pclass(p):
        for i,lim in enumerate((1.,15.,60.,250.)):
            if p<=lim: return i
        return 4
    # ranking: candidates whose T span is >= 75% of the best span among candidates that
    # overlap them come first; then lower pressure class, wider range, lower median p.
    for c in cands:
        ov=[o for o in cands if min(o['v2'],c['v2'])>max(o['v1'],c['v1'])]
        best=max(o['span'] for o in ov)
        c['elig']=(c['span']>=best-50.-1e-9) and (c['span']>=0.6*best-1e-9 or best<60.)
        # single-temperature series beat multi-temperature data only at >= 10x lower pressure
        if len(c['pick'])==1 and any(len(o['pick'])>=2 and o['pmed']<=10*c['pmed'] for o in ov if o is not c):
            c['elig']=False
    cands.sort(key=lambda c:(not c['elig'],pclass(c['pmed']),-(c['v2']-c['v1']),c['pmed']))
    for c in cands:
        c['alternatives']=[(o['ref'],len(o['pick']),round(o['span'],1),o['pmed'],o['v1'],o['v2']) for o in cands
                           if o is not c and min(o['v2'],c['v2'])>max(o['v1'],c['v1'])]
    # background series = widest-range candidate with >= 2 temperatures (usually PNNL)
    multi=[c for c in cands if len(c['pick'])>=2] or cands
    bg=max(multi,key=lambda c:(c['v2']-c['v1']))
    first=[c for c in cands if c['elig'] and c.get('rem',0)==0]
    if mid in OVERRIDE: first.sort(key=lambda c:(c['ref']!=OVERRIDE[mid],))
    order=first+([bg] if bg not in first else [])+[c for c in cands if c not in first and c is not bg]
    claimed=[]; pieces_all=[]
    def cut(c,minp):
        pieces=[(c['v1'],c['v2'])]
        for a_,b_ in claimed:
            new=[]
            for p1,p2 in pieces:
                if b_<=p1 or a_>=p2: new.append((p1,p2)); continue
                if a_>p1: new.append((p1,a_))
                if b_<p2: new.append((b_,p2))
            pieces=new
        full=(c['v2']-c['v1'])
        return [(p1,p2) for p1,p2 in pieces if (p2-p1)>=min(minp,full-1e-6)]
    for c in order:
        for p1,p2 in cut(c,MINPIECE):
            pieces_all.append((c,p1,p2)); claimed.append((p1,p2))
    keep=pieces_all[:MAXBANDS]
    dropped=[(x[0]['ref'],round(x[1],1),round(x[2],1)) for x in pieces_all[MAXBANDS:]]
    bands=[]
    for c,p1,p2 in keep:
        res=min([x['res'] for x in c['pick'] if x['res']>0] or [0.])
        bands.append(dict(v1=p1,v2=p2,dv_native=min(x['dv'] for x in c['pick']),res=res,ref=c['ref'],
                          role='background' if (c is bg and c not in first) else ('primary' if c in first else 'fill'),alternatives=c['alternatives'],
                          files=[dict(id=x['id'],T=x['T'],p=x['p'],broad=x['broad'],res=x['res'],
                                      v1=x['v1'],v2=x['v2'],dv=x['dv']) for x in sorted(c['pick'],key=lambda x:x['T'])]))
    bands.sort(key=lambda b:b['v1'])
    plan[mid]=dict(name=v['name'],formula=v['formula'],group=grp,
                   lblrtm=next((x['lblrtm'] for x in rows if x['id']==mid),''),bands=bands,dropped=dropped)
json.dump(plan,open(d+'/plan.json','w'),indent=1)
tot=tot4=0; nf=0
for p in plan.values():
    for b in p['bands']:
        n=len(b['files']); nf+=n
        tot+=((b['v2']-b['v1'])/b['dv_native']+1)*10.1*n
        tot4+=((b['v2']-b['v1'])/max(b['dv_native'],b['res']/4)+1)*10.1*n
print('molecules',len(plan),'files',nf,'native MB %.0f'%(tot/1e6),'res/4 MB %.0f'%(tot4/1e6),
      'maxT',max(len(b['files']) for p in plan.values() for b in p['bands']),
      'maxBands',max(len(p['bands']) for p in plan.values()))
