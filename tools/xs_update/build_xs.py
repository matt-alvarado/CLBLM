#!/usr/bin/env python3
"""Download the HITRAN cross sections selected in plan.json, re-grid each band to a
common wavenumber grid and write AER/LBLRTM-format files plus a CLBLM FSCDXS.

usage:
  build_xs.py headers  WORK                      # needs HITRAN_API_KEY in the environment
  build_xs.py download WORK
  build_xs.py convert  WORK OUTDIR XSREPO [--dv native|res4]

WORK   : directory with plan.json, newmap.json, meta.json (from plan2.py)
OUTDIR : clblm_data/spectroscopy/xs of the CLBLM checkout (FSCDXS and hx/ written there)
XSREPO : cross-sections checkout (source of the existing FSCDXS and xs/ files)
"""
import json, os, sys, math, re, time, urllib.request, urllib.parse
import numpy as np

# ---------------------------------------------------------------- configuration
# Existing LBLRTM/CLBLM entries that are replaced by HITRAN data (name used in FSCDXS).
UPDATE = {  # plan lblrtm label -> FSCDXS molecule name in the existing file
    'ACETONE': 'ACET', 'CCL4': 'CCL4', 'CCL3F (F11)': 'F11', 'CCL2F2 (F12)': 'F12',
    'C2CL3F3': 'C2CL3F3', 'C2F6': 'C2F6', 'CF4': 'CF4', 'ISOP': 'ISOP', 'PROPENE': 'PROPENE',
    'CCl2FCH3': 'CCL2FCH3', 'CH3CClF2': 'CH3CCLF2', 'CHClF2': 'CHClF2', 'CFH2CF3': 'CFH2CF3',
    'CHF3': 'CHF3', 'CH2F2': 'CH2F2', 'CH3CN': 'CH3CN', 'CLONO2': 'CLONO2', 'N2O5': 'N2O5',
    'HNO4': 'HNO4', 'SO2': 'SO2', 'SF6': 'SF6',
    'BRO': 'BRO',   # old FSCDXS listed 228 K and 298 K as two overlapping bands (double counting)
}
# CLBLM ALIAS index of the existing molecules (used in file names X<idx>...)
EXIST_INDEX = {'CLONO2': 1, 'HNO4': 2, 'CCL4': 4, 'F11': 5, 'F12': 6, 'C2CL3F3': 8, 'N2O5': 9,
               'CF4': 11, 'ACET': 17, 'CH3CN': 18, 'CFH2CF3': 20, 'CH2F2': 23, 'CCL2FCH3': 24,
               'CH3CCLF2': 25, 'CHClF2': 26, 'SO2': 31, 'ISOP': 32, 'CHF3': 33, 'C2F6': 39,
               'SF6': 40, 'PROPENE': 44, 'BRO': 34}
# Molecules that are also HITRAN line molecules: FSCDXS line/xs preference flag
# (0 xs only, 1 lines preferred, 2 xs preferred).  CH3CN keeps flag 1 on the band that
# overlaps the old flag-1 band (867-1158 cm-1); everything else 0 unless listed.
FLAG = {'CF4': 2, 'SF6': 2, 'CLONO2': 2}
FLAG_BAND = {'CH3CN': [(867.7, 1158.7, 1)]}
# Existing-data pieces kept for coverage HITRAN no longer provides:
#   (none).  An earlier version kept ClONO2 1320-1680 cm-1 from xs/CLOBT1-4, but those
#   files only hold 1260-1320 cm-1 data: the old FSCDXS line (V2 = 1789.976) was wrong.
#   Neither the old files nor HITRAN have ClONO2 between 1320 and 1680 cm-1.
KEEP_OLD = {}
ASSUME_T = 296.0   # used where HITRAN reports T = 0 (temperature not given)
API = 'https://hitran.org'


