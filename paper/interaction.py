"""Section 5.8: free agents and free airtime, separately and together (Table 5)."""
from model import run
c=.05; won=1.98*60/7.9*60          # KRW 1.98 per second x average handling time
a=round(won/2650*c,3)              # airtime price in model units, as a share of handling cost
print("airtime per call KRW %.0f = %.2f c -> t=%.3f"%(won,won/2650,a))
for n,k,t in (("no agent, airtime charged",.10,a),("no agent, airtime free",.10,0),("agent, airtime charged",1e-4,a),("agent, airtime free",1e-4,0),("agent, charge=c",1e-4,c)):
    r=run(k,c,t=t); print("%-22s share %.3f calls %.2f resolved %.2f agency %.3f W %.3f"%(n,r[0],r[1],r[2],r[4],r[5]))
