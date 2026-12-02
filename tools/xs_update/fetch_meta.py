import re, html, json, time, sys, urllib.request, os
d = sys.argv[1]
t = open(os.path.join(d,'xsc.html')).read()
# parse category + molecule rows
out = {}
cat = None
for m in re.finditer(r'<div class="category-panel".*?</table>', t, re.S):
    blk = m.group(0)
    cm = re.search(r'<h\d[^>]*>(.*?)</h\d>|<span class="category-name">(.*?)</span>', blk, re.S)
    for r in re.finditer(r'<tr class="molec-(\d+)">(.*?)</tr>', blk, re.S):
        tds = re.findall(r'<td[^>]*>(.*?)</td>', r.group(2), re.S)
        clean = lambda s: html.unescape(re.sub(r'<[^>]+>','',s)).strip()
        ir = 'circle-check' in tds[0]; uv = 'circle-check' in tds[1]
        out[r.group(1)] = dict(name=clean(tds[2]), formula=clean(tds[3]), ir=ir, uv=uv,
                              cat=clean(re.sub(r'<table.*','',blk,flags=re.S))[:80])
print(len(out), file=sys.stderr)
res = {}
cache = os.path.join(d,'meta.json')
if os.path.exists(cache): res = json.load(open(cache))
for mid,info in out.items():
    if mid in res: continue
    for k in range(4):
        try:
            j = json.load(urllib.request.urlopen(f'https://hitran.org/xsc/get-meta?molecule_id={mid}', timeout=60)); break
        except Exception as e:
            time.sleep(5)
    rows=[]; band=None
    for tr in re.finditer(r'<tr[^>]*>(.*?)</tr>', j['html'], re.S):
        s=tr.group(1)
        h=re.search(r'colspan="\d+">(.*?)</th>', s)
        if h: band=h.group(1); continue
        tds=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', s, re.S)]
        xid=re.search(r'name="(\d+)"', s)
        if xid and len(tds)>=7: rows.append(dict(id=xid.group(1), type=band, nu=tds[1], T=tds[2], p=tds[3], res=tds[4], npts=tds[5], broad=tds[6]))
    info['xsecs']=rows; res[mid]=info
    time.sleep(0.25)
json.dump(res, open(cache,'w'), indent=1)
print(len(res), file=sys.stderr)