# ---------------------------------------------------------------- HITRAN access
def api_get(path):
    key = os.environ.get('HITRAN_API_KEY', '').strip()
    if not key:
        sys.exit('HITRAN_API_KEY is not set')
    url = '%s/api/v2/%s/%s' % (API, key, path)
    try:
        with urllib.request.urlopen(url, timeout=300) as f:
            return json.load(f)
    except urllib.error.HTTPError as e:      # never echo the URL (it holds the key)
        sys.exit('HITRAN API request failed: HTTP %d for %s' % (e.code, path.split('?')[0]))


def cmd_headers(work):
    plan = json.load(open(os.path.join(work, 'plan.json')))
    ids = sorted({f['id'] for p in plan.values() for b in p['bands'] for f in b['files']}, key=int)
    hdr = {}
    for i in range(0, len(ids), 100):
        chunk = ids[i:i + 100]
        res = api_get('cross-sections?id__in=%s' % ','.join(chunk))
        recs = res if isinstance(res, list) else res.get('content', {}).get('data', res.get('data', []))
        for r in recs:
            hdr[str(r['id'])] = r
        time.sleep(0.5)
    missing = [i for i in ids if i not in hdr]
    json.dump(hdr, open(os.path.join(work, 'headers.json'), 'w'), indent=1)
    print('headers: %d of %d; missing %s' % (len(hdr), len(ids), missing[:20]))


def cmd_download(work):
    hdr = json.load(open(os.path.join(work, 'headers.json')))
    raw = os.path.join(work, 'raw')
    os.makedirs(raw, exist_ok=True)
    for k, h in sorted(hdr.items()):
        fn = h['filename']
        if '/' in fn or fn.startswith('.'):
            sys.exit('unexpected filename %r' % fn)
        dst = os.path.join(raw, fn)
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            continue
        url = '%s/data/xsec/%s' % (API, urllib.parse.quote(fn))
        for attempt in range(4):
            try:
                urllib.request.urlretrieve(url, dst + '.part')
                os.replace(dst + '.part', dst)
                break
            except Exception as e:
                time.sleep(5 * (attempt + 1))
        else:
            print('FAILED', fn)
        time.sleep(0.2)
    print('downloaded to', raw)


# ---------------------------------------------------------------- file formats
def read_hitran_xsc(path):
    """HITRAN 2004+ .xsc: one or more (header, data) blocks; header is fixed-width."""
    blocks = []
    with open(path) as f:
        lines = f.read().splitlines()
    i = 0
    while i < len(lines):
        h = lines[i]
        if not h.strip():
            i += 1
            continue
        hd = dict(mol=h[0:20].strip(), v1=float(h[20:30]), v2=float(h[30:40]), npts=int(h[40:47]),
                  T=float(h[47:54]), p=float(h[54:60]), smax=float(h[60:70]),
                  res=h[70:75].strip(), name=h[75:90].strip(), broad=h[94:97].strip(), ref=h[97:100].strip())
        # Values are nominally 10E10.3, but split on whitespace instead of fixed
        # columns: C2F6_284.1_520.5_1061.0-1165.0_02.xsc (HITRAN, 2026-12-02) has one
        # value written '6341E-21' (decimal point dropped, columns shifted on that line).
        # A 4-digit mantissa without a point is read as d.ddd and reported.
        vals = []
        i += 1
        while len(vals) < hd['npts']:
            for t in lines[i].split():
                if re.fullmatch(r'-?\d{4}[Ee][+-]\d\d', t):
                    fixed = t.replace(t.lstrip('-')[0], t.lstrip('-')[0] + '.', 1)
                    print('WARNING %s: malformed value %r read as %s' % (os.path.basename(path), t, fixed))
                    t = fixed
                vals.append(float(t))
            i += 1
        blocks.append((hd, np.array(vals[:hd['npts']])))
    return blocks


