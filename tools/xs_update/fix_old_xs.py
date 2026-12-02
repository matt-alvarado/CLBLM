#!/usr/bin/env python3
"""Corrected CLBLM copies of old cross-section files from the cross-sections submodule.

usage:  python3 fix_old_xs.py XSDIR        (XSDIR = clblm_data/spectroscopy/xs)

Run after `build_xs.py convert` (which writes XSDIR/FSCDXS and XSDIR/hx/).  The old AER
files stay in the submodule (XSDIR/xs -> cross-sections/xs, not changed); corrected copies
are written to XSDIR/hx/ and the FSCDXS records are repointed to them.

1. Pressure in Torr without the TORR flag.  CLBLM (like LBLRTM) reads the header pressure
   as mb unless SOURCE(3) = '      TORR'.  These HITRAN-derived files give Torr (HITRAN
   metadata: NF3, furan, acetic acid 760 Torr (PNNL); HFC-236fa, HFC-245fa 700 Torr; PAN
   0.8 Torr), so the data pressure was taken 1.33x too low and the XS pressure convolution
   (XSBINF) broadened them again in layers between the true and the assumed pressure.
   Fix: SOURCE(3) = '      TORR'; the old SOURCE(3) text (broadener + HITRAN reference)
   moves to SOURCE(2), which held only the molecule name (also in columns 1-10).
2. HCFC-225cb.  The FSCDXS record and the headers of xs/HCF7AT1-3 used the 11-character
   name 'C2HCl2F3CF2', shifting every following column (V1 read as 2.0) and matching no
   ALIAS, so HCFC-225cb had no data.  Fix: name 'HCFC-225cb' (ALIAS(2,30)), columns
   realigned.  These files have p = 0 (no TORR flag needed).

Output names follow the hx/ convention X<ALIAS index><band letter><temperature index>,
in the order of the existing FSCDXS record (temperatures ascending, as XSECTM requires).
"""
import os, re, sys

TORR = '      TORR'
# FSCDXS name -> (ALIAS index, {old file: new file})
TORR_FIX = {
    'PAN':        (16, {'xs/PANAT1': 'hx/X016A01', 'xs/PANAT2': 'hx/X016A02', 'xs/PANAT3': 'hx/X016A03',
                        'xs/PANBT1': 'hx/X016B01', 'xs/PANBT3': 'hx/X016B02'}),
    'CF3CH2CF3':  (36, {'xs/HFC7AT1': 'hx/X036A01'}),
    'CHF2CH2CF3': (37, {'xs/HFC8AT1': 'hx/X037A01'}),
    'NF3':        (38, {'xs/NF3AT3': 'hx/X038A01', 'xs/NF3AT2': 'hx/X038A02', 'xs/NF3AT1': 'hx/X038A03'}),
    'FURAN':      (41, {'xs/FURANT3': 'hx/X041A01', 'xs/FURANT2': 'hx/X041A02', 'xs/FURANT1': 'hx/X041A03'}),
    'ACETICACI':  (42, {'xs/ACEACT2': 'hx/X042A01', 'xs/ACEACT1': 'hx/X042A02'}),
}
HCFC225CB = {'xs/HCF7AT3': 'hx/X030A01', 'xs/HCF7AT2': 'hx/X030A02', 'xs/HCF7AT1': 'hx/X030A03'}


def fscdxs_files(ln):
    nt = int(ln[40:45])
    return [ln[60 + 10 * j:70 + 10 * j].strip() for j in range(nt)]


def set_files(ln, files, nt):
    """Rewrite the file slots (always >= 6) and keep the line/XS flag after them."""
    nslot = max(6, nt)
    flag = ln[60 + 10 * nslot:65 + 10 * nslot]
    if not flag.strip().isdigit():      # tab-padded old records: flag not in its column = 0
        flag = '%5d' % 0
    return ln[:60] + ''.join('%-10s' % f for f in files) + ' ' * (10 * (nslot - len(files))) + flag


def copy_torr(xsdir, old, new):
    src = open(os.path.join(xsdir, old)).read()
    h, rest = src.split('\n', 1)
    h = h.ljust(100)
    p = float(h[50:60])
    assert p > 0 and h[90:100] != TORR, (old, h)
    h = h[:80] + h[90:100] + TORR + h[100:]
    open(os.path.join(xsdir, new), 'w').write(h.rstrip() + '\n' + rest)
    return p


def copy_225cb(xsdir, old, new):
    src = open(os.path.join(xsdir, old)).read()
    h, rest = src.split('\n', 1)
    assert h.startswith('C2HCl2F3CF2 714.9767 1374.7774'), (old, h[:40])
    h = '%10s%10.4f%10.4f' % ('HCFC-225cb', 714.9767, 1374.7774) + h[30:]
    open(os.path.join(xsdir, new), 'w').write(h + '\n' + rest)


def main(xsdir):
    path = os.path.join(xsdir, 'FSCDXS')
    lines = open(path).read().split('\n')
    done = []
    for i, ln in enumerate(lines[2:], 2):
        nm = ln[:10].strip()
        if nm in TORR_FIX and ln[60:63] == 'xs/':
            idx, table = TORR_FIX[nm]
            old = fscdxs_files(ln)
            new = [table[f] for f in old]
            for o, n in zip(old, new):
                p = copy_torr(xsdir, o, n)
                done.append('%-10s %s -> %s  (p = %g Torr, TORR flag set)' % (nm, o, n, p))
            lines[i] = set_files(ln, new, len(new))
        elif ln.startswith('C2HCl2F3CF2'):
            old = [f for f in ('xs/HCF7AT3', 'xs/HCF7AT2', 'xs/HCF7AT1')]
            new = [HCFC225CB[f] for f in old]
            for o, n in zip(old, new):
                copy_225cb(xsdir, o, n)
                done.append('HCFC-225cb %s -> %s  (header realigned)' % (o, n))
            lines[i] = ('%-10s%10.4f%10.4f%10s%5d%5s%5s%1s%4s' %
                        ('HCFC-225cb', 714.9767, 1374.7774, '.00860794', 3, '', '', 'N', '')
                        + ''.join('%-10s' % f for f in new) + ' ' * 30 + '%5d' % 0)
    open(path, 'w').write('\n'.join(lines))
    print('\n'.join(done) if done else 'nothing to do (already fixed?)')


if __name__ == '__main__':
    main(sys.argv[1])
