# Good Enough and Cheap: The Economics of Generative AI Adoption in Creative Industries

*Manuscript prepared for submission to* Information Systems Research

*Author information withheld for review*

## Abstract

Public debate about generative artificial intelligence (AI) in creative work tends to ask whether machines can match human artists. We argue that this is the wrong question. What drives adoption is not parity in quality but the collapse in the cost of producing output that is good enough for a given use. We develop a task-based model in which a firm assigns a creative task to AI whenever the quality-adjusted cost of AI falls below that of human labor, and we extend it in six directions. First, in hit-driven markets, cheap production lets a firm buy many draws from the distribution of outcomes, so a lower-quality technology can win the top of a chart through sheer volume; we derive the exact condition under an extreme-value model of chart competition. Second, because audiences value human presence as a credence attribute, adoption is uneven across sectors and production tiers: rapid in recorded music and advertising, slow in feature film. Third, using a nested constant-elasticity framework, we show that cheaper AI output expands total market size, and that human revenue rises whenever the market-level price elasticity exceeds the substitution elasticity between human and AI products, a condition we argue is more likely in music than in premium video. Fourth, competitive markets adopt faster than concentrated ones because incumbents with market power gain less from cost reduction, consistent with classic results on the replacement effect. Fifth, under competition the gains from cheaper production pass mostly to consumers, which echoes the IT productivity paradox. Sixth, we embed disclosure in a platform with free entry of AI creators and attention congestion. A label always raises the revenue of human creators by a factor that depends only on the authenticity premium, but it raises consumer welfare only when congestion is strong, and a platform paid by engagement labels less than consumers would like. Calibrated to current prices of AI generation and streaming payouts, the market sits in the cheap-AI limit, where a label acts almost as a pure transfer to human creators. We illustrate the theory with weekly Melon chart data surrounding the first AI-assisted song to reach No. 1 on a major Korean chart.

**Keywords:** generative AI; technology adoption; creative industries; task-based automation; market expansion; competition; consumer surplus; music streaming; content labeling; platform governance

## 1. Introduction

On November 13, 2026, "Did You Become the Adult You Dreamed Of?", a ballad released by the AI music project MEOMURU, reached No. 1 on the Top 100 chart of Melon, South Korea's largest music streaming service. It was the first AI-produced track to top the country's most closely watched chart, and it held the position for three consecutive weeks. Humans wrote the lyrics and directed the project, but the melody, arrangement, and vocals were generated with Suno, a commercial generative AI music service (Korea JoongAng Daily 2026). Press coverage framed the event as a contest between machine and human, and much of the commentary asked whether AI had finally become as good as a professional singer.

This paper starts from the observation that competence, delivered cheaply, is enough. The defining economic property of generative AI in creative production is not that it performs tasks humans cannot perform, but that it performs many of them at a small fraction of the cost. A vocal track that once required a session singer, a studio, an engineer, and several days of work can now be generated in minutes for a few dollars of compute. Advertising agencies that once hired actors, crews, and locations for a thirty-second spot can now generate usable footage at a cost that is lower by one or two orders of magnitude. Seen this way, adoption is primarily an economic decision. Firms adopt AI where the savings exceed whatever quality or authenticity they give up, and they hold back where they do not.

The idea that cost rather than capability governs the adoption of a new technology is not new. It runs through the economics of task automation (Zeira 1998, Acemoglu and Restrepo 2018), through the theory of disruptive innovation (Christensen 1997), and through decades of information systems research on the business value of IT (Brynjolfsson and Hitt 1996). What is less understood is how this logic plays out in creative markets, which differ from manufacturing or clerical work in three important respects. Demand is hit-driven, so revenue is concentrated in a small number of extreme successes. Quality is hard to verify, and audiences often care about who made a work, not only about how it sounds or looks. And creative markets differ widely in structure, from the atomistic market for recorded music to the concentrated market for studio film and premium television.

We develop a theory that takes these features seriously and derive nineteen propositions. The first three concern adoption at the level of a single firm. A firm adopts AI for a task when the quality-adjusted cost of AI falls below that of human labor (Proposition 1). In hit-driven markets, a lower cost per release lets a firm hold a larger portfolio of releases, and a larger portfolio raises the probability of producing at least one hit even when each AI release is less likely to succeed than a human one (Proposition 2). Modeling chart competition with extreme-value distributions, we show exactly when an AI-produced work can top a chart despite lower average quality, and we show that this outcome requires both volume and a sufficiently thick upper tail (Proposition 3).

The next three propositions explain why adoption is uneven and who profits from it. Because human authorship is a credence attribute in the sense of Darby and Karni (1973), disclosure that a work is AI-made can lower its value, so a platform's labeling policy becomes part of the adoption condition (Proposition 4). Because anyone can buy generation at the same metered price, free entry competes away the profits of AI production itself, and value migrates to complementary assets that remain scarce, such as attention, curation, and fan relationships (Proposition 5). Finally, sectors in which a work comes in many variants, is short, and carries little premium for human presence adopt first, which places advertising and recorded music ahead of feature film; within a sector, adoption begins in the lower and middle tiers, where star power matters least, in line with the superstar logic of Rosen (1981) (Proposition 6).

The remaining propositions address the consequences of adoption. Proposition 7 uses a nested constant-elasticity-of-substitution (CES) demand system to show that AI always benefits consumers and expands the market as a whole, and that human creators gain in absolute terms whenever the market-level price elasticity of demand exceeds the elasticity of substitution between human and AI products. Proposition 8 distinguishes two channels through which AI enters a market. In recorded music it mainly supplies a substitute product, whereas in film and drama it mainly automates tasks around a human lead performance and so lowers the cost of human-led production; the second channel always raises demand for performers, while the first can lower it. Proposition 9 shows that disclosure reduces the substitutability between human and AI versions of a work, which links labeling policy to the employment effects of AI. Proposition 10 shows that competition speeds adoption under price competition, because a firm with market power gains less from a given cost reduction, an application of the replacement effect of Arrow (1962); this helps explain why AI spread quickly in fragmented advertising markets and slowly among the few studios that dominate film. Proposition 11 shows that in competitive markets the gains from AI accrue mostly to consumers, so the aggregate welfare effect is positive whenever AI saves real resources, even when producer profits barely change. This result parallels the IT productivity paradox (Brynjolfsson 1993), in which large investments in computing showed up in consumer surplus rather than in firm profitability.

We then take the disclosure question to the platform level. Section 4 builds a logit model of a streaming platform on which a fixed set of human tracks competes with AI tracks supplied under free entry, and on which a growing catalog dilutes consumer attention. A label works like an entry tax on AI. It multiplies the revenue of human creators by e^π^, where π is the authenticity premium, whatever the cost of AI or the size of the catalog (Proposition 12). Without congestion, however, a label lowers consumer welfare even when every consumer dislikes AI content, because free entry pins the value of the market to the appeal of the marginal AI track (Proposition 13). We call this the disclosure paradox. With congestion, a label also relieves crowding, and as AI becomes cheap it helps consumers if and only if the congestion elasticity exceeds π/(e^π^ − 1) (Proposition 14). A platform whose revenue grows with engagement labels less than its consumers would like, and in the cheap-AI limit it never labels (Proposition 15). These results survive nested logit demand (Proposition 16) and a microfounded model of imperfect recommendation (Proposition 17). When the platform can also tilt its rankings, a label is equivalent to demoting AI content, and an engagement-driven platform partly undoes a label mandate by promoting labeled tracks (Propositions 18 and 19). A calibration with current prices shows how far the market is in the cheap-AI regime: a song costs about two cents to generate and breaks even after four to seven streams at typical payouts, so a label is close to a pure transfer of up to 46% of revenue to human creators at a negligible cost to consumers.

We illustrate the theory with data from the Korean music market. Using every weekly Melon Top 100 chart from January 2024 to November 2026, we trace the path of the MEOMURU track to No. 1 and compare it with the paths of the 29 other songs that reached No. 1 in the period. The AI-assisted track entered the chart unusually low and late and took four times longer than the typical No. 1 to reach the top, a pattern consistent with a low-cost release that succeeded through gradual discovery rather than a launch campaign. In an event-time comparison around the week each song first reached No. 1, the AI track performed no worse than its human counterparts after its AI origins became widely reported. We treat this evidence as illustrative rather than causal, and we lay out an empirical agenda for testing the propositions more directly.

The paper contributes to three streams of work. For research on technology adoption and IT value, it extends the logic of cost-driven adoption and consumer-side gains to generative AI and to creative goods. For the economics of automation, it adds hit-driven demand, credence attributes, and market structure to the task-based framework, and it gives conditions under which automation expands rather than shrinks the market for human work. For the growing literature on generative AI in creative markets, it offers a unified theory that connects several recent empirical findings, including the flood of AI releases on streaming platforms (Wu et al. 2026b), the expansion of sales on stock-image platforms (Goldberg and Lam 2025), and the effects of AI disclosure in advertising (Ghose et al. 2025). For research on platform governance, it shows that free entry reverses the usual consumer-protection case for AI labels, gives a closed-form threshold separating harmful from beneficial labeling, and characterizes the wedge between an engagement-driven platform and its consumers.

The rest of the paper is organized as follows. Section 2 reviews related work. Section 3 presents the adoption model and Propositions 1 to 11. Section 4 develops the model of platform labeling and its calibration. Section 5 presents the Korean evidence. Section 6 discusses implications, an empirical agenda, and limitations, and Section 7 concludes. Proofs are collected in Appendices A and B.

## 2. Related Literature

### 2.1 Technology Adoption and the Value of IT

A long tradition in economics treats the diffusion of a new technology as the outcome of a profitability calculation. Griliches (1957) showed that the spread of hybrid corn across U.S. states tracked the expected gain from switching, and Mansfield (1961) found that the speed of imitation in manufacturing rose with the profitability of the innovation and fell with the size of the required investment. Later work in information systems recast the question in organizational terms, emphasizing complementary investments and the time it takes for firms to reorganize around a new technology (Brynjolfsson and Hitt 2000). Our model keeps the profitability calculation at the center but adds features specific to creative goods.

Information systems research also has a rich literature on who captures the value that IT creates. The productivity paradox, the observation that heavy investment in computing did not show up in measured productivity for many years, was documented by Brynjolfsson (1993). Brynjolfsson and Hitt (1996) found that IT investment raised firm output but not profitability, and Hitt and Brynjolfsson (1996) argued that the missing gains had gone largely to consumers through lower prices and better products. Subsequent work on the digital economy has measured those consumer-side gains directly (Brynjolfsson et al. 2003, Brynjolfsson et al. 2019). Proposition 11 places generative AI in this tradition: in competitive creative markets, we expect the benefits of cheaper production to appear in consumer surplus rather than in producer margins.

The relationship between market structure and innovation is the subject of a separate literature. Arrow (1962) showed that a monopolist gains less from a cost-reducing innovation than a competitive firm, because the monopolist already earns rents on its existing technology. Gilbert and Newbery (1982) noted that a monopolist may nonetheless innovate to preempt entry, and Aghion et al. (2005) found an inverted-U relationship between competition and innovation. Proposition 10 applies the replacement logic to the adoption, rather than the invention, of generative AI.

### 2.2 Task-Based Automation

Zeira (1998) and Acemoglu and Restrepo (2018, 2019) model production as a set of tasks, each of which can be performed by labor or by capital, and show that automation displaces labor from some tasks while raising demand for labor in others through productivity effects and the creation of new tasks. Acemoglu and Restrepo (2019) warn against so-called so-so automation, which replaces workers without raising productivity enough to offset the displacement. Agrawal et al. (2018) apply a related logic to machine prediction, arguing that AI is best understood as a drop in the cost of prediction. We build on this framework but replace the homogeneous output of standard models with hit-driven, quality-differentiated creative goods, which changes both the adoption condition and the welfare analysis.

### 2.3 The Economics of Creative Goods

Creative goods have demand that is highly uncertain and concentrated among a few hits (Caves 2000). Rosen (1981) explained how small differences in talent can generate large differences in earnings when consumers can access the best performers at low cost. Waldfogel (2017) showed that digitization lowered the cost of producing and distributing music, books, and film and led to a large increase in the number of new products, many of which turned out to be commercially successful despite being unlikely ex ante. Aguiar and Waldfogel (2018) found that the quality of new music did not decline as the number of releases rose. Datta et al. (2018) showed that adopting a streaming service increased total music consumption substantially and broadened the variety of music consumed. These studies suggest that lower production costs, combined with uncertain demand, can expand creative markets rather than merely redistribute them, an insight that we formalize for generative AI.

### 2.4 Generative AI in Creative and Digital Markets

A rapidly growing literature studies generative AI in creative markets. On the supply side, Wu et al. (2026b) document that AI-generated tracks rose from less than 1% of weekly new releases on a major streaming platform in early 2024 to more than 40% by late 2025, but that only 0.1% of AI tracks reached 100,000 plays, compared with 1.0% of human tracks. Reimers and Waldfogel (2026) find that new book releases roughly tripled after large language models became available, while average usage per title fell. When a stock-image platform began admitting labeled AI images, the number of images rose by 78% and the number of sellers by 88%, and total sales grew by 39%, although purchases of human-made images fell and some human sellers left (Goldberg and Lam 2025). Zhou and Lee (2024) report that artists who adopted AI tools became more productive and received more favorable peer evaluations. In labor markets, Hui et al. (2024) find that the release of ChatGPT reduced the number of writing jobs on an online freelancing platform by 2% and monthly earnings by 5.2%, with somewhat larger effects after the release of image generators, and Demirci et al. (2025) find that job postings for writing and coding fell by 21% and those for image creation by 17%.

On the demand side, a consistent finding is that consumers often like AI content when they do not know its source but value it less once told. Friedrichsen et al. (2026) find that listeners slightly preferred AI-generated songs when provenance was hidden and lowered their willingness to pay after disclosure. Disclosure penalties also appear for creative writing (Raj et al. 2026), for social media engagement after TikTok introduced AI labels in 2023 (Carney et al. forthcoming), and for advertising, where Ghose et al. (2025) find that AI-generated advertisements raised click-through rates by up to 19% but that disclosing AI involvement cut click-through by 31.5%. The penalty is not universal, however. Lane et al. (2026) find that it is close to zero among U.K. buyers aged 18 to 34, and Conlon and Schwardmann (2026) find no penalty for AI-designed games in an experimental market.

Theoretical work has modeled several pieces of this picture. Zou et al. (2026) show that AI content of intermediate quality can congest recommendation systems and harm both consumers and professional creators, and that screening or labeling can restore welfare. Zhang and Zhang (2026) model generative AI as a supply shock that hollows out creators of middling quality. Taitler and Ben-Porat (2025) show that generative AI can erode the human-generated content on which it depends. Yao et al. (2024) model competition between humans and AI for attention as a contest. Chen et al. (2026) and Wu et al. (2026a) study platform labeling and creators' voluntary disclosure of AI use in equilibrium, and de Rassenfosse et al. (2024), Yang and Zhang (2025), and Gans (2026) analyze how intellectual property rules shape creative incentives. These models typically take the adoption decision as given or study a single platform. Our focus is different: we ask when and where firms adopt AI in the first place, and what follows for market size, the distribution of gains, and human employment. Section 4 adds to this work by analyzing labeling under free entry of AI creators, which yields a disclosure paradox, an explicit congestion threshold, and a divergence between platform and consumer incentives.

### 2.5 Positioning

