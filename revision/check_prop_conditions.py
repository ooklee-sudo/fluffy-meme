import numpy as np, itertools
phi=(1+5**.5)/2
def grid(n,lo=0.4,hi=1.5): return np.linspace(lo,hi,n)
cases={"4-pt base":[0.4,0.8,1.2,1.5],"8-pt":list(grid(8)),"16-pt":list(grid(16)),"8-pt ratio":list(grid(8,0.465))}
for c in [0.3,0.1,0.2,0.4]:
  for name,g in cases.items():
    if c!=0.3 and name!="8-pt": continue
    for beta in [0.9,0.95,0.98]:
      ok4=[];ok5=[]
      for L,H in itertools.combinations(g,2):
        if L<=c: continue
        r=(H-c)/(L-c)
        if not (1<r<2): continue
        if 2-r<=beta<=1/r: ok4.append((round(L,3),round(H,3),round(r,3)))
        if r<=phi and max(2-r,r-1)<=beta<=min(1/r,(2-r)/(r-1)): ok5.append((round(L,3),round(H,3)))
      print(f"c={c} {name:10s} beta={beta}: Prop4b pairs={len(ok4)} {ok4[:3]}  Prop5 pairs={len(ok5)}")
for b in [0.9,0.95,0.98]: print(b,"r-window",2-b,1/b,"width",(1-b)**2/b)
