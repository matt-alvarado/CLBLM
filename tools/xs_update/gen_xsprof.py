#!/usr/bin/env python3
"""Generate default (standard) cross-section profiles for CLBLM scene_ModelAtm.f90.

Profiles = 2020 global-mean surface mole fraction x normalized shape of an existing
CLBLM profile (template) with a comparable atmospheric/stratospheric lifetime.
Molecules without a usable background climatology get -99 ("no default": the user
must supply a profile).
usage: gen_xsprof.py scene_ModelAtm.f90
"""
import re, sys

fn = sys.argv[1]
raw = open(fn, 'rb').read().decode()
crlf = '\r\n' in raw
s = raw.replace('\r\n', '\n')

# --- template shapes from existing AMOLX columns
cols = {}
for m in re.finditer(r'DATA AMOLX\(1:NumZMD,\s*(\d+)\)\s*/&?(.*?)/', s, re.S):
    v = [float(x) for x in re.findall(r'[-+]?\d*\.\d*(?:E[-+]?\d+)?', m.group(2).replace('&', ' '))]
    if len(v) == 50:
        cols[int(m.group(1))] = v
TPL = {'CFC-11': 5, 'CFC-12': 6, 'CF4': 11, 'HFC': 20}
shape = {k: [x / cols[i][0] for x in cols[i]] for k, i in TPL.items()}

# --- 2020 surface values (ppt), template, source note
PPT = {
    58: (0.94, 'CFC-11', 'CFC-113a: WMO (2022) Table 1-1, UEA/FZJ 2020'),
    59: (1.11, 'CFC-12', 'CFC-114a: WMO (2022) Table 1-1, UEA/FZJ 2020'),
    61: (0.70, 'CF4', 'PFC-218 (C3F8): AGAGE 12-box global mean 2020 (Western et al. 2025)'),
    62: (0.18, 'CF4', 'PFC-31-10 (n-C4F10): Droste et al. (2020) Cape Grim end-2017, +9%/8yr to 2020'),
    63: (1.82, 'CF4', 'PFC-318 (c-C4F8): AGAGE 12-box global mean 2020; WMO (2022) Annex'),
    64: (0.15, 'CF4', 'PFC-41-12 (n-C5F12): Droste et al. (2020) end-2017, +6%/8yr to 2020'),
    65: (0.22, 'CF4', 'PFC-51-14 (n-C6F14): WMO (2022) Annex, 2020'),
    66: (0.12, 'CF4', 'PFC-61-16 (n-C7F16): Droste et al. (2020) end-2017, +21%/8yr to 2020'),
    67: (0.09, 'CF4', 'PFC-71-18 (n-C8F18): Ivy et al. (2012) 2011 global mean (estimate, emissions ~flat)'),
    70: (0.07, 'CF4', 'i-C6F14: Droste et al. (2020) end-2017, +19%/8yr to 2020'),
    87: (0.11, 'HFC', 'Isoflurane (HCFE-235da2): WMO (2022) Annex, 2020'),
    91: (0.37, 'HFC', 'Desflurane (HFE-236ea2): WMO (2022) Annex, 2020'),
    125: (0.45, 'HFC', 'HCFC-133a: AGAGE 12-box global mean 2020 (Western et al. 2025)'),
    132: (0.30, 'HFC', 'HFC-43-10mee: AGAGE 12-box global mean 2020 (Western et al. 2025)'),
}
# indices with no default profile (-99), with the reason printed in the comment
NAMES = {}
const = open(sys.argv[2]).read().replace('\r\n', '\n') if len(sys.argv) > 2 else ''
for m in re.finditer(r"DATA ALIAS\(:,\s*(\d+)\) / '([^']*)'.*?! (.*)", const):
    NAMES[int(m.group(1))] = (m.group(2).strip(), m.group(3).strip())
OLD = {40: 'SF6', 41: 'FURAN', 42: 'ACETICACI', 43: 'GLYCOLALD', 44: 'PROPENE'}
PENDING = {45, 46, 50, 52, 54, 56, 57, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121,
           122, 124, 137, 139}
MXXS = 150

out = ['', '!-----------------------------------------------------------------------',
       '!  Default profiles for cross-section molecules 40-%d (ppmv), 2020.' % MXXS,
       '!  Long-lived halogenated species: 2020 global-mean surface mole fraction',
       '!  times the normalized shape of an existing profile with a comparable',
       '!  lifetime (CFC-11: col 5, CFC-12: col 6, CF4: col 11, HFC/HCFC: col 20).',
       '!  -99 = no default profile; a user profile must be supplied (stopped in',
       '!  the scene writer).',
       '!-----------------------------------------------------------------------']
for k in range(40, MXXS + 1):
    if k in PPT:
        ppt, tpl, note = PPT[k]
        v = [ppt * 1e-6 * f for f in shape[tpl]]
        out.append('!     %s; shape: %s' % (note, tpl))
        body = []
        for i in range(0, 50, 5):
            body.append('     &  ' + ', '.join('%9.3E' % x for x in v[i:i + 5]) + (',          &' if i < 45 else '          /'))
        out.append('      DATA AMOLX(1:NumZMD, %d) /&' % k)
        out += body
    else:
        if k in OLD:
            why = '%s: no default profile (none in LBLRTM either)' % OLD[k]
        elif k in NAMES:
            nm = NAMES[k][0]
            why = ('%s: no default yet (short-lived/radical; climatology pending)' % nm) if k in PENDING \
                else ('%s: no default (no background atmospheric abundance; laboratory/source-only species)' % nm)
        else:
            why = 'unused slot'
        out.append('!     %s' % why)
        out.append('      DATA AMOLX(1:NumZMD, %d) /50*-99./' % k)
    out.append('')
block = '\n'.join(out)
s = s.replace('   integer ,PARAMETER :: NumXSectMol = 39', '   integer ,PARAMETER :: NumXSectMol = MX_XS')
s = s.replace('MODULE Module_Scn_ModelAtm\n\n   IMPLICIT NONE',
              'MODULE Module_Scn_ModelAtm\n\n   USE Module_ConstParam, ONLY: MX_XS\n   IMPLICIT NONE', 1)
i = s.rindex('END MODULE')
s = s[:i] + block.lstrip('\n') + '\n' + s[i:]
if crlf:
    s = s.replace('\n', '\r\n')
open(fn, 'wb').write(s.encode())
print('written; profiles:', sorted(PPT), 'pending:', sorted(PENDING))
