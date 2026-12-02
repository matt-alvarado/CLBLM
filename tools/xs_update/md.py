import json,sys,collections
d=sys.argv[1]; out=sys.argv[2]
r=json.load(open(d+'/meta.json')); rows=json.load(open(d+'/rows.json'))
def f(x): return ('%.3f'%x).rstrip('0').rstrip('.')
def perT(mid,kind):
    xs=[x for x in r[mid]['xsecs'] if x['type'].startswith(kind[:2])]
    m=collections.defaultdict(lambda:1e9)
    for x in xs:
        T=round(float(x['T']),1); m[T]=min(m[T],float(x['p']))
    return ', '.join(f"{f(T)}({f(p)})" for T,p in sorted(m.items()))
L=[]
L.append('# HITRAN cross sections vs. LBLRTM cross-section database\n')
L.append('Source: hitran.org/xsc (metadata pulled 2026-12-02). Pressures in Torr (HITRAN units); p = 0 means pure gas / pressure not reported (HITRAN convention). "T(p)" lists give, for every temperature HITRAN has, the lowest pressure available at that temperature.\n')
ex=[x for x in rows if x['lblrtm']]
L.append(f'\n## 1. Molecules already in LBLRTM ({len(ex)} HITRAN entries)\n')
L.append('| LBLRTM name | HITRAN name | Type | HITRAN sets | HITRAN min p | T at min p | All T: T(lowest p) | Range (cm-1) | Current LBLRTM files T/p |')
L.append('|---|---|---|---|---|---|---|---|---|')
for x in ex:
    L.append(f"| {x['lblrtm']} | {x['name']} | {x['type']} | {x['nsets']} | {f(x['pmin'])} | {x['T_at_pmin']} | {perT(x['id'],x['type'])} | {x['range']} | {x['existing']} |")
new=[x for x in rows if not x['lblrtm']]
lo=[x for x in new if x['pmin']<700]; hi=[x for x in new if x['pmin']>=700]
L.append(f'\n## 2. New to LBLRTM, sub-atmospheric (< 700 Torr) data available ({len(lo)} entries)\n')
L.append('| HITRAN name | Formula | Category | Type | Sets | Min p | Broadener at min p | T at min p | All T: T(lowest p) | Range (cm-1) |')
L.append('|---|---|---|---|---|---|---|---|---|---|')
for x in sorted(lo,key=lambda x:(x['category'],x['name'])):
    L.append(f"| {x['name']} | {x['formula']} | {x['category']} | {x['type']} | {x['nsets']} | {f(x['pmin'])} | {x['broad_min']} | {x['T_at_pmin']} | {perT(x['id'],x['type'])} | {x['range']} |")
L.append(f'\n## 3. New to LBLRTM, only near-atmospheric (>= 700 Torr) data ({len(hi)} entries)\n')
L.append('Mostly PNNL (760 Torr N2, 278/298/323 K) and single-temperature 700 Torr air spectra. LBLRTM would have to use these as a single high-pressure cross section.\n')
L.append('| HITRAN name | Formula | Category | Type | Sets | Min p | T at min p | All T | Range (cm-1) |')
L.append('|---|---|---|---|---|---|---|---|---|')
for x in sorted(hi,key=lambda x:(x['category'],x['name'])):
    L.append(f"| {x['name']} | {x['formula']} | {x['category']} | {x['type']} | {x['nsets']} | {f(x['pmin'])} | {x['T_at_pmin']} | {x['T_all']} | {x['range']} |")
open(out,'w').write('\n'.join(L)+'\n')
