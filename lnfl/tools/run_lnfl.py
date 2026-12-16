#!/usr/bin/env python3
"""Run LNFL on a 160-character TAPE1 and summarise the result.

Usage: run_lnfl.py EXE TAPE1 VMIN VMAX MOLECULES "OPTIONS" WORKDIR

MOLECULES is a comma-separated list of HITRAN molecule numbers (1-47).
OPTIONS is the HOLIND1 string, e.g. "F160 LNOUT".
Prints the SHA-256 of TAPE3 and the per-molecule line table from TAPE6.
The first TAPE3 record (file header) holds a run-time stamp, so the hash
covers every record after it; records are Fortran sequential records with
4-byte length markers.
"""
import hashlib, os, re, shutil, struct, subprocess, sys


def tape3_hash(path):
    data = open(path, 'rb').read()
    pos, nrec, h = 0, 0, hashlib.sha256()
    while pos < len(data):
        (n,) = struct.unpack('<i', data[pos:pos + 4])
        if nrec > 0:
            h.update(data[pos + 4:pos + 4 + n])
        pos += n + 8
        nrec += 1
    return h.hexdigest(), nrec

exe, tape1, vmin, vmax, mols, opts, work = sys.argv[1:8]
exe, tape1 = os.path.abspath(exe), os.path.abspath(tape1)
if os.path.isdir(work):
    shutil.rmtree(work)
os.makedirs(work)
mind = ['0'] * 47
for m in mols.split(','):
    mind[int(m) - 1] = '1'
with open(os.path.join(work, 'TAPE5'), 'w') as f:
    f.write('$ run_lnfl.py\n')
    f.write('%10.3f%10.3f\n' % (float(vmin), float(vmax)))
    f.write(''.join(mind) + '    ' + opts + '\n')
os.symlink(tape1, os.path.join(work, 'TAPE1'))
subprocess.run([exe], cwd=work, stdout=subprocess.DEVNULL,
               stderr=subprocess.DEVNULL, timeout=600, check=False)
tape3 = os.path.join(work, 'TAPE3')
if not os.path.exists(tape3):
    sys.exit('no TAPE3 written; see %s/TAPE6' % work)
digest, nrec = tape3_hash(tape3)
print('TAPE3 sha256 (records 2-%d)' % nrec, digest)
for line in open(os.path.join(work, 'TAPE6')):
    if 'TOTAL NUMBER OF LINES' in line or re.match(r'^\s+[A-Z0-9+]+\s+=\s+[1-9]\d*\s+\d', line):
        print(line.rstrip())