Table 1 summarizes how our paper relates to the closest prior work. To our knowledge, it is the first to derive conditions under which a lower-quality technology tops a hit chart from an extreme-value model of chart competition, the first to compare the price and substitution elasticities of music and video markets to explain why AI expands one more than the other, and the first to combine cost-driven adoption, market structure, and consumer surplus in a single model of creative production. Our treatment of disclosure, by contrast, overlaps with existing models of credence goods and AI labeling, and we view it as a building block rather than a contribution in its own right.

**Table 1.** Positioning Relative to Closest Prior Work

| Stream | Representative studies | What they establish | What this paper adds |
| --- | --- | --- | --- |
| Task-based automation | Zeira (1998); Acemoglu and Restrepo (2018, 2019) | Automation displaces labor from tasks; productivity and new tasks offset | Hit-driven demand, credence attributes, and market structure; conditions for market expansion |
| Digitization of creative goods | Waldfogel (2017); Aguiar and Waldfogel (2018); Datta et al. (2018) | Lower costs raise variety and consumption without lowering quality | Formal portfolio and extreme-value model of AI hits |
| GenAI supply effects | Wu et al. (2026b); Goldberg and Lam (2025); Hui et al. (2024) | Large increases in AI output; mixed effects on human sellers | Elasticity conditions that predict when human revenue rises or falls |
| GenAI demand and disclosure | Ghose et al. (2025); Carney et al. (forthcoming); Lane et al. (2026) | AI authorship penalty, varying by audience | Sector and tier ordering of adoption from the penalty |
| Platforms and congestion | Yao et al. (2024); Zou et al. (2026); Zhang and Zhang (2026) | AI content can crowd out human creators and raise search costs | Welfare result and its no-congestion boundary |
| Competition and innovation | Arrow (1962); Gilbert and Newbery (1982); Aghion et al. (2005) | Replacement effect; preemption; inverted U | Application to AI adoption across music, advertising, and film |
| IT value and consumer surplus | Brynjolfsson (1993); Hitt and Brynjolfsson (1996) | IT gains accrue largely to consumers | Pass-through of AI cost savings in competitive creative markets |

## 3. Model

We build the model in steps. Section 3.1 states the adoption condition for a single creative task. Sections 3.2 and 3.3 add the hit-driven nature of creative demand, first from the point of view of a producer and then at the level of the market. Section 3.4 introduces disclosure and the value consumers place on human authorship, Section 3.5 allows free entry, and Section 3.6 derives predictions about which sectors and which workers are affected first. Sections 3.7 through 3.10 then turn from the question of when AI is adopted to the question of what adoption does: to the size of the market, to human performers in music and in video, to firms with different degrees of market power, and to the welfare of consumers and displaced workers. Proofs are in Appendix A.

### 3.1 The Adoption Condition

Consider a producer, which may be a record label, an advertising agency, or a brand, that makes one unit of creative output such as a recorded track or a commercial. The producer can use a human input, denoted *H*, or a generative AI input, denoted *A*, at unit costs *c~H~* and *c~A~*. We normalize the quality of human output to one and let AI output have quality θ ∈ (0, 1\]. Consumers value output of perceived quality θ at *V*(θ), where *V* is increasing and concave. For the moment we assume that consumers cannot tell who or what produced a work; Section 3.4 relaxes this assumption.

The producer chooses whichever input gives the larger value net of cost, and therefore adopts AI if and only if

$$
V(\theta) - c_A > V(1) - c_H \quad\Longleftrightarrow\quad \Delta c \equiv c_H - c_A > V(1) - V(\theta). \qquad (1)
$$

The left-hand side of the second inequality is the cost saving and the right-hand side is the value of the quality that is given up. It is convenient to define the lowest AI quality the producer will accept, θ\*, by *V*(θ\*) = *V*(1) − Δ*c*.

**Proposition 1 (Good Enough and Cheap).** (a) Whenever Δc > 0, AI is adopted for some θ < 1; adoption does not require AI to match human quality. (b) The quality threshold falls with the cost of AI: ∂θ\*/∂c~A~ = 1/V′(θ\*) > 0. (c) Holding θ fixed, a fall in c~A~ alone can move a task from human to AI production, whereas no increase in θ alone can do so when Δc ≤ 0.

Part (c) is the formal statement of our central claim. Capability is a necessary condition, but it is the relative price that moves the adoption frontier. The result is the task-based logic of Acemoglu and Restrepo (2018) applied to a single task whose quality is judged subjectively, and it captures the familiar pattern of disruptive innovation (Christensen 1997), in which an inferior but much cheaper product first wins the segments that care least about the quality gap.

### 3.2 Hits and the Value of Many Cheap Attempts

