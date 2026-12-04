import sys; sys.path.insert(0,'.')
import t6help as h, multi_lib as m
from concurrent.futures import ProcessPoolExecutor
J=[]
for x in 'vi':
    J += [('A',x+'_fin_noxs',x+'_new',1040.,1100. if False else 1050.,None),('A',x+'_fin_etoh',x+'_new',1040.,1100.,'ETHANOL'),
          ('A',x+'_fin_b6_ch3cn',x+'_new',3860.,3900.,'CH3CN'),('A',x+'_fin_b6_ref',x+'_new',3860.,3900.,None),
          ('M',x+'_fin_multi3',x+'_new',3,700.,1200.),('M',x+'_fin_multi1',x+'_new',1,700.,1200.)]
def go(j): return h._run(j[1:]) if j[0]=='A' else m.run(j[1:])
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(go,J): print(*r,flush=True)