def read_aer(path):
    with open(path) as f:
        h = f.readline().rstrip('\n')
        txt = f.read()
    w = h.split()
    k = next(i for i, t in enumerate(w[1:], 1) if re.fullmatch(r'\d+', t) and int(t) > 50)
    npts = int(w[k]); T = float(w[k + 1]); p = float(w[k + 2])
    vv = re.findall(r'\d+\.\d+', h[:40]) if len(w[1]) > 12 else w[1:3]
    v1, v2 = float(vv[0]), float(vv[1])
    vals = []
    for ln in txt.splitlines():
        vals += [float(ln[j:j + 10]) for j in range(0, len(ln.rstrip()), 10)]
    return dict(v1=v1, v2=v2, npts=npts, T=T, p=p, header=h), np.array(vals[:npts])


def write_aer(path, name, v1, v2, data, T, p, src2):
    """AER format 91: header (A10,2F10.4,I10,3G10.3,3A10), data (10E10.3).
    Pressure in Torr, flagged by SOURCE(3)='      TORR'."""
    n = len(data)
    smax = float(np.max(data)) if n else 0.0
    hdr = '%10s%10.4f%10.4f%10d%10.2f%10s%10.3E%10s%10s%10s' % (
        name[:10], v1, v2, n, T, ('%.4g' % p)[:10], smax, 'HITRAN', src2[:10], 'TORR')
    with open(path, 'w') as f:
        f.write(hdr + '\n')
        for i in range(0, n, 10):
            f.write(''.join('%10.3E' % x for x in data[i:i + 10]) + '\n')


# ---------------------------------------------------------------- conversion
def band_grid(v1, v2, dv):
    v1g = round(v1, 4)
    n = int(math.floor((v2 - v1g) / dv + 1e-6)) + 1
    v2g = round(v1g + (n - 1) * dv, 4)
    return v1g, v2g, n, np.linspace(v1g, v2g, n)


def fscdxs_line(name, v1, v2, dv, files, flag):
    nt = len(files)
    s = '%-10s%10.4f%10.4f%10s%5d%5s%5s%1s%4s' % (name[:10], v1, v2, ('%.8f' % dv).lstrip('0')[:10], nt, '', '', 'N', '')
    s += ''.join('%-10s' % f for f in files)
    s += ' ' * (10 * max(0, 6 - nt))
    s += '%5d' % flag
    return s


def fix_old_record(ln):
    """Corrections to records carried over from the existing FSCDXS (2026-12-02):
    the HCFC-225ca files (xs/HCF6*) were named CHCl2C2F5, which is ALIAS(1,28) =
    HCFC-124, so HCFC-124 used HCFC-225ca data and HCFC-225ca had none.  Rename them
    HCFC-225ca (ALIAS(2,29)); ALIAS(1,28) is now CHClFCF3 (clblm_ConstParam.f90), which
    matches the real HCFC-124 records (xs/HCF5*), whose NTEMP=3 is corrected to 1 (one
    file each)."""
    nm = ln[:10].strip()
    if nm == 'CHCl2C2F5':
        return '%-10s' % 'HCFC-225ca' + ln[10:]
    if nm == 'CHClFCF3' and ln[40:45] == '    3' and ln[70:120].strip() == '':
        return ln[:40] + '%5d' % 1 + ln[45:]
    return ln