Demand for creative goods is notoriously hard to predict (Caves 2000). Suppose a producer has a budget *B*. A track made with input *j* ∈ {*H*, *A*} costs *F~j~* and becomes a hit, independently of other tracks, with probability *p~j~*. The budget buys *N~j~* = *B*/*F~j~* tracks, so the probability of at least one hit is

$$
P_j = 1 - (1 - p_j)^{B/F_j}. \qquad (2)
$$

**Proposition 2 (Many Cheap Draws).** The AI strategy yields a higher probability of at least one hit if and only if

$$
\frac{F_H}{F_A} > \frac{\ln(1 - p_H)}{\ln(1 - p_A)} \approx \frac{p_H}{p_A} \quad \text{for small } p_j. \qquad (3)
$$

The same condition, with the approximation exact, governs the expected number of hits, N~j~ p~j~.

The point of Proposition 2 is that AI does not have to be better track by track. Its cost advantage simply has to exceed its disadvantage in hit rate. A stylized example makes the magnitudes concrete. If a human-produced track costs 100 and succeeds with probability 1%, while an AI-produced track costs 1 and succeeds with probability 0.1%, a budget of 100 buys one human track with a 1% chance of a hit, or 100 AI tracks with a 1 − 0.999¹⁰⁰ ≈ 9.5% chance. Each AI track is ten times less likely to succeed, yet the AI strategy is roughly ten times more likely to produce a hit.

### 3.3 The Top of the Chart

We now move from a single producer to the market and ask when the top-ranked work on a chart is an AI work. Suppose that in a given period *M~H~* human tracks and *M~A~* AI tracks compete. Track *i* of type *j* has realized appeal *q~i~* = μ~j~ + ε~i~, where μ~j~ is the mean appeal of type *j* and ε~i~ is an idiosyncratic demand shock. The chart's No. 1 is the track with the highest realized appeal. One can think of recommendation algorithms and short-form video feeds as the selection mechanism that searches for this maximum, and of the dispersion of ε as a measure of how unpredictable demand is.

If ε follows a Gumbel distribution with scale σ~ε~, the probability that the No. 1 track is an AI work takes the familiar logit form,

$$
\Pr(\text{top is AI}) = \frac{M_A e^{\mu_A/\sigma_\varepsilon}}{M_A e^{\mu_A/\sigma_\varepsilon} + M_H e^{\mu_H/\sigma_\varepsilon}} = \left[1 + \frac{M_H}{M_A}\, e^{(\mu_H - \mu_A)/\sigma_\varepsilon}\right]^{-1}. \qquad (4)
$$

**Proposition 3 (Volume Can Beat Average Quality).** (a) The probability that the top track is an AI work rises with M~A~, even when μ~A~ < μ~H~. (b) An AI work is more likely than not to top the chart if and only if M~A~/M~H~ > exp\[(μ~H~ − μ~A~)/σ~ε~\]. (c) The volume of AI releases needed to offset a given quality gap falls as demand becomes less predictable (larger σ~ε~). (d) For arbitrary appeal distributions G~A~ and G~H~, the probability that the top track is an AI work tends to one as M~A~ → ∞ with M~H~ fixed if the upper end of the support of G~A~ is at least that of G~H~. If it is lower, the probability is bounded above by G~H~(q̄~A~)^M~H~^ < 1, where q̄~A~ is the upper end of the support of G~A~.

Proposition 3 links production cost to chart outcomes. Because the number of AI releases rises as their cost falls, cheaper production raises the AI share of top positions even if AI quality does not change at all. Part (d) clarifies what capability AI actually needs. It does not need a higher average than human work; it needs its best outputs to reach the region of the appeal distribution where hits occur. Once that threshold is crossed, volume decides the outcome. If it is not crossed, no amount of volume will put an AI track at No. 1.

### 3.4 Disclosure and the Value of Human Authorship

Suppose some consumers value human authorship for its own sake, and let π be the premium a consumer attaches to a work known to be made by a person. Whether a vocal was sung by a human is, for most listeners, a credence attribute (Darby and Karni 1973): it cannot be verified even after consumption. Consumers can therefore act on π only if provenance is disclosed. Let *d* ∈ \[0, 1\] be the share of consumers who learn the provenance of a work, which depends largely on a platform's labeling policy. The adoption condition (1) becomes

$$
\Delta c > \big[V(1) - V(\theta)\big] + d\,\pi, \qquad (5)
$$

and in the chart model disclosure lowers the effective mean appeal of AI tracks to μ~A~ − *d*π.

**Proposition 4 (Disclosure Prices Authenticity).** (a) The set of tasks for which AI is adopted shrinks as dπ rises. Without disclosure (d = 0), the authenticity premium has no effect on adoption, however large it is. (b) In the chart model, the probability that an AI work tops the chart falls with dπ, and the AI volume needed for an even chance rises by the factor exp(dπ/σ~ε~). (c) If some consumers regard AI provenance as a novelty, so that π < 0 for them, disclosure can increase adoption.

Proposition 4 makes platform design part of the adoption decision. A streaming service that does not label AI-assisted tracks sets *d* close to zero and thereby removes the one channel through which human authorship could earn a premium in the market, which is the lemons logic of Akerlof (1970) applied to provenance. Proposals for AI labels or separate AI charts can be understood as attempts to raise *d*. Part (c) is a reminder that the sign of the effect is itself an empirical matter. Section 4 asks when a platform should raise d once the supply of AI content responds to the label.

### 3.5 Free Entry and the Migration of Rents

Generative AI tools are sold to anyone at the same metered price, so entry into AI production is nearly free. Let *R* be the revenue from a hit and let *s*(*M~A~*) be the expected share of hits won by a single AI track; *s* falls as more AI tracks compete for the same attention, and in the Gumbel model it is proportional to 1/\[*M~A~* + *M~H~* e^(μ~H~\ −\ μ~A~)/σ~ε~^\]. Entry continues until the expected revenue of an AI track equals its cost:

$$
R \cdot s(M_A^{*}) = F_A. \qquad (6)
$$

**Proposition 5 (Rents Move to Complements).** (a) In a free-entry equilibrium, the expected profit from AI production is zero, and M~A~\* grows without bound as F~A~ → 0. (b) Producers who enter before M~A~ adjusts earn temporary quasi-rents. (c) The returns that remain accrue to inputs that stay scarce as M~A~ grows: consumer attention, curation and promotion that raise a track's effective appeal, intellectual property, and established relationships with fans.

Proposition 5 qualifies the first four results. The cost advantage of AI explains why AI production spreads, but it does not imply that AI producers earn lasting profits. As Agrawal et al. (2018) argue for any input whose price collapses, value migrates to the complements of cheap generation.

### 3.6 Which Sectors and Which Workers Come First

Condition (5) varies across sectors and, within a sector, across workers. Three sector characteristics matter. The first is the number of variants a work requires, *k*. Advertisers often need many versions of the same creative for different audiences, channels, and experiments; human production cost rises roughly in proportion to *k*, whereas AI cost rises slowly, so the effective cost gap is close to *k*(*c~H~* − *c~A~*). The second is duration, *T*. AI quality tends to fall as a work becomes longer and must remain internally consistent, for instance in keeping a character's face and voice stable across a two-hour film, so we write θ~s~ = θ(*T~s~*) with θ′ < 0. The third is the extent to which human presence is itself the product. In live performance and fan-oriented markets, consumers pay for a relationship with a person; π is large, and *d* is close to one because provenance is obvious.

Within a sector, workers differ in talent *t*. Following Rosen (1981), the value of a quality difference scales with audience size *S*(*t*), which rises steeply with talent, while the cost gap does not. The condition for automating the task performed by a worker of talent *t* is therefore

$$
\Delta c > S(t)\,\big[V(\theta_H(t)) - V(\theta)\big] + d\,\pi(t). \qquad (7)
$$

**Proposition 6 (Who Is Affected First).** (a) Across sectors, adoption is faster where variant counts are high, works are short, and human presence is not the product; the predicted order is advertising, recorded music, feature-film leads, and live performance. (b) Within a sector, AI substitutes first for lower- and middle-tier workers, whose quality is close to θ and whose audiences are small, and last for stars, whose audience scale and authenticity premium make the right-hand side of (7) large.

Exhibit 1 places the four sectors on the two dimensions of the adoption condition. The placement is qualitative and follows from Proposition 6 rather than from estimation.

![Exhibit 1 · Predicted generative AI adoption by sector (qualitative placement)](exhibit1.png)

*Note.* Sectors in the shaded region below the boundary satisfy the adoption condition.

### 3.7 Market Expansion or Business Stealing?

Propositions 1 through 6 describe when AI is adopted. They are silent on whether adoption shrinks the human segment of a market or enlarges the market as a whole. Because AI output differs perceptibly from human output, the two are imperfect substitutes, and it turns out that the degree of substitutability is exactly what decides between the two outcomes.

Consumers buy a composite of content, C, that aggregates human output H and AI output X with elasticity of substitution σ > 1 and quality weights a~H~ and a~A~:

$$
C = \Big[a_H^{1/\sigma} H^{(\sigma-1)/\sigma} + a_A^{1/\sigma} X^{(\sigma-1)/\sigma}\Big]^{\sigma/(\sigma-1)}, \qquad P = \big(a_H p_H^{1-\sigma} + a_A p_A^{1-\sigma}\big)^{1/(1-\sigma)}. \qquad (8)
$$

A low value of σ means that consumers regard AI and human content as different products, as they do when AI output sounds or looks noticeably different. Demand for the composite has constant price elasticity ε, so that C = κP^(−ε) and total spending is E = κP^(1−ε). The human segment receives the share s~H~ = a~H~ p~H~^(1−σ)/P^(1−σ) of spending, which gives

$$
E_H = s_H E = \kappa\, a_H\, p_H^{1-\sigma}\, P^{\sigma - \varepsilon}. \qquad (9)
$$

When AI enters or becomes cheaper, the price index P falls while the human price p~H~ stays where it was. Two forces then act on human revenue. A business-stealing effect, governed by σ, shifts spending from human to AI content. A market-expansion effect, governed by ε, raises total spending on content. The exponent σ − ε in (9) is the net of the two.

**Proposition 7 (Expansion versus Substitution).** Hold p~H~ fixed and let AI enter or become cheaper. (a) Consumer welfare rises. After entry the price index falls to P′/P = s~H~^(1/(σ−1)) < 1, where s~H~ is the post-entry human share, and the gain is larger the more AI content differs from human content (the smaller is σ). (b) The quantity of content consumed rises, and total spending rises if and only if ε > 1. (c) Human revenue rises if and only if ε > σ; after entry, E~H~′/E~H~ = s~H~^((σ−ε)/(σ−1)). (d) If human labor is a fixed share of the cost of human output, human employment at a given wage moves in the same direction as human revenue.

A numerical example shows how much hinges on the comparison of ε and σ. Suppose AI captures 10% of spending after entry (s~H~ = 0.9) and σ = 3. The price index falls by about 5%. If ε = 4, human revenue rises by about 5%; if ε = 2, it falls by about 5%. Consumers are better off in both cases, and only the sign of the effect on human workers changes.

Proposition 7 sharpens the market-expansion argument in two ways. The claim that cheaper AI makes consumers better off holds without further conditions, because they obtain more content at a lower price index. The stronger claim, that AI does not take work away from people, holds only where AI and human content are poor substitutes relative to the elasticity of overall demand. This connects back to Proposition 6. For lead actors, live performers, and star vocalists, σ is low because audiences value the human performance itself, and expansion is likely to dominate. For guide vocals, stock photography models, and library music, AI output is a close substitute, σ is high, and substitution is likely to dominate. Market expansion and job displacement are therefore not competing accounts of the same phenomenon. They are the same mechanism operating in segments with different values of σ, much as displacement and reinstatement coexist in Acemoglu and Restrepo (2019) and as business stealing accompanies entry in Mankiw and Whinston (1986).

Part (a) relies on an assumption worth making explicit: consumers can find what they want at no cost. Several recent models relax this assumption and show that a flood of low-quality AI content can congest search and recommendation, or erode the human contributions on which platforms depend, so that cheaper AI lowers consumer welfare (Taitler and Ben-Porat 2025, Zhang and Zhang 2026, Zou et al. 2026). In our framework, this amounts to adding to the price index a discovery cost that rises with total supply. Welfare then improves only if the price and variety gains in part (a) exceed the additional discovery cost, which makes platform curation and credible labeling complements to the welfare gain rather than separate concerns.

### 3.8 Music and Video: Two Channels

AI enters music and video markets through different channels, and the channels have opposite implications for human performers. In recorded music, AI can generate the entire product, including the vocal performance, so it enters mainly as a substitute product. In film and drama, AI cannot yet sustain a convincing lead performance over a long narrative, but it automates many surrounding tasks, such as visual effects, backgrounds, crowd scenes, and de-aging. There it lowers the cost of human-led production and acts mainly as a complement.

We capture this within the framework of Section 3.7. Let the unit cost of human-led output be p~H~ = w + c~O~, where w is the cost of the human performance and c~O~ is the cost of all other tasks. AI can lower p~A~, the price of AI substitute content, which we call the substitution channel, or it can lower c~O~ and thereby p~H~, which we call the complement channel. Let s~A~ = 1 − s~H~ denote the AI share of spending and H = E~H~/p~H~ the quantity of human-led output, which is proportional to performer employment when each work uses a fixed number of performers. Differentiating (9) yields

$$
d\ln H = \underbrace{-\big(\sigma s_A + \varepsilon s_H\big)\, d\ln p_H}_{\text{complement channel}} \;+\; \underbrace{(\sigma - \varepsilon)\, s_A\, d\ln p_A}_{\text{substitution channel}}. \qquad (10)
$$

**Proposition 8 (Same Technology, Different Markets).** (a) The complement channel always raises human-led output and performer employment. (b) The substitution channel lowers human-led output if and only if σ > ε. (c) Let g~H~ and g~A~ be the proportional reductions in p~H~ and p~A~ that AI brings about in a market. Performer employment rises if and only if (σs~A~ + εs~H~)g~H~ > (σ − ε)s~A~ g~A~. (d) Where AI mainly lowers the cost of human-led production (g~H~ ≥ g~A~), performer employment rises whatever the values of σ and ε. Where AI mainly supplies a substitute (g~A~ > g~H~), employment can fall, and a fall is more likely the closer consumers find AI content to its human counterpart.

Whether music and video actually lie on opposite sides of this condition is an empirical question, and direct estimates of σ and ε for AI versus human content do not yet exist. The available evidence, summarized in Table 2, nonetheless points in a consistent direction.

**Table 2.** Indirect Evidence on Substitution and Demand Elasticities

|  | Recorded music | Film and drama leads |
| --- | --- | --- |
| Main AI channel | Substitution: AI generates complete tracks, including vocals | Complement: AI automates effects, backgrounds, crowds, and de-aging; lead performances remain human |
| σ with provenance hidden | Likely high: listeners unaware of provenance rated AI songs about as highly as human songs (Friedrichsen et al. 2026) | Likely low: long-form coherence lowers effective AI quality, and audiences choose works by named performers |
| σ with provenance disclosed | Lower: disclosure reduced willingness to pay (Friedrichsen et al. 2026) | Provenance of a lead performance is usually obvious, so d is close to one |
| ε, overall demand | High: adopting streaming raised music consumption by roughly 43% in the long run (Datta et al. 2018) | No estimate for the AI case; effects operate mainly through more and cheaper human-led productions |

Read through Proposition 8, this evidence implies that AI works differently in the two markets. In film and drama, the complement channel dominates and lead performers are likely to gain. In recorded music with undisclosed provenance, the substitution channel dominates and σ is high, so vocalists whose work AI can imitate are likely to lose unless overall demand is very elastic. The music market can grow while demand for some human performers shrinks.

The final step connects disclosure to substitutability.

**Proposition 9 (Disclosure Lowers Substitutability).** Suppose a consumer chooses the human version of a work over the AI version when Δv + dπ~i~ + η~i~ > Δp, where Δp is the price gap, π~i~ is the consumer's authenticity premium with density g, and η~i~ is an idiosyncratic taste shock with density f. The sensitivity of the human share to the price gap is bounded above by sup f when d = 1 and equals the density of η alone when d = 0. Disclosure therefore cannot raise, and with dispersed premia it lowers, the maximum substitutability between human and AI versions.

Taken together, Propositions 8 and 9 have a policy implication. In music, labeling does more than inform consumers. By spreading out their valuations of human and AI versions, it lowers σ and moves the market toward the expansion side of the condition in Proposition 8. In video, where provenance is already visible, labeling changes little.

### 3.9 Market Structure and the Incentive to Adopt

Advertising production is fragmented, with many production houses bidding for each campaign, whereas film and television production and distribution are concentrated. We now ask whether market structure, holding fixed the quality and channel differences discussed above, affects the incentive to adopt AI. Under price competition the answer is yes, through the replacement effect of Arrow (1962), although the answer is not the same under every form of competition.

AI is a process innovation that lowers a firm's unit cost from c to c′ < c. Market demand Q(p) is strictly decreasing. Let p~m~(x) and π~m~(x) denote the monopoly price and profit at unit cost x. The cost reduction is non-drastic if p~m~(c′) ≥ c, so that a firm with cost c′ facing rivals with cost c cannot charge its unconstrained monopoly price. Adoption requires a fixed cost F.

**Proposition 10 (Competition and Adoption).** (a) Price competition. Under Bertrand competition with homogeneous output, as in procurement where producers bid for contracts, the gain from adoption is G~c~ = (c − c′)Q(c) for a non-drastic reduction and π~m~(c′) for a drastic one, whereas a monopolist gains G~m~ = π~m~(c′) − π~m~(c). In both cases G~c~ > G~m~, so for adoption costs F between G~m~ and G~c~ the competitive firm adopts and the monopolist does not. (b) Incumbent assets. If the monopolist also earns rents R on human assets that AI erodes, such as star contracts or catalogs tied to human performers, its gain falls to G~m~ − R, widening the gap. (c) Selection. Under free entry, competitive firms earn zero profit. Once rivals adopt and the price falls toward c′, a non-adopter earns negative margins and exits, so adoption in the competitive market is eventually complete whenever G~c~ ≥ F; a monopolist faces no such pressure. (d) Quantity competition. Under Cournot competition with linear inverse demand P = a − bQ and n symmetric firms, a firm's gain from a small cost reduction Δ is 2n(a − c)Δ/\[(n + 1)²b\], which declines in n; in this case the monopolist has the largest incentive per firm.

Proposition 10 supports the view that competition promotes AI adoption, but it also marks the limits of that view. The result holds when a cost advantage translates directly into market share, as in contract bidding, and when free entry weeds out firms that fail to adopt. Advertising production fits both conditions well. It fails when firms compete in quantities with limited business stealing, as in part (d), and the empirical literature on competition and innovation finds an inverted-U relationship (Aghion et al. 2005). Gilbert and Newbery (1982) show, moreover, that a monopolist may adopt early to preempt an entrant. Evidence from other technologies is broadly consistent with parts (a) through (c): import competition from China raised IT adoption and innovation among European firms (Bloom et al. 2016), and incumbents with market power have been found to delay technologies whose introduction disrupts existing operations (Holmes et al. 2012).

These results place generative AI squarely within the established theory of technology adoption. Since Griliches (1957) and Mansfield (1961), diffusion has been explained by the profitability of the new technology to the adopter, and the replacement effect adds that the same technology is worth less to a firm that already earns rents from the old one. Generative AI follows both patterns. What is distinctive about it is not the logic of adoption but the size and speed of the fall in cost, which make these long-standing predictions visible within months rather than decades.

Two caveats apply to the comparison between advertising and film. First, the comparison is confounded, because advertising differs from film not only in market structure but also in variant counts, length, and the importance of a human lead (Proposition 6), and a cross-industry pattern cannot separate these effects. Second, recorded music is also highly competitive at the level of individual releases, and AI uploads there are large, so music does not contradict the argument. A cleaner test would exploit variation in concentration within a single industry, for example across advertising markets with different numbers of competing production houses.

### 3.10 Who Captures the Gains?

The IT productivity paradox offers a useful precedent. Investment in information technology raised productivity and consumer surplus without raising firm profitability, because competition passed the gains on to buyers (Brynjolfsson 1993, Hitt and Brynjolfsson 1996). More generally, Nordhaus (2004) estimates that innovators capture only about 2% of the social returns to their innovations. We now show that generative AI in competitive creative markets follows the same pattern and state the conditions under which its spread raises total welfare.

A competitive industry faces demand Q(p). Each unit of output requires l units of human labor paid a wage w, whose next-best use is worth w~o~ ≤ w; the difference w − w~o~ is a rent, such as the premium earned by an established performer. AI replaces this labor at cost c~A~ per unit, so unit cost falls by c − c′ = wl − c~A~ > 0, and displaced workers move to their next-best use.

**Proposition 11 (Gains Pass to Consumers).** (a) Incidence. In long-run competitive equilibrium the price falls from c to c′. Consumer surplus rises by ΔCS = ∫ Q(p) dp over \[c′, c\], while producer profit is zero both before and after, so the entire gain accrues to consumers. Under monopoly with linear demand, only half of the cost reduction is passed through to the price. (b) Total welfare. Let L = (w − w~o~)lQ(c) be the rent lost by displaced workers. Total welfare changes by ΔW = ΔCS − L ≥ (w~o~ l − c~A~)Q(c), so welfare rises whenever c~A~ < w~o~ l, that is, whenever AI performs the task at less than the social opportunity cost of the labor it replaces. (c) Compensation. When ΔW > 0, consumers' gain exceeds displaced workers' loss, so there exists a transfer that leaves everyone better off; without such a transfer, the change is not a Pareto improvement. (d) So-so automation. If w~o~ l < c~A~ < wl, firms adopt AI because it is privately cheaper, yet total welfare can fall, because part of the private saving is a transfer from workers rather than a saving of real resources.

Proposition 11 supports the claim that AI benefits society, subject to three conditions. First, competition must pass the cost reduction through to consumers, which, by part (a) and Proposition 10, is more likely in contested markets such as advertising production than in concentrated ones. Second, the cost saving must reflect real resources rather than a transfer of workers' rents; part (d) is the so-so automation case of Acemoglu and Restrepo (2019), in which adoption is privately profitable but socially weak. Third, the gain is a potential rather than an actual Pareto improvement: society is better off in aggregate, but displaced workers share in the gain only if some of the surplus reaches them through retraining, transfers, or new tasks. Two further qualifications apply. If AI services are supplied by a small number of providers with market power, the price of AI exceeds its resource cost and the providers capture part of the gain. And if AI content congests discovery (Section 3.7), the consumer gain in part (a) must be measured net of higher search costs. Because the consumer gains from digital goods are large and largely missing from GDP (Brynjolfsson et al. 2019), the gains from generative AI are also likely to be undercounted in output statistics.

## 4. Disclosure Labels on a Congested Platform

Proposition 4 treats the share of informed consumers, d, as a policy choice and the number of AI works as given. On a streaming platform neither is innocuous. The platform decides whether to label, and the number of AI works is set by free entry: anyone can upload a track generated for a few cents, so AI creators keep entering until the expected revenue of one more track just covers its cost. A label lowers the appeal of AI tracks to informed consumers and therefore changes the entry margin itself. This section builds a self-contained model of that interaction. It reuses π for the authenticity premium and F for the cost of an AI release, but its notation is otherwise independent of Section 3. We show that a label always raises the revenue of human creators by the factor e^π^, that its effect on consumers depends on attention congestion, and that a platform paid by engagement labels less than its consumers would like. We then relax the logit and congestion assumptions, let the platform design its recommender strategically, and calibrate the model to current AI prices and streaming payouts.

### 4.1 Catalog, Consumers, and Labels

A platform hosts a catalog of N = M~H~ + M~A~ tracks. The M~H~ human tracks are fixed in the period we study. AI tracks are supplied by a large pool of potential creators, each of whom can upload one track at cost F, which includes the cost of generation and of preparing the track for distribution. The number of AI tracks, M~A~, is determined by free entry.

A unit mass of consumers each chooses one track or the outside option. The utility of consumer n from track i of type j ∈ {H, A} is

$$
u_{ni} = \mu_j - \pi \cdot \mathbf{1}\{j = A\} - \gamma \ln N + \varepsilon_{ni}, \qquad u_{n0} = \varepsilon_{n0}, \qquad (11)
$$

where μ~j~ is the mean appeal of type j, π > 0 is the authenticity premium, the loss a consumer suffers from consuming an AI track rather than an otherwise identical human one, and the ε terms are independent draws from a standard Gumbel distribution. The term γ ln N, with γ ∈ \[0, 1), captures attention congestion. As the catalog grows, recommendations become less precise and search more costly, so the effective appeal of each track falls. With γ = 0 the catalog can grow without diluting attention; with γ close to one, adding tracks barely raises the value of the catalog. The restriction γ < 1 ensures that more variety still has some value.

The platform chooses a labeling policy L ∈ {0, 1}. With a label (L = 1), consumers know which tracks are AI-generated and choose on the basis of their true utility (11). Without a label (L = 0), provenance is not salient; consumers choose on the basis of v~ni~ = μ~j~ − γ ln N + ε~ni~ but experience u~ni~. This reflects the credence nature of provenance and the experimental finding that listeners do not discount AI music unless told (Friedrichsen et al. 2026). Section 4.9 shows that the results survive when unlabeled consumers instead form rational expectations about the AI share of the catalog. We evaluate consumer welfare by experienced utility, that is, by consumers' informed preferences.

Each stream pays the creator a fixed amount ρ, as in pro-rata payout schemes. The platform earns a margin on each stream, so its revenue is proportional to total streams S; this captures advertising-supported and engagement-driven business models. To simplify notation, let H = e^μ~H~^, A = e^μ~A~^, K = M~H~ H, and a~L~ = A e^−πL^, the appeal weight of an AI track as perceived by consumers under policy L. We maintain the following assumption, which guarantees that some AI tracks enter under either policy.

**Assumption 1.** ρAe^−π^ > F(K + M~H~^γ^).

### 4.2 Equilibrium

Given the catalog, the share of consumers choosing an AI track under policy L is a~L~ N^−γ^/(1 + I~L~), where

$$
I_L = N^{-\gamma}\,\big(K + M_A\, a_L\big) \qquad (12)
$$

is the perceived inclusive value of the catalog. Free entry requires that the revenue of an AI track equal its cost, ρ a~L~ N^−γ^/(1 + I~L~) = F.

**Lemma 1 (Equilibrium).** Under either policy L there is a unique free-entry equilibrium. The catalog size N~L~ solves

$$
N_L + \frac{K + N_L^{\gamma}}{a_L} = \frac{\rho}{F} + M_H. \qquad (13)
$$

In equilibrium, (i) each AI track is chosen by a share F/ρ of consumers, so the AI share of consumption is s~A,L~ = M~A,L~F/ρ; (ii) 1 + I~L~ = ρa~L~ N~L~^−γ^/F; (iii) the total revenue of human creators is R~H,L~ = KF/a~L~; and (iv) the label reduces entry: N~1~ < N~0~ and s~A,1~ < s~A,0~.

The lemma contains the mechanism behind every result that follows. Free entry fixes the share of consumers that each AI track must attract to break even, F/ρ. Because the logit share of an AI track is its appeal relative to the inclusive value, pinning down the share pins down the inclusive value itself, as part (ii) shows: the value of the whole catalog adjusts to the perceived appeal of the marginal AI work. Anything that lowers that perceived appeal, such as a label, lowers the value of the market one for one.

### 4.3 Labels Protect Human Creators

**Proposition 12 (Labels Protect Human Creators).** Labeling multiplies the total revenue of human creators by e^π^: R~H,1~/R~H,0~ = e^π^. The ratio does not depend on the cost of AI, the size of the human catalog, or the degree of congestion. In its effect on human creators, a label is equivalent to raising the cost of an AI upload from F to Fe^π^. The label also reduces the number of AI tracks and the AI share of consumption.

The result follows directly from Lemma 1(iii). Human revenue equals KF/a~L~: it rises with the cost of AI and falls with the perceived appeal of AI, because both determine how crowded the market becomes. A label reduces perceived AI appeal by the factor e^−π^, which is exactly what an increase in entry cost by the factor e^π^ would do. The proposition also implies that labels become more valuable to human creators in absolute terms precisely when AI is cheap and human revenue is low, since human revenue under either regime is proportional to F.

### 4.4 The Disclosure Paradox

Let W~L~ denote consumer welfare under policy L. Using the standard logit welfare formula and correcting for the gap between perceived and experienced utility,

$$
W_0 = \ln(1 + I_0) - \pi\, s_{A,0}, \qquad W_1 = \ln(1 + I_1). \qquad (14)
$$

Without a label, consumers choose as if AI tracks were as good as human ones, and they bear the premium π on the share of consumption that turns out to be AI. With a label, choices are informed and there is no correction. Combining (14) with Lemma 1(ii) gives the identity

$$
W_0 - W_1 = \pi\,\big(1 - s_{A,0}\big) - \gamma \ln\frac{N_0}{N_1}. \qquad (15)
$$

The first term is the cost of the label and the second its benefit.

**Proposition 13 (Disclosure Paradox).** Without congestion (γ = 0), labeling lowers consumer welfare by π(1 − s~A,0~) > 0 and reduces total streams, even though every consumer dislikes AI content.

The proposition is counterintuitive because the label gives consumers information that, taken by itself, they would want. The resolution lies in the supply response. When provenance is labeled, AI tracks become less attractive, fewer of them enter, and entry stops only when the catalog's inclusive value has fallen by exactly the factor e^−π^. Every consumer therefore loses π in utility terms, the same loss she would have suffered had she consumed nothing but AI tracks without knowing it. Without the label, she suffers π only on the fraction s~A,0~ of her consumption that is AI. The difference, π times the share of consumption that goes to human tracks or the outside option, is the welfare cost of the label. In short, labeling replaces a loss that consumers bear only on AI content with a loss they bear on the whole market.

### 4.5 Congestion and Cheap AI

With congestion, the label has a second effect. By deterring entry, it shrinks the catalog and relieves the crowding of attention, which is the second term in (15). Whether this benefit outweighs the cost depends on the cost of AI. As AI becomes cheaper, the AI share of consumption approaches one, so the cost of the label, π(1 − s~A,0~), shrinks; at the same time the catalog grows, and the congestion relief from deterring entry shrinks as well. The question is which falls faster.

**Proposition 14 (When Labels Help Consumers).** Let γ ∈ (0, 1) and define

$$
\gamma^*(\pi) = \frac{\pi}{e^{\pi} - 1}. \qquad (16)
$$

If γ > γ\*(π), labeling raises consumer welfare for all sufficiently small F. If γ < γ\*(π), labeling lowers consumer welfare for all sufficiently small F. The threshold γ\*(π) lies in (0, 1), is decreasing in π, tends to one as π → 0, and tends to zero as π → ∞.

The threshold has an intuitive interpretation. The stronger consumers' preference for human work, the more a label deters AI entry, and therefore the more congestion relief it delivers; a smaller degree of congestion then suffices for the label to pay off. When the premium is small, labels deter little entry and help consumers only if congestion is nearly total. Proposition 14 describes the limit of cheap AI, which is the policy-relevant direction given the rapid fall in generation costs. For intermediate costs, identity (15) gives the exact condition, and the sign can change as costs fall; Section 4.7 illustrates this numerically.

### 4.6 Platform Incentives

We now ask whether a platform left to itself would choose the policy that consumers prefer. Total streams under policy L equal S~L~ = 1 − FN~L~^γ^/(ρa~L~).

**Proposition 15 (Platforms Under-Label).** (a) The platform prefers to label if and only if γ ln(N~0~/N~1~) > π, whereas consumers prefer a label if and only if γ ln(N~0~/N~1~) > π(1 − s~A,0~). Hence whenever the platform labels, consumers benefit. (b) There is a region, π(1 − s~A,0~) < γ ln(N~0~/N~1~) < π, in which consumers would gain from a label that the platform does not provide. The width of this region is πs~A,0~, the authenticity premium times the AI share of consumption, and it grows as AI becomes cheaper. (c) As F → 0, the platform never labels. If γ > γ\*(π), consumers nevertheless prefer a label. (d) Human creators always gain from a label.

The platform's incentive differs from that of consumers because the platform cares about engagement, not about the quality of what is consumed. Undisclosed AI consumption generates streams, and the platform does not bear the authenticity loss that consumers suffer on those streams. The wedge is therefore exactly the authenticity loss on undisclosed AI consumption, πs~A,0~. As AI grows cheaper and its share of consumption rises, the wedge widens, so the platform's reluctance to label is greatest precisely when, under sufficient congestion, labels would benefit consumers most. Human creators, who always gain, are natural advocates for labels, while the platform's private interest pulls in the opposite direction. If the platform could capture consumer surplus fully, for example through subscription pricing that extracts consumers' willingness to pay, its incentives would align with consumers' rather than with engagement; the wedge we identify is thus a property of engagement-based monetization.

### 4.7 A Numerical Illustration

Table 3 illustrates the results for a catalog of 50 human tracks with H = A = ρ = 1 and an authenticity premium of π = 1, for which γ\* ≈ 0.58. Three patterns stand out. Human revenue rises by the factor e ≈ 2.72 in every row, as Proposition 12 requires. Without congestion, the label lowers welfare and total streams, as Proposition 13 requires. With strong congestion (γ = 0.8 > γ\*), the label raises welfare substantially, even though it lowers streams by a large margin; this is the region in which the platform and its consumers disagree. The table also shows that welfare differences shrink as AI becomes very cheap, because the AI share of consumption approaches one under both regimes. The sign of the effect, however, is governed by the comparison of γ with γ\*.

**Table 3.** Effects of Labeling in the Free-Entry Equilibrium (π = 1, M~H~ = 50)

| Congestion γ | AI upload cost F | AI tracks, no label → label | AI share of consumption | Change in consumer welfare | Human revenue | Total streams |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.001 | 949 → 861 | 0.949 → 0.861 | −0.051 | ×2.72 | 0.999 → 0.997 |
| 0.4 | 0.001 | 934 → 823 | 0.934 → 0.823 | −0.018 | ×2.72 | 0.984 → 0.959 |
| 0.8 | 0.001 | 742 → 463 | 0.742 → 0.463 | +0.088 | ×2.72 | 0.792 → 0.599 |
| 0 | 0.00001 | 99,949 → 99,861 | 0.999 → 0.999 | −0.0005 | ×2.72 | 1.000 → 1.000 |
| 0.4 | 0.00001 | 99,850 → 99,593 | 0.999 → 0.996 | −0.0005 | ×2.72 | 0.999 → 0.997 |
| 0.8 | 0.00001 | 90,697 → 77,650 | 0.907 → 0.776 | +0.031 | ×2.72 | 0.908 → 0.778 |

*Note.* Welfare is measured in logit utility units per consumer. H = A = ρ = 1. Replication code is in the repository folder planA~model~.

At intermediate costs the sign of the welfare effect can differ from its limiting value. For example, with π = 1 and γ = 0.4, slightly below γ\*, the label raises welfare when AI is relatively expensive and only a few AI tracks have entered, but lowers it once AI becomes cheap. Identity (15) gives the exact condition in every case.

### 4.8 Heterogeneous Consumers and Partial Labels

The main model assumes that all consumers share the same premium and that the label reaches everyone. We relax both assumptions numerically. A fraction λ of consumers have premium π and the rest are indifferent to provenance, and a label reaches a fraction d ∈ \[0, 1\] of the former, so that d can be read as the prominence of the label. With two consumer groups the equilibrium no longer has a closed form, and we solve it numerically on a grid of 108 parameter configurations (π ∈ {0.3, 1, 2}, λ ∈ {0.2, 0.5, 0.8}, γ ∈ {0, 0.3, 0.6, 0.9}, and three values of F) and 21 values of d. In every configuration, human revenue increases with d; without congestion, consumer welfare decreases with d; and the platform's preferred label coverage never exceeds the coverage that maximizes consumer welfare. In three configurations the consumer-optimal coverage is interior, which suggests that a partial or less prominent label can sometimes outperform both extremes.

### 4.9 Rational Expectations without Labels

In the main model, unlabeled consumers do not discount AI content. Suppose instead that they know the share φ = M~A~/N of AI tracks in the catalog and discount every unlabeled track by the expected loss πφ. This uniform discount scales the appeal of all tracks by the same factor and so leaves the free-entry logic intact. Human revenue without a label is still KF/A, so the ratio in Proposition 12 remains exactly e^π^. Numerically, across twelve combinations of π and γ, the label lowers consumer welfare whenever γ = 0, and its effect for small F has the sign predicted by the threshold γ\*. Our conclusions therefore do not rest on consumer naiveté.

### 4.10 Alternative Instruments

Because a label affects human creators in the same way as a higher upload cost, it is natural to compare it with a per-upload fee, which raises the cost of AI entry from F to F + τ without changing what consumers know. A fee of τ = F(e^π^ − 1) delivers the same human revenue as a label, raises revenue for the platform that can be rebated or used for curation, and relieves congestion. Unlike a label, however, it does not let consumers avoid AI content they dislike. A full comparison of labels, fees, and curation is a natural direction for future work.

### 4.11 Relaxing IIA: Nested Logit

The sharp form of Lemma 1 relies on the independence of irrelevant alternatives. A natural concern is that AI tracks are closer substitutes for one another than for human tracks, for instance because they share a recognizable sound. We therefore place human and AI tracks in separate nests with dissimilarity parameter λ ∈ (0, 1\], where λ = 1 recovers the logit model and smaller values mean that tracks within a nest are closer substitutes. Let K~λ~ = M~H~^λ^ H. The perceived inclusive value becomes I~L~ = N^−γ^(K~λ~ + M~A~^λ^ a~L~), each AI track still attracts the share F/ρ in equilibrium, and free entry gives

$$
M_A + \frac{M_A^{1-\lambda}\,\big(N^{\gamma} + K_\lambda\big)}{a_L} = \frac{\rho}{F}. \qquad (17)
$$

Define the congestion relief from labeling as

$$
\Gamma \equiv (1 - \lambda)\ln\frac{M_{A,0}}{M_{A,1}} + \gamma \ln\frac{N_0}{N_1}. \qquad (18)
$$

**Proposition 16 (Nested Logit).** (a) Consumer welfare satisfies W~0~ − W~1~ = π(1 − s~A,0~) − Γ, and the platform labels if and only if Γ > π. The platform-consumer wedge therefore remains exactly πs~A,0~. (b) Labeling raises human revenue, by the factor e^π^(M~A,1~/M~A,0~)^1−λ^, which lies between one and e^π^ and tends to e^π^ as F → 0. (c) If γ < λ, then for all sufficiently small F labeling raises consumer welfare if γ + (1 − λ) > γ\*(π) and lowers it if γ + (1 − λ) < γ\*(π).

Nesting therefore does not overturn the analysis; it adds to effective congestion. When AI tracks are close substitutes for one another, an additional AI track adds little variety, so deterring AI entry costs consumers less, exactly as when attention is congested. The threshold result of Proposition 14 holds with the effective congestion elasticity γ + (1 − λ) in place of γ. One implication is that the disclosure paradox of Proposition 13 is a property of the benchmark in which neither congestion nor within-nest similarity is present. With sufficiently strong nesting, labels can benefit consumers even without attention congestion. We verified the identities in Proposition 16 and the threshold in part (c) numerically in 1,068 parameter configurations.

### 4.12 A Microfounded Model of Recommendation

The congestion term γ ln N is a reduced form. We now replace it with an explicit model of recommendation. Each consumer considers a slate of k tracks rather than the whole catalog. With probability q the recommender is informed and the slate contains the k tracks the consumer would like most, so her choice coincides with a choice from the full catalog; with probability 1 − q the slate is drawn without regard to her tastes, in proportion to the composition of the catalog. The parameter q measures recommendation precision and k measures attention capacity. There is no reduced-form congestion term: crowding arises only because an uninformed slate cannot exploit the variety of a larger catalog. Writing Σ~L~ = K + M~A~ a~L~ for the full-catalog inclusive value, the share of an AI track is q a~L~/(1 + Σ~L~) + (1 − q)(k/N)a~L~/(1 + (k/N)Σ~L~), and consumer welfare without a label is

$$
W_0 = q\ln(1 + \Sigma_0) + (1 - q)\ln\big(1 + \tfrac{k}{N_0}\Sigma_0\big) - \pi\, s_{A,0}, \qquad (19)
$$

with the same expression, without the last term, under a label. When q = 1 the model reduces to the logit model without congestion, so Proposition 13 applies.

Let p~0~ = kA/(1 + kA) and p~1~ = kAe^−π^/(1 + kAe^−π^) be the probabilities that a consumer facing an uninformed slate of AI tracks streams one, without and with a label, and define

$$
h(\pi, k) = \ln\frac{1 - p_0}{1 - p_1} + \pi p_0 - (p_0 - p_1). \qquad (20)
$$

**Proposition 17 (Recommendation Precision).** As F → 0, the welfare effect of labeling converges to

$$
\lim_{F\to 0}\,(W_1 - W_0) = q\ln\frac{q + (1 - q)p_1}{q + (1 - q)p_0} + (1 - q)\Big[\ln\frac{1 - p_0}{1 - p_1} + \pi p_0\Big]. \qquad (21)
$$

(a) The limit is positive when q = 0 and zero when q = 1. (b) If h(π, k) < 0, there is a unique precision threshold q\* ∈ (0, 1) such that, when AI is cheap, labeling raises consumer welfare if q < q\* and lowers it if q > q\*. If h(π, k) ≥ 0, labeling raises consumer welfare for every q < 1. (c) As F → 0, labeling lowers total streams by (1 − q)(p~0~ − p~1~), so an engagement-driven platform does not label.

The microfounded model confirms the logic of the reduced form and sharpens its interpretation. Recommendation precision plays the role of one minus the congestion elasticity: when the recommender reliably surfaces what each consumer likes, a larger catalog is valuable and labels mainly destroy variety; when recommendations are imprecise, many consumers face slates that a flood of AI content has diluted, and a label lets them steer toward human tracks or away from the platform. The model also removes one weakness of the reduced form. In the reduced form, welfare effects vanish as AI becomes very cheap, whereas here they converge to the nonzero limit (21). For example, with π = 1 the threshold q\* is 0.29 when consumers consider one track at a time, 0.39 with a slate of five, and 0.41 with a slate of twenty; with π = 2 and a single-track slate, h > 0 and labels benefit consumers at any precision below one. In 162 configurations with intermediate costs, human revenue always rose with labeling, and whenever labeling raised streams it also raised consumer welfare, so the qualitative content of Propositions 12 and 15 carries over.

These results also give the congestion elasticity a measurable counterpart. Platforms know how often consumers engage with algorithmically personalized slates rather than generic ones and how accurately their recommenders predict engagement, so q, and with it the welfare case for labeling, can be estimated from data that platforms already hold.

### 4.13 Strategic Recommendation

So far the recommender has been either neutral or exogenously imprecise. In practice the platform designs it, and an engagement-driven platform may tilt rankings toward the content that keeps consumers streaming. We model this by letting the platform choose a ranking tilt τ for AI tracks. Promoting AI tracks (τ > 0) raises their exposure and so multiplies their choice weight by e^τ^, while demoting them (τ < 0) does the reverse. Consistent with evidence that ranking position shifts choices without changing what consumers get from a product (Ursu 2018), the tilt affects choices but not experienced utility. The perceived log-appeal of an AI track is then x = ln A − πL + τ, and its experienced log-appeal remains x~t~ = ln A − π. Lemma 1 continues to hold with a~L~ replaced by e^x^, and consumer welfare becomes

$$
W(x) = \ln\big(1 + I(x)\big) - (x - x_t)\, s_A(x). \qquad (22)
$$

**Proposition 18 (Labels and Rankings Are Substitutes).** All equilibrium outcomes, including catalog size, the AI share of consumption, total streams, human revenue, and consumer welfare, depend on the label and the ranking tilt only through x = ln A − πL + τ. A label is therefore equivalent to demoting AI tracks by π in the ranking, and a platform that promotes AI tracks by τ = π fully undoes a label.

**Proposition 19 (Engagement-Optimal versus Consumer-Optimal Ranking).** (a) Total streams increase in x whenever Ae^τ−πL^ ≥ γH, so a platform that maximizes engagement and faces no constraint on its ranking promotes AI tracks and does not label. (b) An interior consumer-optimal x\* satisfies

$$
x^* - x_t = 1 + \gamma N^{\gamma-1} e^{-x^*} - \frac{\gamma\rho}{F N}. \qquad (23)
$$

Without congestion, x\* = x~t~ + 1 is the unique optimum. As F → 0, x\* − x~t~ → 1 − γ. (c) Suppose steering is costly, with cost κτ²/2 subtracted from the platform's payoff, for instance because visibly skewed recommendations erode trust. At an optimum where streams are locally concave in x, a label mandate lowers x by πκ/(κ − S′′(x)), which is less than π. The platform offsets the fraction −S′′/(κ − S′′) of the label through its recommender, and the offset becomes complete as κ → 0. Accordingly, the gain in human revenue from a mandate falls short of e^π^.

Three insights emerge. First, disclosure and ranking are two levers on the same quantity, the appeal of AI content as perceived by consumers, so the effect of a label cannot be assessed without knowing what the recommender does. Second, the consumer-optimal ranking is not neutral. Under free entry with a fixed payout per stream, an additional AI track creates variety that its creator does not capture, so consumers benefit from a modest promotion of AI tracks above their experienced appeal, by 1 − γ in logit units when AI is cheap. Congestion erodes this variety benefit and pushes the optimal promotion toward zero. The engagement-driven platform, however, promotes AI beyond this point, because it does not internalize the authenticity loss on the additional AI consumption. The best policy combines disclosure with a calibrated ranking: a label together with a promotion of 1 − γ, or equivalently no label together with a demotion of π − (1 − γ). Third, a label mandate is only partly effective when the platform controls the ranking. The platform offsets part of the mandate by promoting the AI tracks it labels, and the offset grows as steering becomes less costly.

Numerically, with γ = 0.4 and very cheap AI, the share of a mandate that the platform offsets ranges from under 1% when steering is expensive (κ = 0.1) to 20% for π = 0.5 and 31% for π = 2 when steering is cheap (κ = 0.001). Correspondingly, the gain in human revenue from the mandate falls from e² ≈ 7.4 to about 4.0 when π = 2. Across 54 configurations, the offset share always lay strictly between zero and one. Two caveats apply to part (b). When AI is relatively expensive and congestion is strong, consumers may prefer the smallest AI presence compatible with entry rather than the interior optimum in (23), and welfare can have more than one local maximum. As AI becomes cheap, the interior optimum becomes global and converges to x~t~ + 1 − γ, which we confirmed numerically.

### 4.14 Calibration with Market Data

A natural question is whether π, γ, and q lie in the region where the results bite. Public data cannot estimate these parameters with the precision of a structural exercise, but they constrain the model enough to locate the market. Table 4 lists the inputs. The script calibration.py in the companion code reproduces every number in this section.

**Table 4.** Market inputs (late 2026)

| Quantity | Value | Source |
| --- | --- | --- |
| Suno Pro price | $10 per month for 2,500 credits | Suno (2026) |
| Credits per full song | 5 | Suno (2026) |
| Generation cost per song | about $0.02 | derived |
| Pro download cap (from Sept. 2026) | 20 songs per month | Suno (2026) |
| Cost per releasable song | about $0.50 | derived |
| Average payout per stream, ρ | $0.003–0.005 | industry estimates |
| Royalty threshold | 1,000 streams per 12 months | Spotify (2023) |
| Global on-demand audio streams, 2025 | 5.1 trillion (+9.6%) | Luminate (2026) |
| Catalog size, 2024 → 2025 | 202M → 253M tracks | Luminate (2026) |
| Tracks with ≤ 1,000 streams, 2025 | 88% | Luminate (2026) |
| Disclosure effect on click-through | −31.5% | Ghose et al. (2025) |

Entry cost. Suno's Pro plan costs $10 per month for 2,500 credits, and a full song uses 5 credits, so generating a song costs about $0.02. From September 2026 the plan allows 20 downloads per month, which raises the cost of a song that can actually be released to about $0.50. Industry estimates put Spotify's average payout at $0.003–0.005 per stream. The break-even audience of an AI track, F/ρ, is therefore 4–7 streams at generation cost and 100–167 streams at the download-capped cost. Both are far below the 1,000 streams per year that a track has needed since April 2024 to earn any recorded royalty on Spotify. Money is not what limits AI entry. The royalty threshold and listener attention are.

Mapping to the model. In the model F is measured relative to the revenue of the whole market. Global on-demand audio streams reached 5.1 trillion in 2025, so F/ρ as a share of all streams is about 10^−12^ at generation cost and 2.5 × 10^−11^ at the capped cost. Even the royalty threshold is only 2 × 10^−10^ of the market. A homogeneous free-entry model would support on the order of 10^12^ tracks, against an actual catalog of 253 million. The market is therefore deep in the F → 0 regime of Propositions 14, 15, and 17. The same gap, together with the fact that 88% of tracks received 1,000 streams or fewer in 2025, shows that appeal is highly dispersed. The homogeneous-appeal model is a device for signing effects, not for matching the stream distribution.

The label premium π. The closest causal estimate is Ghose et al. (2025), who find that disclosing AI generation lowers the click-through of AI-generated ads by 31.5%. For small shares the logit ratio of choice probabilities is e^−π^, so π = −ln(1 − 0.315) ≈ 0.38. Lane et al. (2026) find almost no penalty among listeners aged 18–34, so we treat 0.38 as an upper value and also report π = 0.1 and 0.2.

The congestion elasticity γ. Only the response of total consumption to catalog size identifies γ, because relative shares do not depend on it. Between 2024 and 2025 the catalog grew from 202 to 253 million tracks (a log change of 0.225), while streams grew 9.6% (a log change of 0.092). When the outside option is chosen rarely, the model gives d ln(streams per user) ≈ (1 − γ) d ln N. Ignoring user growth this yields γ ≈ 0.59. Netting out user growth of 5% or 10% raises it to 0.81 or 1.02. Two biases pull in opposite directions. New tracks have lower appeal than the existing catalog, so the effective increase in N is smaller than the count suggests, which overstates γ. Growth in users and listening time unrelated to the catalog understates γ. The aggregate data bound γ roughly between 0.6 and 1 but cannot pin it down.

**Table 5.** Implied thresholds

| π | γ\* (Prop. 14) | Human revenue ratio e^π^ | q\*, k = 1 | q\*, k = 5 | q\*, k = 20 |
| --- | --- | --- | --- | --- | --- |
| 0.10 | 0.95 | 1.11 | 0.03 | 0.04 | 0.05 |
| 0.20 | 0.90 | 1.22 | 0.05 | 0.08 | 0.09 |
| 0.38 | 0.82 | 1.46 | 0.10 | 0.15 | 0.17 |

Implications. At π = 0.38 the consumer threshold of Proposition 14 is γ\* = 0.82, inside the plausible range for γ. Public data therefore cannot sign the consumer-welfare effect of a label. We read this as a finding rather than a failure, because it names the single number a platform experiment has to deliver. In the recommender model, labels raise limit welfare only if precision q is below 0.10–0.17. Modern recommenders are almost certainly more precise than that, which points toward the disclosure paradox on the consumer side.

**Table 6.** Consumer welfare change from a label, W₁ − W₀, as the entry cost falls (π = 0.38)

| F (share of market revenue) | γ = 0.59 | γ = 0.82 | γ = 0.95 |
| --- | --- | --- | --- |
| 10^−3^ | −1.0 × 10^−2^ | +1.8 × 10^−3^ | +1.7 × 10^−2^ |
| 10^−7^ | −1.4 × 10^−4^ | +3.1 × 10^−5^ | +1.2 × 10^−2^ |
| 10^−11^ | −3.3 × 10^−6^ | +1.3 × 10^−6^ | +9.7 × 10^−3^ |

*Note.* Binary model of Section 4.1 with M~H~ = 50. The human revenue ratio equals 1.46 in every cell. Market values of F lie between 10^−12^ and 10^−10^.

Two conclusions survive the uncertainty about γ and q. First, the human revenue effect of Proposition 12 is e^π^ ≈ 1.46, and between 1 and 1.46 under nested demand (Proposition 16). Second, at market-scale entry costs the consumer effect of a label is small in every case. When γ is well below 1, both terms of the welfare identity vanish and W₁ − W₀ is of order 10^−6^. When γ is close to 1, convergence is slow and the gain stays near 0.01. Cheap AI thus turns a label into something close to a pure transfer: human creators gain up to 46% in revenue at a consumer cost that is at most a fraction of a percent of the inclusive value. Proposition 15 adds that an engagement-maximizing platform will not adopt such a label voluntarily in this regime.

An estimation design. With platform microdata each parameter has a clean source of variation. (i) π: a staggered rollout of AI labels across markets or catalogs. Within a playlist or slate, the jump in ln(s~labeled~ / s~unlabeled~) for comparable AI tracks estimates −π. (ii) γ: exogenous shocks to catalog size, such as mass removals of spam tracks or region-specific licensing changes. The response of listening per user to the shock, holding the user base fixed, estimates 1 − γ. (iii) q: randomized exploration slots. Comparing choices from algorithmic slates with choices from randomly drawn slates recovers the share of slates that the recommender fills with the consumer's top tracks. These designs need data only the platforms hold, which is a further reason for regulators to require access for researchers.

## 5. Evidence from Korea

This section uses the Korean case to show how the propositions map onto observed events. We stress at the outset that the evidence is illustrative. The descriptive facts in Sections 5.1 and 5.4 come from press reports, and we report no figures beyond those the sources state. Sections 5.2 and 5.3 present our own analysis of Melon chart data.

### 5.1 The Case

According to press reports, the MEOMURU track was released in June 2026 and spread first through short-form video. By September it had reached No. 1 on YouTube's daily trending chart for music videos, and on November 13 it reached No. 1 on Melon (Kyunghyang Shinmun 2026, Korea Times 2026a). On November 29 it was reported to have won first place on SBS's *Inkigayo*, a terrestrial television music program, ahead of new releases by TXT and ILLIT (Segye Ilbo 2026). Melon, Genie Music, and FLO reject tracks generated solely from prompts at the distribution stage, but they do not label AI-assisted tracks for listeners, and Melon has said that it cannot define "AI music" on its own in the absence of an industry standard (Korea Times 2026a). Reactions were divided. Some artists voiced concern and some listeners called for a separate chart for AI music, while others said simply that the song was good (Korea Times 2026b, Nate News 2026).

The case maps closely onto the model. The track did not need to surpass human vocalists on every dimension; it needed perceived quality close enough to human output in a vocal-centered ballad that listeners did not penalize it, at a production cost far below that of recording a human singer (Proposition 1). Its route to the top ran through short-form video and YouTube before Melon, which is the selection mechanism of Section 3.3, in which platforms test many items and amplify the few that perform (Propositions 2 and 3). Seen through the model, a single AI track at No. 1 is what one would expect from a large volume of AI releases; it is not evidence that AI tracks are better on average. Because platforms did not label the track, few listeners could act on any premium for human authorship, so d was close to zero, and calls for a separate AI chart amount to demands to raise it (Proposition 4). The project combined cheap generation with human lyrics, human creative direction, and short-form promotion, precisely the complements to which Proposition 5 predicts value will migrate. Finally, although the track displaced established groups from the top of the chart, Proposition 6 implies that the labor most directly exposed is not that of stars but that of guide vocalists, demo singers, session musicians, and arrangers, whose work is closest to what the tools produce.

The case also fits the incentives described in Section 4. Major Korean streaming services reject tracks generated entirely from prompts at the distribution stage but do not label AI-assisted tracks for listeners (Korea Times 2026a). Calls for labels and for a separate AI chart came mainly from artists and from listeners concerned about human musicians (Korea Times 2026b), in line with Proposition 12, while the platform has resisted acting without an industry standard, in line with Proposition 15.

### 5.2 Data and the Path to No. 1

We collected all 152 Melon weekly Top 100 charts from January 1, 2024, to November 29, 2026, covering 15,200 chart positions and 495 distinct songs, together with each album's release date as listed on Melon. Melon does not label AI provenance, so we identified AI tracks from press reports. Only one AI track appeared in the weekly Top 100 during this period, the MEOMURU track, which occupied 11 of the 15,200 positions, or 0.07%. AI music, in other words, has not flooded the top of the Korean chart; its single appearance there is the right tail of a much larger body of releases that never chart.

We compare the path of the AI track with those of the 29 other songs that reached No. 1 during the panel and were not already charting in its first week. Table 7 reports the comparison.

**Table 7.** Paths to No. 1 on the Melon Weekly Chart

| Measure | AI track | Other No. 1 songs: median \[interquartile range\] | Share of other No. 1 songs at least as slow |
| --- | --- | --- | --- |
| Entry rank in first chart week | 89 | 21 \[6, 41\] | 14% |
| Weeks from chart entry to No. 1 | 8 | 2 \[1, 3\] | 10% |
| Weeks from release to chart entry | 11.9 | −0.1 \[−0.6, 0.0\] | 10% |

*Note.* N = 29 other No. 1 songs, excluding songs already on the chart in the first panel week. A negative value for weeks from release to entry indicates that a song entered the chart in the week it was released.

Most songs that reach No. 1 enter the chart near the top in the week they are released, reflecting launch marketing and the mobilization of fan bases. The AI track followed a very different path. It entered at No. 89 roughly twelve weeks after release and then climbed for eight weeks, through ranks 55, 33, 12, 4, 3, and 2, before reaching the top. This is the selection path described in Section 3.3, in which a work is found and amplified by platforms and listeners rather than launched at the top. The path is unusual but not unique; a handful of human songs, including 10CM's "너에게 닿기를" and RESCENE's "LOVE ATTACK," climbed in a similar way. A low-cost release has no need for an expensive launch, and the AI track's trajectory is what one would expect of a product that succeeded by being discovered.

### 5.3 An Event-Time Comparison

The AI track's first week at No. 1, November 9 to 15, 2026, contains November 13, the day national media widely reported that the song was AI-made. If disclosure carried a large penalty, as Proposition 4 allows, the track should have lost ground after that week faster than other No. 1 songs did after their first week at the top. We align all No. 1 songs in event time, defining k as the number of weeks since a song's first week at No. 1, and compare ranks at k = +1 and k = +2, the two post-event weeks currently available. Songs outside the Top 100 are assigned rank 101.

![Exhibit 2 · Weekly Melon rank in event time: the AI-assisted track versus other No. 1 songs (Melon weekly Top 100, January 2024 to November 2026)](exhibit2.png)

As Exhibit 2 shows, the AI track remained at No. 1 in both post-event weeks. Of the 28 other No. 1 songs with a complete event window, 96% were still at No. 1 one week later and 71% two weeks later. In a permutation comparison of mean post-event rank, 71% of the other songs did at least as well as the AI track (p = 0.71). We therefore find no detectable disclosure penalty. Three limitations temper this conclusion. Because rank is bounded at one, a song already at the top can only move down, which limits the comparison. Two post-event weeks give the test little power. And press reports indicate that the song's AI origin was already known when it entered the Top 100 in September, so the coverage on November 13 raised awareness rather than revealing provenance for the first time. The result is consistent either with a small authenticity premium among this song's listeners or with low effective disclosure among listeners who do not follow music news, and the data cannot distinguish the two. It contrasts with the disclosure penalties found in experiments (Friedrichsen et al. 2026, Carney et al. forthcoming), but it fits evidence that the penalty is close to zero among younger consumers (Lane et al. 2026) and suggests that disclosure after a work has already become popular may matter less than disclosure at first exposure.

### 5.4 Advertising and Film

Advertising illustrates the variant-count mechanism of Proposition 6. Korean advertisers have used generative AI to depict public figures without a conventional shoot, as in LG H&H's detergent advertisement featuring an AI-rendered image of the table tennis player Shin Yu-bin, and to recreate the actress Park Eun-bin's childhood appearance for Seoul Milk (Daum News 2026). Brands also use AI-generated virtual models in campaign imagery (Daum News 2025). Industry coverage cites a projection by the Interactive Advertising Bureau that about 40% of digital advertisements would be produced with AI by 2026 (Daum News 2026), and industry sources name cost reduction and speed as the main motives. We regard vendor-reported savings figures as unverified and do not use them.

Feature film is the boundary case. Studios use generative AI for de-aging, background extension, and crowd generation, but the replacement of lead actors remains rare. The model attributes this pattern to the right-hand side of the adoption condition: a two-hour narrative demands a consistency that lowers the effective quality of AI output, and lead actors carry audience value through star power. Both raise the value of the quality loss above the cost gap. In the terms of Proposition 8, AI in film works mainly through the complement channel, lowering the cost of productions built around human performers rather than replacing them, and the concentrated structure of the industry further weakens the incentive to adopt (Proposition 10).

## 6. Discussion

### 6.1 Theoretical Contributions

The paper makes four contributions. The first is to offer an economic account of organizational adoption of generative AI that complements the perception-based theories that have dominated information systems research. The technology acceptance model (Davis 1989) and the unified theory of acceptance and use of technology (Venkatesh et al. 2003) explain why individuals come to accept a technology, but they were developed for settings in which the price of the technology was largely sunk or set by the organization. Generative AI is different: its marginal cost per unit of output is metered, visible, and falling rapidly. Our model makes relative price the central construct and shows that capability enters only as a threshold (Proposition 1(c)). Perceptions plausibly govern how a tool is used once it has been chosen; price governs whether the organization chooses it at all.

The second contribution is a cost-based explanation of AI hits. Accounts that emphasize capability imply that AI works will top charts once they match or surpass human works on average. We show that this is not necessary. Low production costs, unpredictable demand, and algorithmic selection together make AI hits likely while average AI quality is still lower (Propositions 2 and 3). The result extends the logic of Aguiar and Waldfogel (2018), who showed that digitization made it possible to discover valuable works that were unlikely ex ante, from cheaper distribution to cheaper production.

The third contribution is to show that market expansion and job displacement are two outcomes of a single mechanism rather than rival narratives. Public debate tends to split between the view that AI takes creative jobs and the view that it grows creative markets. Propositions 7 and 8 show that both views follow from the same model and differ only in the relative size of the market-level demand elasticity and the elasticity of substitution between human and AI work, and in whether AI enters a market as a substitute product or as a complement to human-led production. The gain to consumers is unconditional, at least when discovery is costless. The effect on human creators depends on how different human and AI work remain in the eyes of consumers. This replaces an argument over which story is true with a quantity that can be measured segment by segment.

The fourth contribution is to connect generative AI to two classic results that information systems researchers know well. The replacement effect explains why adoption should be faster in competitive segments such as advertising production than in concentrated ones such as studio film (Proposition 10), and the logic of the IT productivity paradox explains why the gains from AI are likely to show up in consumer surplus rather than in producer profits (Proposition 11). In both respects, generative AI looks less like a break with the past than like an unusually fast instance of familiar patterns in the economics of technology.

### 6.2 Implications for Practice and Policy

For platforms, the analysis implies that labeling AI-assisted work is not a neutral transparency measure. It determines whether a premium for human authorship can be priced at all, it shifts the AI share of top chart positions (Proposition 4), and, by lowering the substitutability between human and AI versions, it influences whether AI expands or erodes demand for human performers (Proposition 9). Platforms should therefore treat disclosure rules as a market design decision and evaluate them as such, alongside curation tools that keep discovery costs from rising as AI supply grows.

For producers, the message is that generation itself will not remain a source of profit (Proposition 5). Lasting returns lie in scarce complements: the capacity to curate and promote, catalogs and other intellectual property, and relationships with fans. For workers and their representatives, the model predicts that substitution will begin in lower- and middle-tier roles such as guide vocals, session work, extras, and stock modeling, rather than among stars (Proposition 6). Training and bargaining strategies focused on prominent performers are likely to miss the most exposed groups. And because the aggregate gain from AI is a potential rather than an actual Pareto improvement (Proposition 11), there is a case for policies that channel part of the consumer surplus toward displaced workers through retraining, transitional support, or the creation of new tasks.

For competition and copyright policy, two points stand out. Because competitive pressure is what passes AI's cost savings on to consumers, concentration in creative industries, or among the few firms that supply AI models, would leave more of the gain with producers. And purely AI-generated output is generally not eligible for copyright protection, whereas human contributions to AI-assisted work may be (Korea Times 2026a). This lowers the cost of AI production but also leaves AI outputs open to imitation, reinforcing the dissipation of rents described in Proposition 5.

### 6.3 Labeling Policy

The model of Section 4 suggests that the debate about AI labels has been framed around the wrong beneficiary. Labels are usually defended on behalf of consumers, but in our model their only unconditional beneficiaries are human creators. Whether consumers gain depends on attention congestion, a quantity that platforms can estimate from their own data but that rarely appears in policy discussions. Three implications follow. First, a mandate justified on consumer-protection grounds should be supported by evidence that congestion is substantial; otherwise it should be understood, and possibly defended, as a transfer to human creators, which may be warranted on cultural or distributional grounds but is a different argument. Second, because the wedge between platform and consumer incentives grows with the AI share of consumption, voluntary labeling is least likely exactly when AI becomes cheapest, so the case for regulatory involvement strengthens over time. Third, labels are not the only instrument. Upload fees, curation, and separate charts all change entry and congestion, and the model provides a framework for comparing them.

Section 4.13 adds a fourth implication. Because a label and a ranking demotion are equivalent, a platform that controls its recommender can partly neutralize a label mandate by promoting labeled content. Disclosure rules are therefore effective only if paired with oversight of how labeled content is ranked, for example through audits or transparency requirements for recommender systems of the kind introduced by the European Union's Digital Services Act. Conversely, a regulator or platform that wishes to adjust the exposure of AI content can do so through rankings alone, without changing what consumers are told.

### 6.4 An Empirical Agenda

The propositions can be tested with data that platforms, distributors, and labor marketplaces already hold. Table 8 lists a set of predictions and possible research designs.

**Table 8.** Testable Predictions

| Proposition | Prediction | Data and design |
| --- | --- | --- |
| 1 | A fall in the price of AI generation services raises AI-assisted releases, holding model capability fixed | Distributor release metadata; price changes in AI music subscriptions as shocks; difference-in-differences across genres with different vocal demands |
| 2, 3 | The AI share of chart entries rises with AI release volume, even when average streams per AI release are lower | Chart data linked to release counts by provenance |
| 3(c) | The AI volume needed to reach the top is smaller in genres with less predictable demand | Genre-level dispersion of streaming outcomes as a proxy for demand uncertainty |
| 4, 9 | Introducing AI labels lowers the streams and chart positions of labeled tracks and reduces substitution between human and AI versions | Platform labeling policies or TikTok's 2023 labeling mandate; event studies comparing labeled tracks with matched unlabeled tracks |
| 5 | Returns per AI release fall as AI entry grows, while returns to promotion and catalogs rise | Release-level revenue and promotional spending over time |
| 6 | Demand for freelance work falls first in variant-heavy, short-form tasks and for lower-rated workers | Online labor market data, following Hui et al. (2024) |
| 7, 8 | Human creators' revenue rises after AI entry where the demand elasticity exceeds the substitution elasticity; total streams and advertising volume rise | Platform-level streams and listening time; nested logit or nested CES estimation of elasticities by segment |
| 10 | AI adoption is faster in less concentrated markets, holding product type fixed | Variation in the number of competing production houses across regional advertising markets |
| 11 | Prices of creative services fall roughly one for one with AI costs in competitive segments, with little change in margins | Price and margin data for advertising production and freelance creative services before and after AI adoption |

The labeling model adds its own predictions. First, the introduction of AI labels should raise the streams and revenue of human tracks and reduce AI uploads. Under the model, the proportional increase in human revenue identifies the authenticity premium, since it equals e^π^. Second, labels should reduce total engagement on platforms where congestion is weak, so engagement effects of labeling can be used to bound γ. Third, the congestion elasticity can be estimated directly as the elasticity of per-track consumption with respect to catalog size, holding appeal fixed. We expect it to be larger on feed-based services with few slots per session, such as short-form video, than on catalog services with active search, which implies that labels are more likely to benefit consumers on the former. Fourth, platforms whose revenue depends on engagement should be slower to adopt labels than subscription services with a comparable AI share, and adoption should be driven by regulation or by creator pressure rather than by the platforms themselves. Section 4.14 sets out designs that would identify π, γ, and the precision of recommendation from platform microdata.

### 6.5 Limitations

Several limitations deserve mention. First, the claim that price is decisive could become tautological if every friction were relabeled as a cost. We guard against this by keeping the direct unit price of AI services separate from the value of lost quality and from the authenticity premium, and our predictions concern the former. Second, adoption also requires complementary investments in data, workflow redesign, and skills, which can delay adoption well after prices fall (Brynjolfsson et al. 2021); our static model does not capture this timing. Third, the Gumbel specification yields a convenient closed form but is a simplification. Proposition 3(d) shows that the main result holds for general distributions under an upper-support condition, but quantitative predictions depend on the shape of the upper tail. Fourth, the elasticities that drive Propositions 7 and 8 have not yet been estimated for AI versus human content, and our comparison of music and video relies on indirect evidence. Fifth, the welfare results of Section 3 assume that discovery is costless; when AI content congests search, the consumer gains must be measured net of higher search costs, which is the case Section 4 analyzes. Sixth, the Korean case is a single, salient event, press reports differ on the extent of AI involvement, and our event-time comparison has low power. It illustrates the mechanisms rather than testing them. Finally, where generative AI performs tasks that humans cannot perform at any cost, its value stems from new capability rather than lower cost, and our argument applies with less force.

The labeling model of Section 4 has limitations of its own. Sections 4.11 to 4.13 show that the main conclusions survive the relaxation of IIA, the replacement of the reduced-form congestion term with an explicit model of recommendation, and the strategic design of rankings by the platform, but other assumptions remain. The slate model uses a large-slate approximation for uninformed recommendations, and the strategic ranking is modeled as a single tilt on AI content rather than a fully personalized ranking policy; we also treat the tilt as affecting choices but not experienced utility. The human catalog is fixed; allowing human entry and exit would likely amplify the effect of labels on human creators. We evaluate welfare by informed preferences; if consumers suffer the authenticity loss only when they know a work is AI-made, the welfare cost of labeling in Proposition 13 is larger still. Finally, the analysis is static and abstracts from dynamic effects such as learning by AI creators and changes in the authenticity premium itself.

## 7. Conclusion

An AI-assisted ballad reaching No. 1 in Korea is usually read as evidence that AI now matches human artists. Our analysis suggests a different reading. AI succeeds because it is cheap enough that good-enough output becomes the profitable choice, and because cheap production, combined with unpredictable demand and algorithmic selection, makes AI hits likely well before AI matches humans on average. Whether human authorship can command a premium depends on what platforms disclose, and the profits from cheap generation flow to the scarce complements around it rather than to generation itself.

Disclosure deserves particular care. A label on a platform with free entry always protects human creators, by an amount set only by consumers' preference for human authorship, but it benefits consumers only when the flood of content congests their attention. At current prices, with a song costing about two cents to generate, the market is close to the cheap-AI limit, in which a label is nearly a pure transfer to human creators and an engagement-driven platform will not label voluntarily. Whether labels serve consumers is therefore an empirical question about congestion, and platforms hold the data to answer it.

The consequences of adoption are more favorable than much of the public debate suggests, though not unconditionally so. Cheaper AI enlarges what consumers can enjoy, and in competitive markets most of the gain goes to them, much as the gains from information technology did a generation ago. Whether AI also enlarges demand for human creators depends on how different human and AI work remain and on whether AI arrives as a substitute product, as in recorded music, or as a complement to human performance, as in film. Competition accelerates adoption and passes on its benefits; concentration slows both. For information systems research, the central implication is that the adoption of metered AI services should be studied as a question of relative price, market structure, and platform design, alongside the perception-based theories that have long guided the field.

## Appendix A. Proofs for Section 3

**Proof of Proposition 1.** (a) Because V is continuous and increasing, V(1) − V(θ) tends to zero as θ approaches one, so for any Δc > 0 some θ < 1 satisfies condition (1). (b) Differentiating V(θ\*) = V(1) − c~H~ + c~A~ with respect to c~A~ gives V′(θ\*) ∂θ\*/∂c~A~ = 1. (c) If Δc ≤ 0, then Δc ≤ 0 ≤ V(1) − V(θ) for every θ ≤ 1, so no quality level satisfies (1). ∎

