import sys, struct, numpy as np
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import lbl
def panels(f):
    """first data record of every panel (the Jacobian) and the second if present"""
    recs=list(lbl.records(f)); a=[]; b=[]
    i=1
    while i<len(recs):
        r=recs[i]
        if len(r)==32:
            n=struct.unpack('<q',r[24:32])[0]
            if n<=0: break
            a.append(np.frombuffer(recs[i+1],'<f8')[:n])
            if i+2<len(recs) and len(recs[i+2])!=32: b.append(np.frombuffer(recs[i+2],'<f8')[:n]); i+=3
            else: i+=2
        else: i+=1
    return np.concatenate(a), (np.concatenate(b) if b else None)