def cmd_convert(work, outdir, xsrepo, dvmode):
    plan = json.load(open(os.path.join(work, 'plan.json')))
    newmap = json.load(open(os.path.join(work, 'newmap.json')))
    hdr = json.load(open(os.path.join(work, 'headers.json')))
    raw = os.path.join(work, 'raw')
    hx = os.path.join(outdir, 'hx')
    os.makedirs(hx, exist_ok=True)
    new_lines = {}      # FSCDXS name -> list of lines
    manifest = []
    for mid, p in plan.items():
        if p['group'] == 'A' and p['lblrtm'] not in UPDATE and mid not in newmap:
            continue
        if mid in newmap:
            fname = newmap[mid]['alias1'] if p['lblrtm'] not in ('OCLO', 'NO3') else p['lblrtm']
            idx = newmap[mid]['index']
        else:
            fname = UPDATE[p['lblrtm']]
            idx = EXIST_INDEX[fname]
        bands = [dict(b) for b in p['bands']]
        for kb in KEEP_OLD.get(fname, []):
            bands.append(dict(v1=kb['v1'], v2=kb['v2'], old=kb['files'], role='old', ref='AER'))
        bands.sort(key=lambda b: b['v1'])
        lines = []
        for ib, b in enumerate(bands):
            letter = 'ABCDEF'[ib]
            if 'old' in b:
                srcs = [read_aer(os.path.join(xsrepo, f)) for f in b['old']]
                srcs = [(dict(T=h['T'], p=h['p'], broad='air', ref='AER'), h['v1'], h['v2'], d) for h, d in srcs]
                dv = min((s[2] - s[1]) / (len(s[3]) - 1) for s in srcs)
            else:
                srcs = []
                for f in b['files']:
                    h = hdr[f['id']]
                    blocks = read_hitran_xsc(os.path.join(raw, h['filename']))
                    hd, d = blocks[0]
                    T = hd['T'] if hd['T'] > 0 else ASSUME_T
                    srcs.append((dict(T=T, p=hd['p'], broad=hd['broad'], ref=hd['ref']), hd['v1'], hd['v2'], d))
                dv = b['dv_native']
                if dvmode == 'res4' and b.get('res', 0) > 0:
                    dv = max(dv, b['res'] / 4.0)
            lo = max(b['v1'], max(s[1] for s in srcs)); hi = min(b['v2'], min(s[2] for s in srcs))
            v1g, v2g, n, grid = band_grid(lo, hi, dv)
            dvg = (v2g - v1g) / (n - 1)
            srcs.sort(key=lambda s: s[0]['T'])
            files = []
            for it, (meta, sv1, sv2, d) in enumerate(srcs):
                xs = np.linspace(sv1, sv2, len(d))
                y = np.interp(grid, xs, d)
                fn = 'X%03d%s%02d' % (idx, letter, it + 1)
                write_aer(os.path.join(hx, fn), fname, v1g, v2g, y, meta['T'], meta['p'],
                          '%s %s' % (meta['broad'] or 'na', meta['ref']))
                files.append('hx/' + fn)
                manifest.append(dict(file='hx/' + fn, molecule=fname, hitran_name=p['name'], band=letter,
                                     v1=v1g, v2=v2g, npts=n, T=meta['T'], p_torr=meta['p'],
                                     source=('AER ' + ' '.join(b['old'])) if 'old' in b else
                                     'HITRAN xsec id %s ref %s' % (b['files'][it]['id'], b.get('ref'))))
            flag = FLAG.get(fname, 0)
            for a, z, fl in FLAG_BAND.get(fname, []):
                if min(z, v2g) > max(a, v1g):
                    flag = fl
            lines.append(fscdxs_line(fname, v1g, v2g, dvg, files, flag))
        new_lines[fname] = lines
    # merge with the existing FSCDXS
    old = open(os.path.join(xsrepo, 'FSCDXS')).read().splitlines()
    out = old[:2]
    replaced = set()
    for ln in old[2:]:
        nm = ln[:10].strip()
        if nm in new_lines:
            if nm not in replaced:
                out += new_lines[nm]
                replaced.add(nm)
            continue
        out.append(fix_old_record(ln.rstrip()))
    for nm, lines in new_lines.items():
        if nm not in replaced:
            out += lines
    with open(os.path.join(outdir, 'FSCDXS'), 'w') as f:
        f.write('\n'.join(out) + '\n')
    json.dump(manifest, open(os.path.join(work, 'manifest.json'), 'w'), indent=1)
    print('wrote %d files, %d FSCDXS lines' % (len(manifest), len(out) - 2))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'headers':
        cmd_headers(sys.argv[2])
    elif cmd == 'download':
        cmd_download(sys.argv[2])
    elif cmd == 'convert':
        dvmode = 'native'
        if '--dv' in sys.argv:
            dvmode = sys.argv[sys.argv.index('--dv') + 1]
        cmd_convert(sys.argv[2], sys.argv[3], sys.argv[4], dvmode)