**Proof of Proposition 2.** P~A~ > P~H~ if and only if (1 − p~A~)^(B/F~A~) < (1 − p~H~)^(B/F~H~). Taking logarithms and dividing by B ln(1 − p~A~) < 0, which reverses the inequality, gives F~H~/F~A~ > ln(1 − p~H~)/ln(1 − p~A~). For small p, ln(1 − p) ≈ −p. The expected number of hits is Bp~j~/F~j~, and comparing these expressions gives the exact version of the same condition. ∎

**Proof of Proposition 3.** Parts (a) to (c) follow from expression (4), the standard result for the maximum of independent Gumbel variables with a common scale. For (d), the top track is an AI work unless the best human track exceeds every AI track. If the support of G~A~ extends at least as far as that of G~H~, the maximum of M~A~ independent AI draws converges in probability to the common upper bound as M~A~ grows, so the probability that any of a fixed number of human draws exceeds it tends to zero. If the support of G~A~ ends at q̄~A~ below the human upper bound, an AI work tops the chart only if every human track falls below the best AI track, which is at most q̄~A~; the probability is therefore at most G~H~(q̄~A~)^M~H~^, which is less than one. ∎

**Proof of Proposition 4.** Parts (a) and (b) follow by replacing the right-hand side of (1) with that of (5) and replacing μ~A~ with μ~A~ − dπ in (4); the condition in Proposition 3(b) becomes M~A~/M~H~ > exp\[(μ~H~ − μ~A~ + dπ)/σ~ε~\]. Part (c) follows by allowing π < 0. ∎

