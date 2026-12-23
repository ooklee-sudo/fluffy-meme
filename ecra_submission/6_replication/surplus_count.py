"""How often does mean customer surplus fall when R improves? Same grid and validity rule as grid_monopoly.py."""
import sys, itertools, json, numpy as np, grid_monopoly as g
d=g.make_dists()[int(sys.argv[1])]; Rs=g.GRID["R"]; n=f=o=fo=0
for rho,b,psi,c in itertools.product(*[g.GRID[k] for k in("rho","b","psi","c")]):
    pl=[g.solve(dict(rho=rho,b=b,psi=psi,c=c,R=R),1.0,d) for R in Rs]
    for th in g.GRID["theta"]:
        r=[g.solve(dict(rho=rho,b=b,psi=psi,c=c,R=R),th,d) for R in Rs]
        S=[None if x[1]!="ok" or y[1]!="ok" else (b*x[0]-g.expected_burden(x[0],R,rho,d)[0],x[0]>y[0]+1e-6) for x,y,R in zip(r,pl,Rs)]
        for A,B in zip(S,S[1:]):
            if A and B:
                n+=1; fall=B[0]<A[0]-1e-6; f+=fall
                if A[1] and B[1]: o+=1; fo+=fall
print(json.dumps(dict(dist=d.name,valid=n,falls=int(f),over_release_both_ends=o,falls_in_over_release=int(fo))))
