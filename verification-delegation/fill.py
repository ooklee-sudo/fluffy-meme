"""Insert the numbers from results/*.json into manuscript/manuscript.md -> manuscript/manuscript_filled.md"""
import json, numpy as np, os
r = json.load(open("results/main.json"))
src = open("manuscript/manuscript.md").read()

t2 = ["| Coverage $a$ | Short horizon: share delegated | Short horizon: knowledge | Long horizon: share delegated | Long horizon: knowledge | Long horizon keeps in house | $\\omega$ |",
      "|---|---|---|---|---|---|---|"]
for x in r["fixed_coverage"]:
    t2.append(f"| {x['a']:.2f} | {x['s_myopic']:.2f} | {x['K_myopic']:.2f} | {x['s_forward']:.2f} | {x['K_forward']:.2f} | {x['forward_keeps_in_house']} tasks | {x['omega']:.0f} |")
t2.append("\n*Notes.* Long-run averages from adoption at $K_0=5$. $\\omega$ is the value of the knowledge one more task done in house creates, at the long-horizon organization's long-run state; the routine-work saving is $G=100$.")

h = {x["K0"]: x for x in r["hysteresis"]}
t3 = ["| Knowledge at adoption $K_0$ | Short horizon | Long horizon |", "|---|---|---|"]
for K0 in [0.0, 1.0, 2.5, 5.0]:
    t3.append(f"| {K0:g} | {h[K0]['myopic']:,.0f} | {h[K0]['forward']:,.0f} |")
lo, hi = h[5.0]["forward"], h[5.0]["myopic"]
regimes = (f"With pre-adoption knowledge, three regimes emerge. Below $c_a\\approx{lo:,.0f}$, both organizations automate fully and exhaust their knowledge; here deskilling is the efficient choice. Between about {lo:,.0f} and {hi:,.0f}, only the short-horizon organization does so (Section 7.2). Above {hi:,.0f}, both delegate partially. "
           f"Knowledge at adoption selects among these outcomes. For costs between about {hi:,.0f} and {h[0.0]['myopic']:,.0f}, the short-horizon organization ends with partial delegation if it adopts AI with substantial knowledge and with full delegation if it adopts without. Between about {lo:,.0f} and {h[0.0]['forward']:,.0f}, even the long-horizon organization delegates fully when it starts without knowledge, because rebuilding knowledge from nothing is too costly. Systems whose original maintainers have left are therefore the most likely to end fully automated and the least likely to return. "
           f"Across all cost levels and knowledge levels on the grid, the long-horizon organization never holds more coverage or delegates more than the short-horizon one, as Proposition 3 requires.")

rl = r["review_learning"]
l0, l1 = rl[0], rl[-1]
review = (f"Learning from review shifts the regimes only slightly. As $\\ell$ rises from 0 to 1, the cost threshold below which the short-horizon organization ends in full delegation moves from {l0['myopic_threshold']:,.0f} to {l1['myopic_threshold']:,.0f}, and the long-horizon threshold from {l0['forward_threshold']:,.0f} to {l1['forward_threshold']:,.0f}, so the region in which only the short-horizon organization ratchets keeps about the same width. "
          f"At $c_a=650$, the short-horizon organization still ends with full coverage and no knowledge for every value of $\\ell$: coverage reaches 1, and with it the review from which engineers could learn disappears, as Proposition 4(iv) predicts. The long-horizon organization, by contrast, uses review as a way to keep learning: as $\\ell$ rises from 0 to 1 it delegates more ({l0['ss650_forward']['s']:.2f} to {l1['ss650_forward']['s']:.2f} of tasks) while keeping more knowledge ({l0['ss650_forward']['K']:.1f} to {l1['ss650_forward']['K']:.1f}) and holding coverage at about {l1['ss650_forward']['a']:.2f}. "
          f"The ordering of Proposition 3 holds at every knowledge level on the grid for $\\ell\\in\\{{0,0.5\\}}$ and $c_a\\in\\{{500,650,800,1000\\}}$.")

t4 = ["| $c_a$ | Knowledge at adoption | Value of AI, long horizon | Share of that value lost by short horizon | Short horizon relative to no AI |", "|---|---|---|---|---|"]
for x in r["value_loss"]:
    sl = x["share_lost"]
    sls = f"{max(sl,0)*100:.0f}%" if sl < 2 else f"{sl:.0f} times that value"
    t4.append(f"| {x['ca']:,} | {x['K0']} | {x['value_of_AI_forward']:.1f} | {sls} | {x['myopic_minus_noAI']:+.1f} |")
t4.append("\n*Notes.* Present values in US\\$ per unit mass of tasks per period of the task flow, discounted at $\\varrho=0.8$.")
vl = {(x["ca"], x["K0"]): x for x in r["value_loss"]}
valueloss = (f"Where full automation is efficient ($c_a=500$), short horizons cost nothing. Inside the ratchet region, the short-horizon organization gives up most of the value AI could create ({vl[(600,5)]['share_lost']*100:.0f} percent at $c_a=600$ and {vl[(650,5)]['share_lost']*100:.0f} percent at $c_a=650$), because it pays for early gains by drawing down knowledge and then pays again through more expensive review. Above the region, short horizons still cost {vl[(1500,5)]['share_lost']*100:.0f} to {vl[(750,5)]['share_lost']*100:.0f} percent of the value of AI through over-delegation. An organization that adopts AI without existing expertise can end up far worse off than if it had not adopted AI at all.")

rnd = "[[RANDOM]]"
if os.path.exists("results/random.json"):
    d = json.load(open("results/random.json"))
    ok = [o for o in d if np.isfinite(o["myopic"]) and np.isfinite(o["forward"])]
    ratio = [o["myopic"] / o["forward"] for o in ok]
    sl = [o["share_lost"] for o in d if "share_lost" in o]
    worse = [o.get("myopic_worse_than_noAI", False) for o in d if "share_lost" in o]
    rnd = (f"To check that the ratchet region is not an artifact of the baseline, we drew {len(d)} parameter sets at random (Appendix C). A region in which only the short-horizon organization ends in full delegation exists in {sum(o['myopic'] > o['forward'] for o in ok)} of the {len(ok)} draws with finite thresholds. The ratio of the short-horizon to the long-horizon threshold has a median of {np.median(ratio):.2f} (10th percentile {np.percentile(ratio,10):.2f}, 90th percentile {np.percentile(ratio,90):.2f}). At the midpoint of the region, the median loss is {np.median(sl)*100:.0f} percent of the value of AI, and the short-horizon organization is worse off than without AI in {np.mean(worse)*100:.0f} percent of draws.")

out = (src.replace("[[TABLE2]]", "\n".join(t2)).replace("[[TABLE3]]", "\n".join(t3)).replace("[[REGIMES]]", regimes)
       .replace("[[REVIEW]]", review).replace("[[TABLE4]]", "\n".join(t4)).replace("[[VALUELOSS]]", valueloss).replace("[[RANDOM]]", rnd))
open("manuscript/manuscript_filled.md", "w").write(out)
print("remaining placeholders:", out.count("[["))