**Proof of Proposition 5.** (a) In the Gumbel model, s is continuous and strictly decreasing in M~A~ and tends to zero as M~A~ grows, so (6) has a unique solution, which increases without bound as F~A~ falls to zero. Expected profit per AI track is R·s(M~A~\*) − F~A~ = 0. (b) Before entry has adjusted, M~A~ < M~A~\*, so R·s(M~A~) > F~A~. (c) Entry drives the expected return to generation down to F~A~, which tends to zero. An asset in fixed supply, such as a platform's attention, an established fan base, or a protected catalog, cannot be replicated by entrants, so the return it earns is not competed away, and its share of total surplus rises as F~A~ falls. ∎

**Proof of Proposition 6.** (a) A larger k raises the effective cost gap, a larger T lowers effective AI quality and so raises V(1) − V(θ), and a larger π raises the disclosure term; each moves a sector out of the adoption region. (b) The right-hand side of (7) is increasing in t because S, θ~H~, and π are all increasing in t. If Δc does not increase as quickly in t, there is a threshold t\* below which (7) holds. ∎

**Proof of Proposition 7.** (a) Before entry, P^(1−σ) = a~H~ p~H~^(1−σ). After entry, P′^(1−σ) = a~H~ p~H~^(1−σ)/s~H~. Dividing and raising to the power 1/(1 − σ) gives P′/P = s~H~^(1/(σ−1)), which is less than one because s~H~ < 1 and σ > 1. This is the variety gain of Feenstra (1994). Indirect utility is decreasing in P, and a fall in p~A~ also lowers P because ∂P/∂p~A~ > 0. (b) C = κP^(−ε) is decreasing in P, and E = κP^(1−ε) is decreasing in P if and only if ε > 1. (c) From (9), d ln E~H~/d ln P = σ − ε, so a fall in P raises E~H~ if and only if ε > σ. Substituting P′/P from part (a) gives the post-entry ratio. (d) When labor is a fixed share of cost, labor demand is proportional to E~H~/w. ∎

