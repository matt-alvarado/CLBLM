import json,re,sys,time,urllib.request,html
d=sys.argv[1]
plan=json.load(open(d+'/plan.json'))
out={}
try: out=json.load(open(d+'/refs.json'))
except Exception: pass
for mid in plan:
    if mid in out: continue
    for k in range(4):
        try:
            j=json.load(urllib.request.urlopen('https://hitran.org/xsc/get-meta?molecule_id=%s'%mid,timeout=60)); break
        except Exception: time.sleep(5)
    refs={}
    for m in re.finditer(r'\$\("\.xsec-(\d+)"\)\.tooltip\(\{\s*content:\s*\'(\d+)\.\s*(.*?)\',',j['script'],re.S):
        txt=html.unescape(re.sub(r'<[^>]+>','',m.group(3)))
        refs[m.group(1)]=dict(ref=m.group(2),cite=re.sub(r'\s*\[link to article\].*','',txt).strip()[:300])
    out[mid]=refs
    time.sleep(0.25)
json.dump(out,open(d+'/refs.json','w'),indent=1)
print(len(out), sum(len(v) for v in out.values()))
