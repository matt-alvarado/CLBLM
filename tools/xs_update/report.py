import json,sys,csv,collections
d=sys.argv[1]; outdir=sys.argv[2]
r=json.load(open(d+'/meta.json')); ex=json.load(open(d+'/existing.json'))
# HITRAN molecule id -> LBLRTM name (FSCDXS / BXSECT alias)
LBL={35:'CLONO2',106:'HNO4',112:'CHCL2F',104:'CCL4',102:'CCL3F (F11)',111:'CCL2F2 (F12)',109:'C2CL2F4',108:'C2CL3F3',
105:'N2O5',42:'CF4',103:'CCLF3',110:'C2CLF5',10:'NO2',127:'PAN',138:'ACETONE',41:'CH3CN',121:'CHF2CF3',123:'CFH2CF3',
124:'CF3CH3',125:'CH3CHF2',120:'CH2F2',116:'CCl2FCH3',117:'CH3CClF2',113:'CHClF2',114:'CHCl2CF3',115:'CHClFCF3',
118:'CHCl2C2F5',119:'C3HCl2F5 (225cb)',9:'SO2',283:'ISOP',142:'CHF3',130:'BRO',20:'HCHO',244:'CF3CH2CF3',246:'CHF2CH2CF3',
55:'NF3',107:'C2F6',30:'SF6',224:'FURAN',182:'ACETICACI',374:'GLYCOLALD',416:'PROPENE',133:'OCLO',132:'NO3'}
EXKEY={'CCL3F (F11)':'F11','CCL2F2 (F12)':'F12','ACETONE':'ACET','C3HCl2F5 (225cb)':'C2HCl2F3CF','CCl2FCH3':'CCL2FCH3','CH3CClF2':'CH3CCLF2'}
def ffmt(x): 
    s=('%.4f'%x).rstrip('0').rstrip('.'); return s
rows=[]
for mid,v in r.items():
    xs=v['xsecs']
    for x in xs: x['pf']=float(x['p']); x['Tf']=float(x['T']); a,b=x['nu'].split(' - '); x['v1']=float(a); x['v2']=float(b)
    for kind in sorted(set(x['type'] for x in xs)):
        sub=[x for x in xs if x['type']==kind]
        pmin=min(x['pf'] for x in sub)
        atmin=[x for x in sub if x['pf']==pmin]
        T_min=sorted(set(x['Tf'] for x in atmin))
        T_all=sorted(set(x['Tf'] for x in sub))
        bands_min=sorted(set((x['v1'],x['v2']) for x in atmin))
        v1=min(x['v1'] for x in sub); v2=max(x['v2'] for x in sub)
        lbl=LBL.get(int(mid),'')
        exs=''
        if lbl and kind.startswith('IR' if lbl not in ('BRO','NO2','SO2','OCLO','NO3','HCHO') else 'UV'):
            k=EXKEY.get(lbl,lbl)
            if k in ex:
                exs='; '.join(f"{ffmt(T)}K/{ffmt(P)}" for T,P in sorted(set((e['T'],e['P']) for e in ex[k])))
            else: exs='(in LBLRTM alias table, not in this FSCDXS)'
        rows.append(dict(id=mid,name=v['name'],formula=v['formula'],category=v['cat'],type='IR' if kind.startswith('IR') else 'UV/Vis',
            lblrtm=lbl,nsets=len(sub),pmin=pmin,broad_min='/'.join(sorted(set(x['broad'] for x in atmin))),
            T_at_pmin=', '.join(ffmt(t) for t in T_min),nT_pmin=len(T_min),
            bands_at_pmin='; '.join(f"{ffmt(a)}-{ffmt(b)}" for a,b in bands_min),
            T_all=f"{ffmt(T_all[0])}-{ffmt(T_all[-1])} ({len(T_all)} T)",
            p_all=', '.join(ffmt(p) for p in sorted(set(x['pf'] for x in sub))[:12])+(' ...' if len(set(x['pf'] for x in sub))>12 else ''),
            range=f"{ffmt(v1)}-{ffmt(v2)}",existing=exs))
rows.sort(key=lambda x:(x['lblrtm']=='',x['pmin']>=700,x['category'],x['name']))
with open(outdir+'/hitran_xsc_inventory.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(rows,open(d+'/rows.json','w'),indent=1)
print(len(rows), sum(1 for x in rows if x['lblrtm']), sum(1 for x in rows if not x['lblrtm']))
print(collections.Counter((x['type'], 'p<700' if x['pmin']<700 else 'p>=700') for x in rows if not x['lblrtm']))