**Proof of Proposition 8.** Because H = E~H~/p~H~, (9) gives d ln H = −σ d ln p~H~ + (σ − ε) d ln P. Substituting d ln P = s~H~ d ln p~H~ + s~A~ d ln p~A~ and using −σ + (σ − ε)s~H~ = −σs~A~ − εs~H~ yields (10). (a) The coefficient on d ln p~H~ is negative, so a fall in p~H~ raises H. (b) A fall in p~A~ raises H if and only if σ − ε < 0. (c) Set d ln p~H~ = −g~H~ and d ln p~A~ = −g~A~ and require d ln H > 0. (d) The difference between the left- and right-hand sides of the condition in (c) equals σs~A~(g~H~ − g~A~) + ε(s~H~ g~H~ + s~A~ g~A~). It is positive whenever g~H~ ≥ g~A~, and its derivative with respect to σ, s~A~(g~H~ − g~A~), is negative whenever g~A~ > g~H~. ∎

**Proof of Proposition 9.** The human share is 1 − F~d~(Δp − Δv), where F~d~ is the distribution function of dπ~i~ + η~i~. Its derivative with respect to Δp is minus the density f~d~ of that sum. When d = 0, f~d~ = f. When d = 1, f~d~ is the convolution of f and g, so f~d~(x) = ∫ f(x − y) g(y) dy ≤ sup f · ∫ g(y) dy = sup f. The inequality is strict at the mode of f whenever g places positive mass away from zero and f has a unique mode. ∎

