import sys, h5py
d = h5py.File(sys.argv[1], 'r')['lbl']
with open(sys.argv[2], 'w') as out:
    for s in d['par_line']:
        out.write(s.decode().ljust(160) + '\n')
