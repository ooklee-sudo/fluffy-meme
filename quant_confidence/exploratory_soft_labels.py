"""Exploratory: label-free recalibration, tried on the main-study data after seeing it.

Calibrated bf16 probabilities act as soft labels when fitting the temperature
of the quantized model. Run: python exploratory_soft_labels.py
"""
import math

import numpy as np
from analyze import load,tune_mask
from recalibrate import arrays,fit_beta,softmax,metrics
def fit_soft(z,q):
    t=(q*z).sum(1).mean(); lo,hi=math.log(1e-3),math.log(20)
    for _ in range(25):
        m=(lo+hi)/2
        if (softmax(z*math.exp(m))*z).sum(1).mean()>t: hi=m
        else: lo=m
    return math.exp((lo+hi)/2)
T={}
for m,r in load('results/main').items():
    a=arrays(r); k=tune_mask(12926); c,e=np.flatnonzero(k),np.flatnonzero(~k)
    for L in('en','ko'):
        zf,y=a['bf16',L]; zq=a['nf4',L][0]; bf=fit_beta(zf[c],y[c]); q=softmax(zf*bf); M=lambda b:metrics(zq[e],y[e],b)
        agree=c[zf[c].argmax(1)==zq[c].argmax(1)]
        R={'raw':M(1),'transfer':M(bf),'soft(ours)':M(fit_soft(zq[c],q[c])),'match_raw_then_Tfp':M(bf*fit_soft(zq[c],softmax(zf[c]))),'agree_only':M(fit_soft(zq[agree],q[agree])),'labels':M(fit_beta(zq[c],y[c]))}
        for n,v in R.items(): T.setdefault(n,[]).append((abs(v['gap'])*100,v['ece']*100,v['nll']))
for n,v in T.items(): print(f"{n:20s} mean|gap| {np.mean(v,0)[0]:.2f} max|gap| {np.max(v,0)[0]:.1f} ECE {np.mean(v,0)[1]:.2f} NLL {np.mean(v,0)[2]:.4f}")