**Proof of Proposition 10.** (a) In the non-drastic case, the adopter prices just below c, serves the whole market, and earns (c − c′)Q(c), having earned zero before adoption. For the monopolist, the envelope theorem gives dπ~m~/dx = −Q(p~m~(x)), so G~m~ equals the integral of Q(p~m~(x)) over \[c′, c\]. Because p~m~ is increasing and p~m~(c′) ≥ c, we have p~m~(x) ≥ c on \[c′, c\], hence Q(p~m~(x)) ≤ Q(c), with strict inequality on a set of positive length when p~m~(c′) > c. Therefore G~m~ < (c − c′)Q(c) = G~c~. In the drastic case, G~c~ = π~m~(c′) > π~m~(c′) − π~m~(c) = G~m~ because π~m~(c) > 0. (b) Immediate. (c) Once the price falls to c′, a non-adopter's margin is at most c′ − c < 0. (d) With costs c~i~, Cournot output is q~i~ = (a − nc~i~ + Σ~j≠i~ c~j~)/\[(n + 1)b\] and profit is bq~i~². A reduction Δ in c~i~ raises q~i~ by nΔ/\[(n + 1)b\], so dπ~i~ = 2bq~i~ · nΔ/\[(n + 1)b\], evaluated at the symmetric output q~i~ = (a − c)/\[(n + 1)b\]. This gives 2n(a − c)Δ/\[(n + 1)²b\], and n/(n + 1)² is decreasing for n ≥ 1. ∎

**Proof of Proposition 11.** (a) Under free entry, price equals unit cost both before (c) and after (c′) adoption, and profit is zero in both cases. The change in consumer surplus is the area under the demand curve between the two prices. With linear demand p = a − bQ, the monopoly price is (a + c)/2, so dp/dc = 1/2. (b) Because Q is decreasing, ΔCS ≥ (c − c′)Q(c) = (wl − c~A~)Q(c). Subtracting L gives ΔW ≥ (wl − c~A~ − wl + w~o~ l)Q(c) = (w~o~ l − c~A~)Q(c). (c) A transfer of L from consumers to displaced workers leaves consumers with ΔW > 0. (d) Adoption requires only c~A~ < wl. If c~A~ > w~o~ l and demand is inelastic, ΔCS is close to (wl − c~A~)Q(c), so ΔW ≈ (w~o~ l − c~A~)Q(c) < 0. ∎

## Appendix B. Proofs for Section 4

**Proof of Lemma 1.** Under policy L, the perceived appeal weight of a human track is HN^−γ^ and that of an AI track is a~L~ N^−γ^, so the perceived inclusive value is (12) and the share of consumers choosing a given AI track is a~L~ N^−γ^/(1 + I~L~). Free entry requires ρa~L~ N^−γ^/(1 + I~L~) = F, which gives part (ii). Substituting (12) into (ii) and multiplying by N^γ^ gives K + M~A~ a~L~ + N^γ^ = ρa~L~/F, so M~A~ = ρ/F − (K + N^γ^)/a~L~; adding M~H~ gives (13). The left-hand side of (13) is continuous and strictly increasing in N and tends to infinity. At N = M~H~ it equals M~H~ + (K + M~H~^γ^)/a~L~, which is smaller than ρ/F + M~H~ by Assumption 1, since a~L~ ≥ Ae^−π^. Hence (13) has a unique solution with N~L~ > M~H~. Part (i) restates the entry condition, and multiplying the per-track share by M~A~ gives s~A,L~ = M~A~ F/ρ. For part (iii), human revenue is ρKN^−γ^/(1 + I~L~); substituting (ii) gives KF/a~L~. For part (iv), the left-hand side of (13) is decreasing in a~L~ for each N, so a lower a~L~ lowers the solution; since a~1~ < a~0~, N~1~ < N~0~, and then M~A,1~ < M~A,0~ and s~A,1~ < s~A,0~. ∎

**Derivation of (14) and (15).** With Gumbel errors, the expected maximum of perceived utility equals ln(1 + I~L~) up to a constant (Small and Rosen 1981). Under L = 1 perceived and experienced utility coincide. Under L = 0 experienced utility falls short of perceived utility by π whenever an AI track is chosen, which happens with probability s~A,0~, so expected experienced utility is ln(1 + I~0~) − πs~A,0~. By Lemma 1(ii), ln(1 + I~L~) = ln(ρA/F) − πL − γ ln N~L~, so ln(1 + I~0~) − ln(1 + I~1~) = π − γ ln(N~0~/N~1~), which gives (15). Note also that (13) with a~0~ = A implies ρ/F + M~H~ − N~0~ = (K + N~0~^γ^)/A, so

$$
1 - s_{A,0} = \frac{F}{\rho}\cdot\frac{K + N_0^{\gamma}}{A}. \qquad (B1)
$$

**Proof of Proposition 12.** By Lemma 1(iii), R~H,1~/R~H,0~ = a~0~/a~1~ = e^π^. Replacing F by Fe^π^ in R~H,0~ = KF/A gives the same value. The statements about AI tracks and the AI share follow from Lemma 1(iv). ∎

**Proof of Proposition 13.** With γ = 0, (15) gives W~0~ − W~1~ = π(1 − s~A,0~), which is positive by (B1) because K > 0. Total streams are S~L~ = 1 − 1/(1 + I~L~) = 1 − F/(ρa~L~) by Lemma 1(ii), which is smaller under L = 1 because a~1~ < a~0~. ∎

**Proof of Proposition 14.** As F → 0, (13) implies N~L~ → ∞ with N~L~ F/ρ → 1, because (K + N~L~^γ^)/a~L~ grows more slowly than N~L~ when γ < 1. In particular N~0~/N~1~ → 1 and N~1~^γ^/N~0~^γ^ → 1. Subtracting the two versions of (13) gives N~0~ − N~1~ = (K + N~1~^γ^)e^π^/A − (K + N~0~^γ^)/A = (e^π^ − 1)(K + N~0~^γ^)/A · (1 + o(1)). Since (N~0~ − N~1~)/N~1~ → 0, ln(N~0~/N~1~) = \[(N~0~ − N~1~)/N~1~\](1 + o(1)) = (F/ρ)(e^π^ − 1)(K + N~0~^γ^)/A · (1 + o(1)). Combining with (15) and (B1),

$$
W_0 - W_1 = \frac{F}{\rho}\cdot\frac{K + N_0^{\gamma}}{A}\,\Big[\pi - \gamma\,(e^{\pi} - 1) + o(1)\Big]. \qquad (B2)
$$

The bracket is negative for small F if γ > π/(e^π^ − 1) and positive if γ < π/(e^π^ − 1). For the properties of γ\*(π) = π/(e^π^ − 1): since e^π^ − 1 > π for π > 0, γ\* < 1. Its derivative has the sign of (e^π^ − 1) − πe^π^ = e^π^(1 − π − e^−π^), which is negative because e^−π^ > 1 − π. The limits follow from l'Hôpital's rule as π → 0 and from the exponential growth of the denominator as π → ∞. ∎

**Proof of Proposition 15.** (a) By Lemma 1(ii), S~L~ = 1 − FN~L~^γ^/(ρa~L~), so S~1~ > S~0~ if and only if N~1~^γ^ e^π^ < N~0~^γ^, that is, γ ln(N~0~/N~1~) > π. By (15), consumers prefer the label if and only if γ ln(N~0~/N~1~) > π(1 − s~A,0~). Since π(1 − s~A,0~) < π, the first condition implies the second. (b) The width of the interval between the two thresholds is πs~A,0~. To see that it widens as F falls, note from (B1) that s~A,0~ decreases in F if F(K + N~0~^γ^) increases in F. Differentiating (13) gives dN~0~/dF = −(ρ/F²)/(1 + x), with x = γN~0~^γ−1^/A. Then d\[F(K + N~0~^γ^)\]/dF = K + N~0~^γ^ − (ρ/F)γN~0~^γ−1^/(1 + x). Using (13) to write ρ/F = N~0~ − M~H~ + (K + N~0~^γ^)/A, the expression equals \[K + (1 − γ)N~0~^γ^ + γM~H~ N~0~^γ−1^\]/(1 + x) > 0. (c) As F → 0, N~0~/N~1~ → 1, so γ ln(N~0~/N~1~) → 0 < π and the platform does not label; the statement about consumers is Proposition 14. (d) This is Proposition 12. ∎

**Proof of the statement in Section 4.9.** With a uniform discount c = πφ applied to all unlabeled tracks, every appeal weight is multiplied by e^−c^. The entry condition becomes ρAe^−c^ N^−γ^/(1 + I) = F with I = e^−c^ N^−γ^(K + M~A~ A), and human revenue is ρKe^−c^ N^−γ^/(1 + I) = KF/A, as in Lemma 1(iii). Under a label, human revenue is KFe^π^/A, so the ratio is e^π^. ∎

**Proof of Proposition 16.** With nests H and A and dissimilarity λ, the inclusive value of the AI nest is (M~A~ a~L~^1/λ^N^−γ/λ^)^λ^ = M~A~^λ^ a~L~ N^−γ^ and that of the human nest is K~λ~ N^−γ^, so I~L~ = N^−γ^(K~λ~ + M~A~^λ^ a~L~). An AI track's share is (1/M~A~)M~A~^λ^ a~L~ N^−γ^/(1 + I~L~), and free entry gives 1 + I~L~ = ρM~A~^λ−1^a~L~ N^−γ^/F; substituting I~L~ yields (17). The left-hand side of (17) is increasing in M~A~ and decreasing in a~L~, so M~A,1~ < M~A,0~ and N~1~ < N~0~. (a) From 1 + I~L~ above, ln(1 + I~0~) − ln(1 + I~1~) = π − Γ. Welfare is ln(1 + I~L~) up to a constant (McFadden 1978), with the correction −πs~A,0~ under L = 0, which gives the identity. Total streams are S~L~ = 1 − FM~A~^1−λ^N^γ^/(ρa~L~), so S~1~ > S~0~ if and only if Γ > π. (b) Human revenue is ρK~λ~ N^−γ^/(1 + I~L~) = K~λ~ FM~A~^1−λ^/a~L~, which gives the ratio. Using (17), M~A~^1−λ^/a~L~ = (ρ/F − M~A~)/(N^γ^ + K~λ~); this is larger under the label because both M~A~ and N are smaller, so the ratio exceeds one; it is at most e^π^ because M~A,1~ < M~A,0~. (c) From (17), 1 − s~A,0~ = (F/ρ)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A. If γ < λ, then M~A~^1−λ^N^γ^ = o(M~A~), so M~A,L~F/ρ → 1 and M~A,0~/M~A,1~ → 1 as F → 0. Subtracting the two versions of (17) gives M~A,0~ − M~A,1~ = (e^π^ − 1)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · (1 + o(1)), and both logarithms in (18) equal (F/ρ)(e^π^ − 1)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · (1 + o(1)). Hence W~0~ − W~1~ = (F/ρ)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · \[π − (γ + 1 − λ)(e^π^ − 1) + o(1)\]. ∎

**Proof of Proposition 17.** As M~A~ → ∞, Σ~L~ = M~A~ a~L~(1 + o(1)) and (k/N)Σ~L~ → ka~L~, so an AI track's share is \[q + (1 − q)p~L~\]/M~A~ · (1 + o(1)) and free entry gives M~A,L~ = (ρ/F)\[q + (1 − q)p~L~\](1 + o(1)). The AI share of consumption tends to q + (1 − q)p~0~ without a label. Substituting into (19) and its labeled counterpart, the terms q ln a~L~ and the correction qπ cancel, which gives (21). (a) At q = 0 the limit is g = ln\[(1 − p~0~)/(1 − p~1~)\] + πp~0~, which is zero at π = 0 and has derivative p~0~ − p~1~ > 0 in π, so g > 0. At q = 1 the limit is zero. (b) Divide (21) by 1 − q and let t = q/(1 − q). The result is g + φ(t), with φ(t) = t ln\[(t + p~1~)/(t + p~0~)\]. Using ln u ≤ u − 1, φ′(t) ≤ −(p~0~ − p~1~)/(t + p~0~) + t(p~0~ − p~1~)/\[(t + p~0~)(t + p~1~)\] = −p~1~(p~0~ − p~1~)/\[(t + p~0~)(t + p~1~)\] < 0, and φ(t) → −(p~0~ − p~1~) as t → ∞. Thus g + φ decreases strictly from g > 0 toward h(π, k), which gives both cases. (c) Streams from informed slates tend to one under either policy, and streams from uninformed slates tend to p~L~, so S~1~ − S~0~ → (1 − q)(p~1~ − p~0~) < 0. ∎

**Proof of Proposition 18.** The tilt and the label enter choice probabilities only through the perceived weight e^x^ of AI tracks, so Lemma 1 holds with a~L~ replaced by e^x^, and N, s~A~, total streams, and human revenue depend only on x. Experienced utility differs from perceived utility by x − x~t~ on AI streams and by zero otherwise, so welfare is (22), which also depends only on x. Setting τ = π with L = 1 gives the same x as τ = 0 with L = 0. ∎

**Proof of Proposition 19.** (a) By Lemma 1(ii), S = 1 − Fz/ρ with z = N^γe^^−x^. Differentiating (13) with a = e^x^ gives N′(x) = (K + N^γ^)e^−x^/(1 + γN^γ−1^e^−x^) > 0. Then d ln z/dx = γN′/N − 1, which is negative if and only if γKe^−x^ < N. If e^x^ ≥ γH, then γKe^−x^ ≤ M~H~ < N. (b) Write s~A~ = (N − M~H~)F/ρ and, from (13), 1 − s~A~ = (F/ρ)(K + N^γ^)e^−x^. Since ln(1 + I) = ln(ρ/F) + x − γ ln N, (22) gives W′(x) = 1 − γN′/N − s~A~ − (x − x~t~)(F/ρ)N′. Substituting N′ and 1 − s~A~ yields W′(x) = (K + N^γ^)e^−x^\[F/ρ − γ/(ND) − (x − x~t~)F/(ρD)\], with D = 1 + γN^γ−1^e^−x^, and setting the bracket to zero gives (23). With γ = 0, W′(x) = (F/ρ)(K + 1)e^−x^\[1 − (x − x~t~)\], which changes sign once, at x~t~ + 1. As F → 0, NF/ρ → 1 and N^γ−1^ → 0, so the right-hand side of (23) tends to 1 − γ. (c) The platform chooses x to maximize S(x) − κ(x − x~0~)²/2, where x~0~ = ln A − πL. The first-order condition is S′(x) = κ(x − x~0~), and implicit differentiation gives dx/dx~0~ = κ/(κ − S′′(x)), which lies in (0, 1) when S′′ < 0 and tends to zero as κ → 0. Integrating over the change x~0~ → x~0~ − π gives a fall in x smaller than π. Human revenue equals KFe^−x^, so the mandate multiplies it by e^−Δx^, where Δx is the (negative) change in x; since |Δx| < π, the factor is less than e^π^. ∎

## References

Acemoglu D, Restrepo P (2018) The race between man and machine: Implications of technology for growth, factor shares, and employment. *Amer. Econom. Rev.* 108(6):1488–1542.

Acemoglu D, Restrepo P (2019) Automation and new tasks: How technology displaces and reinstates labor. *J. Econom. Perspect.* 33(2):3–30.

Aghion P, Bloom N, Blundell R, Griffith R, Howitt P (2005) Competition and innovation: An inverted-U relationship. *Quart. J. Econom.* 120(2):701–728.

Agrawal A, Gans J, Goldfarb A (2018) *Prediction Machines: The Simple Economics of Artificial Intelligence* (Harvard Business Review Press, Boston).

Aguiar L, Waldfogel J (2018) Quality predictability and the welfare benefits from new products: Evidence from the digitization of recorded music. *J. Political Econom.* 126(2):492–524.

Akerlof GA (1970) The market for "lemons": Quality uncertainty and the market mechanism. *Quart. J. Econom.* 84(3):488–500.

Arrow KJ (1962) Economic welfare and the allocation of resources for invention. Nelson RR, ed. *The Rate and Direction of Inventive Activity* (Princeton University Press, Princeton, NJ), 609–626.

Bloom N, Draca M, Van Reenen J (2016) Trade induced technical change? The impact of Chinese imports on innovation, IT and productivity. *Rev. Econom. Stud.* 83(1):87–117.

Brynjolfsson E (1993) The productivity paradox of information technology. *Comm. ACM* 36(12):66–77.

Brynjolfsson E, Collis A, Eggers F (2019) Using massive online choice experiments to measure changes in well-being. *Proc. Natl. Acad. Sci. USA* 116(15):7250–7255.

Brynjolfsson E, Hitt L (1996) Paradox lost? Firm-level evidence on the returns to information systems spending. *Management Sci.* 42(4):541–558.

Brynjolfsson E, Hitt LM (2000) Beyond computation: Information technology, organizational transformation and business performance. *J. Econom. Perspect.* 14(4):23–48.

Brynjolfsson E, Hu YJ, Smith MD (2003) Consumer surplus in the digital economy: Estimating the value of increased product variety at online booksellers. *Management Sci.* 49(11):1580–1596.

Brynjolfsson E, Rock D, Syverson C (2021) The productivity J-curve: How intangibles complement general purpose technologies. *Amer. Econom. J. Macroeconom.* 13(1):333–372.

Carney S, Riveros I, Tully S (forthcoming) Made with AI: Consumer engagement with media containing AI disclosures. *J. Consumer Res.*

Caves RE (2000) *Creative Industries: Contracts Between Art and Commerce* (Harvard University Press, Cambridge, MA).

Chen J, Ke TT, Shin J (2026) Labeling AI-generated content on platforms: Misinformation, consumer inference, and creator incentives. Working paper, presented at the 2026 Summer Institute in Competitive Strategy, University of California, Berkeley.

Christensen CM (1997) *The Innovator's Dilemma* (Harvard Business School Press, Boston).

Conlon J, Schwardmann P (2026) Creative destruction: Human-AI competition in an experimental market. Preprint, arXiv:2610.18921.

Darby MR, Karni E (1973) Free competition and the optimal amount of fraud. *J. Law Econom.* 16(1):67–88.

Datta H, Knox G, Bronnenberg BJ (2018) Changing their tune: How consumers' adoption of online streaming affects music consumption and discovery. *Marketing Sci.* 37(1):5–21.

Davis FD (1989) Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quart.* 13(3):319–340.

de Rassenfosse G, Jaffe AB, Waldfogel J (2024) Intellectual property and creative machines. NBER Working Paper 32698, National Bureau of Economic Research, Cambridge, MA.

Demirci O, Hannane J, Zhu X (2025) Who is AI replacing? The impact of generative AI on online freelancing platforms. *Management Sci.* 71(10):8097–8108.

Feenstra RC (1994) New product varieties and the measurement of international prices. *Amer. Econom. Rev.* 84(1):157–177.

Friedrichsen J, Schwarz J, Clement M (2026) When music is made by AI: Effects on preferences and willingness to pay. CESifo Working Paper 12405, Munich.

Gans JS (2026) Copyright policy options for generative artificial intelligence. *J. Law Econom.* 69(1).

Ghose A, Lee H, Todri V, Adamopoulos P (2025) The impact of visual generative AI on advertising effectiveness. Working paper, New York University, New York.

Gilbert RJ, Newbery DMG (1982) Preemptive patenting and the persistence of monopoly. *Amer. Econom. Rev.* 72(3):514–526.

Goldberg S, Lam HT (2025) Generative AI in equilibrium: Evidence from a creative goods marketplace. MSI Working Paper 25-129, Marketing Science Institute, Boston.

Griliches Z (1957) Hybrid corn: An exploration in the economics of technological change. *Econometrica* 25(4):501–522.

Hitt LM, Brynjolfsson E (1996) Productivity, business profitability, and consumer surplus: Three different measures of information technology value. *MIS Quart.* 20(2):121–142.

Holmes TJ, Levine DK, Schmitz JA Jr (2012) Monopoly and the incentive to innovate when adoption involves switchover disruptions. *Amer. Econom. J. Microeconom.* 4(3):1–33.

Hui X, Reshef O, Zhou L (2024) The short-term effects of generative artificial intelligence on employment: Evidence from an online labor market. *Organ. Sci.* 35(6):1977–1989.

Lane T, Pickard H, Walker MJ, Heinrich T (2026) A silver lining? Consumer preferences over human-made and AI-generated production in two domains. Creative PEC Discussion Paper, https://doi.org/10.5281/zenodo.22111802.

Luminate (2026) 2025 Year-End Music Report. Luminate Data, Los Angeles.

Mankiw NG, Whinston MD (1986) Free entry and social inefficiency. *RAND J. Econom.* 17(1):48–58.

Mansfield E (1961) Technical change and the rate of imitation. *Econometrica* 29(4):741–766.

McFadden D (1978) Modelling the choice of residential location. Karlqvist A, Lundqvist L, Snickars F, Weibull JW, eds. *Spatial Interaction Theory and Planning Models* (North-Holland, Amsterdam), 75–96.

Nordhaus WD (2004) Schumpeterian profits in the American economy: Theory and measurement. NBER Working Paper 10433, National Bureau of Economic Research, Cambridge, MA.

Raj M, Berg JM, Seamans R (2026) The artificial intelligence disclosure penalty: Humans persistently devalue AI-generated creative writing. *J. Experiment. Psych. General.*

Reimers I, Waldfogel J (2026) AI and the quantity and usage of creative products: Have LLMs boosted creation of valuable books? NBER Working Paper 34777, National Bureau of Economic Research, Cambridge, MA.

Rosen S (1981) The economics of superstars. *Amer. Econom. Rev.* 71(5):845–858.

Small KA, Rosen HS (1981) Applied welfare economics with discrete choice models. *Econometrica* 49(1):105–130.

Spotify (2023) Modernizing our royalty system to drive an additional $1 billion toward emerging and professional artists. Spotify for Artists, November 21.

Suno (2026) Pricing. suno.com/pricing, accessed December 2026.

Taitler B, Ben-Porat O (2025) Braess's paradox of generative AI. *Proc. AAAI Conf. Artificial Intelligence* (AAAI Press, Washington, DC).

Ursu RM (2018) The power of rankings: Quantifying the effect of rankings on online consumer search and purchase decisions. *Marketing Sci.* 37(4):530–552.

Venkatesh V, Morris MG, Davis GB, Davis FD (2003) User acceptance of information technology: Toward a unified view. *MIS Quart.* 27(3):425–478.

Waldfogel J (2017) How digitization has created a golden age of music, movies, books, and television. *J. Econom. Perspect.* 31(3):195–214.

Wu J, Zhang Z, Mehra A (2026a) When is self-disclosure optimal? Incentives and governance of AI-generated content. Preprint, arXiv:2601.18654.

Wu S, Passananti J, Mittal V, Ding W, Zheng H, Zhao BY (2026b) An empirical analysis of AI slop in music streaming. Preprint, arXiv:2606.18052.

Yang SA, Zhang AH (2025) Generative AI and copyright: A dynamic perspective. Preprint, arXiv:2402.17801.

Yao F, Li C, Nekipelov D, Wang H, Xu H (2024) Human vs. generative AI in content creation competition: Symbiosis or conflict? Preprint, arXiv:2402.15467.

Zeira J (1998) Workers, machines, and economic growth. *Quart. J. Econom.* 113(4):1091–1117.

Zhang Y, Zhang T (2026) Generative AI as a non-convex supply shock: Market bifurcation and welfare analysis. Preprint, arXiv:2601.12488.

Zhou E, Lee D (2024) Generative artificial intelligence, human creativity, and art. *PNAS Nexus* 3(3):pgae052.

Zou T, Shi Z, Wu Y (2026) Welfare implications of democratization in content creation: Generative AI and beyond. *J. Marketing Res.*

### Press Sources

Daum News (2025) AI video moves to the front of marketing (in Korean). December 28. https://v.daum.net/v/20251228170313100.

Daum News (2026) "40% of ads to be made with AI in 2026" (in Korean). https://v.daum.net/v/4G9B7eIiaN.

Korea JoongAng Daily (2026) AI-created ballad "The Adult I Dreamed Of" tops Melon chart. https://www.koreajoongangdaily.com/entertainment/aigenerated-ballad-conquers-melon-chart/12973647.

Korea Times (2026a) AI music tops local chart: What you need to know. November 26. https://www.koreatimes.co.kr/amp/entertainment/music/20261126/ai-music-tops-local-chart-what-you-need-to-know.

Korea Times (2026b) AI-generated song's chart success draws mixed reactions. November 24. https://www.koreatimes.co.kr/entertainment/20261124/ai-generated-songs-chart-success-draws-mixed-reactions.

Kyunghyang Shinmun (2026) AI-composed and AI-sung song reaches No. 1 on Melon Top 100 for the first time (in Korean). November 13. https://www.khan.co.kr/article/202611131817001.

Nate News (2026) Debate over AI song at No. 1 (in Korean). November 30. https://m.news.nate.com/view/20261130n03593.

Segye Ilbo (2026) AI tops terrestrial music program (in Korean). November 30. https://www.segye.com/newsView/20261130515286.

### Data Availability

Melon weekly Top 100 charts and album pages (https://www.melon.com/chart/week/index.htm), January 1, 2024, to November 29, 2026, collected December 4, 2026. Replication code and data are available in the repository folder melon\_ai.
