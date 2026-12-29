::: {custom-style="Title"}
When Free Agents Call the Government: Zero Marginal Prices, Repeated Contact, and the Hidden Cost of AI Assistants
:::

::: {custom-style="Anon"}
Manuscript submitted for double-anonymous review
:::

::: {custom-style="AbstractHead"}
Abstract
:::

::: {custom-style="AbstractText"}
AI assistants can now place telephone calls for their users. In South Korea, where such assistants are offered free of charge, public officials report calls that repeat the same question for 20 to 30 minutes and resume minutes after being cut off. We ask who pays when an AI agent is free to its user. We model a citizen who contacts a public office repeatedly until a request is resolved or further attempts are no longer worth the cost. When citizens place their own calls, the time they spend limits how long they persist. A free agent removes that limit while the office continues to bear the cost of every call. We show that cheaper contact is not harmful in itself. In our numerical analysis, welfare first rises as the user's cost falls, because people with legitimate needs gain access, and then declines as that cost approaches zero, because additional calls resolve almost nothing. The source of harm is therefore the zero price of one more attempt, not the absence of a subscription fee. A flat fee reduces the number of users but leaves each remaining user's persistence unchanged. A charge per attempt equal to the office's handling cost restores the efficient outcome, a simple cap on attempts recovers most of the gain, and the charge is always at least as good as a ban. Free contact also discourages users from solving problems on their own. Raising the price increases such effort, but welfare peaks when the price equals the handling cost. We contribute to research on agentic information systems by showing that delegation shifts costs to counterparties who never chose to interact with an agent, and we offer testable predictions and guidance for platforms and governments.
:::

::: {custom-style="AbstractText"}
**Keywords:** AI agents; delegation; externalities; zero pricing; congestion; digital government; economics of information systems
:::

# 1. Introduction

On December 29, 2026, three unions representing South Korean public officials issued a joint demand: the government should immediately block AI assistants from calling public agencies. According to the unions, an assistant will repeat the same question for 20 to 30 minutes until it receives an answer, and if the official hangs up, it calls back within minutes (Korea Economic Daily 2026b). Earlier that month, the government had said that it would issue interim guidelines by the end of the year. Public debate has centered on whether officials should be allowed to end such calls.

That question matters, but it concerns what happens after the telephone rings. We ask an earlier one: why does it ring so often? Our answer begins with price. The assistants at the center of the dispute are free to their users. One popular application, Pickle, charges between $20 and $200 a month in the United States but offers its basic service in Korea at no charge (Edu-Focus 2026). A government-sponsored program launched on December 15, 2026 also provides free assistants, with no usage limit on general and public services, and is planned to run until at least 2030 (Sisun News 2026).

A free assistant is not a costless one. When a person calls a public office, two parties spend time: the caller and the official. An assistant eliminates the caller's share and leaves the official's untouched. Before such agents existed, the caller's own time acted as an informal limit on demand. Few people would spend an afternoon asking the same question. An agent will, because nobody's afternoon is at stake except the official's.

It is tempting to conclude that free AI is simply dangerous, or that users should be made to pay for it. Our analysis supports neither conclusion as stated. We develop a model in which a citizen contacts a public office repeatedly, each failed attempt lowers the chance that the next will succeed, and the citizen stops when another attempt is no longer worthwhile. We then let the cost of an attempt fall, as it does when an agent takes over the call. Three questions guide the analysis:

1. How does delegating contact to a free AI agent change the volume of contact that an organization receives?
2. Under what conditions does free provision reduce social welfare?
3. Which remedies limit the harm while preserving the benefits of access?

We report three main results. First, as the user's cost per attempt approaches zero, the expected number of attempts grows without bound, even though every user behaves sensibly and none intends harm. Second, the effect on welfare is not uniform. In our numerical analysis, welfare rises as contact becomes moderately cheaper and falls once it becomes almost free. Third, what matters is the price of *one more attempt*, not the price of the service. A monthly fee leaves the incentive to keep calling intact, whereas a charge per attempt, or a cap on attempts, addresses it directly. We also show that free contact crowds out users' own effort to resolve a problem before they turn to the office.

These results contribute to information systems research in three ways. Research on agentic systems has focused mainly on the relationship between a user and an agent (Baird and Maruping 2021). We draw attention to a third party, the counterparty, who bears the costs of delegation without having agreed to it. We also separate two meanings of "free" that are often confused, a zero subscription price and a zero marginal price, and show that only the second drives repeated contact. Finally, we link the economics of congestion and unsolicited communication to the design of AI agents, and we derive remedies that platforms and public agencies could implement.

# 2. Empirical Context

## 2.1. Free Assistants in Korea

The Korean case is useful because free voice-capable agents reached a large population within weeks and because public offices are obliged to answer. Table 1 describes the two offerings most relevant to the debate. Our account relies on press reports, and we use it to motivate the theory, not to test it.

**Table 1. Free AI Assistants in South Korea, December 2026**

| | Pickle | "AI for Everyone" program |
|:-----------|:---------------------|:------------------------------|
| Provider | Private company | Ministry of Science and ICT, with consortia led by SK Telecom, KT, and Kakao |
| Korean launch | October 14, 2026 | December 15, 2026 |
| Price to user | Free, with a daily usage limit | Free, with no usage limit on general and public services |
| Places calls | Yes | Yes, through SK Telecom's assistant; its own subscribers first |
| Reported scale | More than 1 million monthly users by December 10 | Target of 15 million users |

::: {custom-style="Note"}
*Sources.* Edu-Focus (2026), Sisun News (2026), Women's News (2026).
:::

Evidence on the burden is suggestive but incomplete. Seoul's 120 Dasan Call Center recorded 616 calls from AI agents between late October and December 15 (Korea Economic Daily 2026a). In an emergency survey of 708 call center workers conducted by a labor organization, 76.3% had received a call from an AI assistant in the previous two weeks, and 41.1% received at least one a day on average (Korea Economic Daily 2026b). One user boasted online of having used an assistant to take "five hours" from public officials (Kyunghyang Shinmun 2026). AI-placed calls to tax offices reportedly rose from 395 to 1,475 within a month, although the report does not say which offices were counted or how AI calls were identified (Sejung Ilbo 2026). We found no national count of AI-placed calls. The size of the problem has therefore not been established, and the survey, which was run by an interested party, should be read with care.

The price of the telephone call itself also matters, because an agent that is free to use may still run up a bill for its user. In Korea it does not at present. Pickle calls from numbers registered to the company, over the lines of a specialized carrier (IT Daily 2026), so the user's own plan is not involved. SK Telecom's assistant displays the user's own number, but its calls are free to the carrier's subscribers for the first six months (TechM 2026). For people who place their own calls, unlimited voice plans are common, and in April 2026 the government announced that unlimited calling would be extended to all users aged 65 and over (Money Today 2026). Whether Korean mobile service is cheap overall is disputed (Metro Seoul 2026), but the overall level matters less than the structure: one more call adds nothing to the bill. With the agent, the airtime, and the user's own time all costing nothing, little remains to limit repetition except the usage limits that providers choose to set. Section 5.8 examines how the zero prices interact.

Two features of the case shape our argument. The first is timing. AI-placed calls were being recorded in late October, whereas the government program began in mid-December. The program therefore cannot have caused the initial rise, although it could enlarge the problem. For this reason we study free provision in general, whoever supplies it. The second is that heavy use of public channels predates AI agents. Administrative appeals over information disclosure that were filed against the police by individuals who each filed ten or more in a year climbed from 140 in the period up to 2021 to 4,767 in 2023 before falling to 525 in 2024, and no link to AI has been reported (Law Times 2026). Public channels are themselves free to use, and agents amplify a weakness that already existed.

## 2.2. How Other Countries Differ

Korea is not the only country where people can use AI at no charge, but its arrangement is unusual. Table 2 compares it with five others. We chose them because public information was available, so the table is not a systematic sample.

**Table 2. Free AI in Six Countries**

| Country | What is free | Condition or limit | Agent calls | Reported strain on public offices |
|:------|:----------|:----------|:----------|:------------|
| Korea | Government-backed agents for the whole population; Pickle | No usage limit on general and public services in the government program; daily limit for Pickle | Yes, free | Repeated AI calls to call centers and officials |
| Japan | Pickle | Daily usage limit | Yes, free | None found |
| Malta | ChatGPT Plus or Microsoft 365 with Copilot for one year | Completion of an AI literacy course | Not part of the offer | None found |
| Singapore | One premium AI subscription for six months | Citizens aged 18 and above who complete an approved course | Not part of the offer | None found |
| Estonia | Learning application for upper secondary students | Education only; the application guides and does not supply answers | No | None found |
| United Kingdom | No national program identified; free tiers of commercial chatbots | Provider limits | Rare so far | Longer and more numerous written complaints, appeals, and claims |

::: {custom-style="Note"}
*Sources.* Al Jazeera (2026), Edu-Focus (2026), Women's News (2026), PuriMagic (2026), Expatax (2026), Resultsense (2026), Mothership (2026), AI Leap (2026), Loosemore (2026). "None found" means that our search returned no report. It does not mean that no strain exists.
:::

Three patterns stand out. First, governments elsewhere attach conditions that Korea does not. Malta and Singapore require a course and set an end date, and Estonia confines its application to learning. These conditions limit who receives the subsidy and for how long. They do not price an additional contact, so our model does not predict that they would prevent repetition if the subsidized tools could place calls.

Second, a national program is not necessary for the problem to arise. The United Kingdom has none that we could identify, yet councils, tribunals, and ombudsmen report rising demand. A review of 54 British services, itself conducted largely with AI tools, linked rising demand to AI in 15 of them (Loosemore 2026). The strain there comes mainly from written submissions, which chatbots have made cheap to produce. Bringing a claim to an employment tribunal, for example, costs nothing, and claims rose 39% in 2025–26, although the author also points to insufficient resources and other causes. What the two countries share is not a government subsidy. It is a public channel that is free to enter, combined with a technology that removes the effort of entering it.

Third, the British evidence warns against treating the additional demand as waste. In 38 of the 54 services, the review found good evidence of valid needs that had gone unmet, and 67% of disability benefit cases decided at a hearing went in the claimant's favor (Loosemore 2026). Some of the persistence that agents make possible corrects official mistakes.

These comparisons are descriptive. The countries differ in language, telephone habits, press attention, and the date on which agents arrived, so differences in reported strain cannot be attributed to price. One contrast is more promising. Pickle has been free in Korea and Japan, whereas paid plans in the United States were reported to start at $20 a month (PuriMagic 2026). The same product at different prices offers a starting point for the tests proposed in Section 6.

# 3. Related Literature

## 3.1. Delegation to Agentic Systems

Information systems research has long treated technology as a tool that people use. Agentic systems strain that view because they can accept rights and responsibilities and act with some independence (Baird and Maruping 2021), and because they challenge basic assumptions about how users and systems interact (Schuetz and Venkatesh 2020). Much of this work asks when people should delegate and how well the partnership performs. The person on the other end of the interaction has received less attention. When an agent calls a clinic, a restaurant, or a government office, that person also spends time and effort. We bring this counterparty into the analysis.

The closest study to ours is Schmitz et al. (2026), who introduce the term *agentic flooding* for surges in the volume or complexity of requests that are caused by AI agents and strain a government service. They document 84 cases across 11 jurisdictions, including one in Korea, and find that 87% involve inexpensive generation of legal text. They also caution that fees can reduce equitable access. Their aim is to describe where flooding occurs, and they make no causal claims. We complement their work with a formal model of when persistence becomes harmful and of how a price or a cap would change it, and we consider telephone calls, which require an official's attention in real time.

## 3.2. Congestion and Shared Resources

The idea that unpriced use leads to overuse is an old one. Pigou (1920) argued that activities imposing costs on others should carry a price that reflects those costs. Naor (1969) showed that customers who decide for themselves whether to join a queue create too much congestion, and that a toll can correct the problem. Mendelson (1985) and Mendelson and Whang (1990) extended this logic to computing services. Hardin (1968) described the depletion of open-access resources, while Ostrom (1990) showed that communities can avoid that outcome through well-designed rules. An official's attention is a shared resource of this kind: one caller's use leaves less for others, and turning people away is difficult.

Congestion models typically treat the cost of joining the queue as fixed, or at least as the user's own waiting time. AI agents break this link because the agent waits on the user's behalf. The queue no longer discourages those who lengthen it.

## 3.3. Effort as a Screen

Effort can carry information. In Spence (1973), a costly signal separates types because it costs some people more than others. Nichols and Zeckhauser (1982) applied related reasoning to public programs, arguing that a burdensome requirement may direct benefits to those who value them most. A field experiment in Indonesia found that requiring households to apply for aid improved targeting relative to automatic screening (Alatas et al. 2016). Other work is less favorable. Administrative burdens impose learning, psychological, and compliance costs on citizens (Moynihan et al. 2015), and higher application costs can screen out people whom disability programs are meant to help (Deshpande and Li 2019).

Generative AI weakens effort-based screens. Galdin and Silbert (2025) study an online labor market and find that written applications lost much of their value as signals once language models made writing cheap. We examine a related change with a different consequence. In their setting, the receiver loses information. In ours, the receiver also loses time, and loses it again with every attempt.

## 3.4. Zero Prices and Unsolicited Communication

People respond strongly to a price of zero, and more strongly than the savings alone would predict (Shampanier et al. 2007). Platforms have good reasons to set such prices, since free access on one side of a market can create value on another (Parker and Van Alstyne 2005, Rochet and Tirole 2003). These models account for the sides that a platform serves. A public office that receives calls from a platform's agents is not a customer on any side, so the platform has little reason to consider its costs.

Spam is the closest precedent. Rao and Reiley (2012) estimate that spam costs American firms and consumers almost $20 billion a year while earning spammers and their clients about $200 million worldwide. Proposed remedies include charging for e-mail (Kraut et al. 2005) and requiring senders to post a bond that recipients may claim (Loder et al. 2006). AI-placed calls differ from spam in one important respect: many are likely to serve a real need. A remedy that treats every call as unwanted would harm the people these assistants help most.

# 4. Model

## 4.1. Setup

A citizen has a request, such as a question about a benefit, that a public office may resolve. Resolution is worth $b$ to the citizen, where $b$ is uniformly distributed on $[0,1]$ across a unit mass of citizens. The citizen contacts the office by making one or more attempts. Each attempt costs the citizen $k>0$ and costs the office $c>0$ in staff time.

If attempts $1,\dots,n-1$ have failed, attempt $n$ succeeds with probability

$$q_n = q\,\delta^{\,n-1}, \qquad 0<q<1,\; 0<\delta<1.$$

EQNUM1

The declining probability reflects what repeated failure reveals. If an office has already said no several times, the request is probably one it cannot grant, or one that another call will not advance.

The citizen can make contact in two ways. A *direct* call costs $k_H$ per attempt, mostly in time spent waiting and talking. A call placed by an *agent* costs $k_A<k_H$ per attempt. When the agent is free and redials without supervision, $k_A$ is close to zero. The office's cost $c$ is the same in both cases. We relax this assumption in Section 5.4.

Let $S_n=\prod_{i=1}^{n}(1-q_i)$ denote the probability that the first $n$ attempts all fail, with $S_0=1$. If a citizen with value $b$ is willing to make up to $n$ attempts, expected social welfare from the request is

$$V_n(b;k)=\sum_{i=1}^{n} S_{i-1}\,\bigl(q_i b-k-c\bigr).$$

EQNUM2

The citizen's own payoff is the same expression without $c$. That missing term is the externality.

## 4.2. How Long Does the Citizen Persist?

The citizen makes attempt $n$ when its expected benefit covers its private cost, $q_n b\ge k$. Because $q_n$ falls with each failure, the citizen stops at the first attempt that fails this test. For $qb\ge k$, the maximum number of attempts, with $[x]$ denoting the integer part of $x$, is

$$\bar{n}(b,k)=1+\left[ \frac{\ln (qb/k)}{\ln (1/\delta)}\right] .$$

EQNUM3

A planner who also counts the office's time would apply the stricter test $q_n b\ge k+c$. The citizen therefore never makes too few attempts and often makes too many.

::: {custom-style="Proposition"}
**Proposition 1 (Persistence).** *For every $b>0$, both the maximum number of attempts and the expected number of attempts increase without bound as $k\to 0$. The efficient number of attempts remains bounded.*
:::

Proofs are in the appendix. Two observations help with interpretation. First, the result does not depend on bad intentions. A considerate person with an ordinary question will let a free agent try again because, from that person's position, trying again costs nothing. Second, the *expected* number of attempts also grows without limit, not only the maximum. Some requests will never be resolved by calling, and on those requests the agent never stops.

## 4.3. Is Free Contact Harmful?

Let $W(k)$ denote social welfare when all citizens face cost $k$ and choose their own persistence:

$$W(k)=\int_{0}^{1} V_{\bar{n}(b,k)}(b;k)\,db .$$

EQNUM4

::: {custom-style="Proposition"}
**Proposition 2 (Free contact).** *For any handling cost $c>0$, there is a threshold $\underline{k}>0$ such that welfare with the agent is lower than welfare with direct calls, $W(k_A)<W(k_H)$, whenever $k_A<\underline{k}$.*
:::

The reasoning is simple. The total benefit of a request can never exceed $b$, however many times the agent calls. The office's cost has no such ceiling. As attempts become free, benefits level off while costs continue to accumulate.

The proposition should not be read as a case against AI agents. It says that welfare *eventually* falls. For moderate values of $k_A$, an agent can do considerable good by allowing people to seek help who would otherwise have given up. How these forces balance depends on the parameters, which we now examine numerically.

## 4.4. Numerical Illustration

We set $q=0.40$, $\delta=0.70$, $c=0.05$, and $k_H=0.10$. These values were chosen to illustrate the mechanism and are not estimates. Table 3 shows what happens as the cost of an attempt falls.

**Table 3. Outcomes per Request as the User's Cost Falls**

| Cost per attempt | Share contacting | Expected attempts | Share resolved | Net user benefit | Office cost | Welfare |
|:--------------|------:|------:|------:|------:|------:|------:|
| 0.10 (direct) | 0.750 | 1.44 | 0.462 | 0.159 | 0.072 | 0.087 |
| 0.05 | 0.875 | 2.12 | 0.600 | 0.247 | 0.106 | 0.141 |
| 0.01 | 0.975 | 3.40 | 0.737 | 0.352 | 0.170 | 0.182 |
| 0.001 | 0.998 | 4.88 | 0.778 | 0.387 | 0.244 | 0.143 |
| 0.0001 | 1.000 | 6.29 | 0.784 | 0.392 | 0.315 | 0.077 |

::: {custom-style="Note"}
*Note.* Values follow from the model with $q=0.40$, $\delta=0.70$, and $c=0.05$. They are not empirical estimates.
:::

The first tenfold reduction, from 0.10 to 0.01, is good for society. More people make contact, the share of requests resolved rises from 46% to 74%, and welfare roughly doubles. The next hundredfold reduction undoes these gains. Expected attempts climb by 85%, from 3.40 to 6.29, but the share resolved rises by less than five percentage points. At a cost of 0.0001, welfare is lower than if the agent did not exist.

![](figure1.png){width=6.0in}

**Figure 1. Welfare as the Cost of an Attempt Approaches Zero**

::: {custom-style="Note"}
*Note.* Same parameters as Table 3. The cap and the charge are analyzed in Section 5.
:::

Figure 1 shows the full pattern. Without a remedy, welfare peaks when the cost of an attempt is about 0.011 and falls below the level under direct calling at about 0.00014. Where this threshold lies depends heavily on the office's handling cost. When $c=0.10$, the threshold is about 0.011, so even a modest reduction in the user's cost can do harm. When $c=0.02$, welfare remains above the direct-calling level at every cost we examined, down to one millionth. In offices where calls are quick to handle, a nearly free agent may be a clear improvement.

# 5. Remedies

## 5.1. Charging a Subscription Fee

An obvious response to a problem of free service is to stop making it free. Suppose the provider charges a flat fee $F$ for access to the agent, and citizens who do not subscribe call directly.

::: {custom-style="Proposition"}
**Proposition 3 (Flat fees).** *A flat fee does not change the number of attempts made by those who subscribe. If a positive share of citizens subscribes at some cost $k_A$, welfare still falls without bound as $k_A\to 0$.*
:::

Once the fee has been paid, another call is still free. A fee can help by sending some people back to direct calling, but it does not change the behavior of those who stay. It may even select for persistence, because the people most willing to pay are those with the most at stake. In our example with $k_A=0.0001$, a fee of 0.10 reduces the share of citizens using the agent from 100% to 87%, while expected attempts per user of the agent *rise* from 6.29 to 6.47.

## 5.2. Charging per Attempt

Suppose instead that each attempt carries a charge $t$, collected from the provider and passed on to the user.

::: {custom-style="Proposition"}
**Proposition 4 (Per-attempt charge).** *A charge equal to the office's handling cost, $t=c$, leads every citizen to make the efficient number of attempts.*
:::

This is Pigou's remedy applied to agent-initiated contact. A plain charge, however, also falls on people whose first call succeeds, and charging citizens to speak to their government is hard to defend. A refundable version avoids much of this difficulty. Suppose a deposit $t_n$ is forfeited only if attempt $n$ fails. The citizen continues when $q_n b-(1-q_n)t_n\ge k$, and setting

$$t_n=\frac{c}{1-q_n}$$

EQNUM5

reproduces the efficient rule exactly. The deposit resembles the attention bond of Loder et al. (2006), except that its return depends on whether the request was resolved and not on whether the recipient welcomed the message. In practice, the office should not alone decide which attempts "failed," since it could then collect deposits by refusing requests.

## 5.3. Capping Attempts

Charges require billing systems and legal authority. A cap on the number of attempts per request is simpler.

::: {custom-style="Proposition"}
**Proposition 5 (Caps).** *Suppose $q\ge 2c$. As $k_A\to 0$, the best uniform cap, with $[x]$ again denoting the integer part, is*

$$\bar{N}=1+\left[ \frac{\ln (q/2c)}{\ln (1/\delta)}\right] .$$

EQNUM6

*Under any finite cap, welfare is bounded below, so the unlimited losses described in Proposition 2 cannot occur.*
:::

A cap is a blunt instrument because it treats urgent and trivial requests alike. Even so, it performs well. Table 4 compares the remedies when attempts are almost free. The best cap allows four attempts and achieves 94% of the welfare obtained under the per-attempt charge. The formula also offers practical guidance: the cap should be tighter where calls are costly to handle and looser where persistence is often rewarded.

**Table 4. Remedies When Attempts Are Almost Free ($k_A=0.0001$)**

| Policy | Expected attempts | Share resolved | Office cost | Welfare |
|:-----------------------------|------:|------:|------:|------:|
| No remedy | 6.29 | 0.784 | 0.315 | 0.077 |
| Ban (all calls made directly) | 1.44 | 0.462 | 0.072 | 0.087 |
| Flat fee, $F=0.10$ | 5.64 | 0.684 | 0.282 | 0.103 |
| Cap of two attempts | 1.60 | 0.568 | 0.080 | 0.204 |
| Cap of four attempts | 2.38 | 0.700 | 0.119 | 0.231 |
| Per-attempt charge, $t=c$ | 2.12 | 0.600 | 0.106 | 0.247 |

::: {custom-style="Note"}
*Note.* Fees and charges are transfers and are excluded from welfare.
:::

## 5.4. Banning Agents and Automating the Office

The unions have asked for AI calls to be blocked. A ban does solve the congestion problem, but it sends every citizen back to direct calling, including those for whom calling is hardest.

::: {custom-style="Proposition"}
**Proposition 6 (Charge versus ban).** *For every citizen, and for any direct calling cost $k_H\ge k_A$, welfare under the per-attempt charge $t=c$ is at least as high as welfare under a ban.*
:::

The result holds person by person, so it continues to hold when calling costs differ across citizens. The gap is widest for those with the highest $k_H$, such as people with hearing or speech impairments, older people, and those who cannot make calls during working hours. According to press reports, use of Pickle is growing quickly among people in their sixties and seventies (Women's News 2026). For such users, a ban removes a means of access, not a convenience.

A different approach is to let the office answer with an AI agent of its own. Automation lowers $c$, which helps for any given number of attempts. It does not affect the user's stopping rule in Equation (3), however, and Proposition 2 holds for *any* positive handling cost. Automation therefore buys time. Without a limit on attempts, two tireless agents may simply talk to each other at public expense.

## 5.5. What Happens to Users' Own Effort?

So far, the only alternative to using an agent has been to call in person. In practice, people can often solve a problem themselves by reading the instructions, checking a website, or gathering the right documents before asking. A free agent competes with this effort as well. When contact costs nothing, it can be easier to let the agent keep calling than to look for the answer.

To capture this choice, suppose a citizen can resolve the request without the office by spending effort worth $e>0$. The citizen compares the payoff from self-help, $b-e$, with the payoff from contacting the office, $U(b,k)$, which is Equation (2) without $c$ and evaluated at the citizen's own stopping point. Self-help is chosen when $e\le \hat{e}(b,k)=b-U(b,k)$.

::: {custom-style="Proposition"}
**Proposition 7 (Effort).** *The range of effort that citizens are willing to make, $[0,\hat{e}(b,k)]$, shrinks as the cost of an attempt falls. Under the per-attempt charge $t=c$, the choice between self-help and contact is efficient. Without the charge, citizens choose self-help too rarely.*
:::

Free contact therefore creates a second distortion. It not only prolongs calling but also draws in people who could have managed without the office. The size of this effect can be substantial. If $e$ is uniformly distributed on $[0,1]$, the parameters used above imply that 34% of citizens rely on self-help when they must call in person, but only 11% do so when the agent is almost free. The per-attempt charge raises this share to 25%. It does not return to its original level, nor should it, because some of the effort that agents replace was never worth making.

This behavior may look like laziness, but the model requires no such assumption. People economize on effort when a substitute is free, and they would do so whatever their character. The remedy is accordingly to change the price they face and not to blame them for responding to it.

## 5.6. How High Should the Price Be?

If a price of zero discourages effort, one might conclude that a higher price is always better. The model allows us to examine this directly. Let $t$ be the price per attempt. Citizens may now choose among four options: solving the problem themselves, using the agent, calling in person, or doing nothing. Substituting the price into the cutoff from Section 5.5 gives the relationship between price and effort,

$$\hat{e}(b,t)=b-\max\{U(b,k_A+t),\,U(b,k_H)\} .$$

EQNUM7

::: {custom-style="Proposition"}
**Proposition 8 (Optimal price).** *Suppose $c<k_H-k_A$. As the price per attempt rises, the effort that citizens are willing to make never falls. Social welfare, however, never falls as $t$ rises toward $c$ and never rises beyond that point. The optimal price is $t=c$.*
:::

Figure 2 illustrates the result. The share of citizens who rely on self-help rises with the price, from 11% when attempts are free to 25% at $t=c$ and 34% at $t=0.10$. Welfare follows a different path. It more than doubles, from 0.121 to 0.284, as the price rises from zero to the office's handling cost, and then declines. Once the price exceeds the cost saving that the agent offers, $k_H-k_A$, citizens return to calling in person, and welfare drops to 0.187.

![](figure2.png){width=6.3in}

**Figure 2. Effort and Welfare as Functions of the Price per Attempt**

::: {custom-style="Note"}
*Note.* $q=0.40$, $\delta=0.70$, $c=0.05$, $k_H=0.10$, $k_A=0.0001$; $b$ and $e$ are independent and uniformly distributed on $[0,1]$. Welfare includes the option of self-help and is therefore not comparable with Tables 3 and 4.
:::

More effort is thus not the same as a better outcome. Beyond $t=c$, a higher price still induces effort, but that effort costs citizens more than the official time it saves. Some people give up on requests worth pursuing. The aim of the price is to make users take account of the burden they place on others, not to make them work as hard as possible.

The *form* of the price also matters. The best flat fee in this example yields welfare of 0.206, only 72% of the level achieved by the best per-attempt price, even though it reduces the share of citizens using the agent to 34%. An expensive subscription excludes many people and still leaves the remaining users with no reason to stop. A high price is therefore not a substitute for a price on the right action.

## 5.7. What Would the Price Be in Korea?

Proposition 8 has a practical advantage. The optimal price depends on the office's handling cost alone, provided that the agent remains cheaper to use than calling in person. A regulator does not need to know how much citizens value their requests or how quickly the chance of success declines. We therefore use public data from Seoul's 120 Dasan Call Center to approximate $c$ in Korean won (KRW).

Agents at the center handled 7.9 calls per hour between January and September 2026 (Seoul Shinmun 2026a), or about 7.6 minutes of staff time per call, including after-call work and time between calls. The foundation spent KRW 21.3 billion on wages, severance, and performance pay in 2025 (Seoul Shinmun 2026b) and had 406 staff in post (120 Dasan Call Foundation 2025). This implies about KRW 52.5 million per employee per year, or KRW 349 per minute at the standard 209 paid hours per month. For calls answered by public officials and not by call center agents, we use the 2026 average monthly income of all public officials, KRW 5.95 million (Government Employees Pension Service 2026), or KRW 474 per minute.

**Table 5. Approximate Handling Cost of a Call in Korea (KRW)**

| | Call center agent | Average public official |
|:--------------------------|------:|------:|
| Staff cost per minute | 349 | 474 |
| Typical call (7.6 minutes) | 2,650 | 3,600 |
| Repeated questioning (20 minutes) | 6,970 | 9,490 |
| Repeated questioning (30 minutes) | 10,460 | 14,230 |

::: {custom-style="Note"}
*Note.* Authors' calculations from the sources cited in the text, using 209 paid hours per month. The first column averages over all foundation staff, not only agents. We assume that a call to a public official takes as long as a call to the center. Officials' income excludes the employer's pension contributions and overhead.
:::

Table 5 suggests a price of roughly KRW 2,600 to 3,600 for a call of typical length. These figures cover staff time only. As a check, the foundation's entire 2024 budget divided by the 5.35 million contacts it handled outside its chatbot was about KRW 6,000 per contact. This average includes fixed costs that an additional call does not create, so we regard it as an upper reference point. Because the calls that concern officials are the long ones, a price per minute, of about KRW 350 to 470, would track the burden more closely than a uniform price per call.

The same data place the problem in proportion. If the 616 AI calls recorded at the center were of typical length, they used about 78 hours of staff time, worth some KRW 1.6 million. If every one lasted 30 minutes, the total was 308 hours and KRW 6.4 million. They also made up only about 0.15% of the calls the center would normally handle over a comparable period. The recorded burden at this center was therefore small. The case for pricing rests on how contact may grow as free agents spread, and on offices that were not counted, and not on the cost observed so far.

## 5.8. Which Zero Price Matters?

Free airtime was common in Korea before AI agents arrived, because many mobile plans include unlimited voice calling. It therefore cannot explain the recent surge alone. Is the free agent the cause, then, or the combination of the two? We use the model to separate them. Without an agent, a citizen bears the time cost $k_H=0.10$. With one, the cost falls to $k_A=0.0001$. If airtime is charged, each call costs more. At a reported Korean rate of KRW 1.98 per second (SBS News 2018), a call of 7.6 minutes costs about KRW 900, or 34% of the handling cost in Table 5. We therefore set airtime at 0.017, the same share of the handling cost, and treat it as a payment to the carrier. Airtime may be free to the user because of an unlimited plan or, as with the Korean agents described in Section 2.1, because the provider absorbs it.

**Table 6. Free Agents and Free Airtime**

| | Expected calls per request | Agency cost | Welfare |
|:--------------------------|------:|------:|------:|
| No agent, airtime charged | 1.28 | .064 | .094 |
| No agent, airtime free | 1.44 | .072 | .087 |
| Free agent, airtime charged | 3.00 | .150 | .230 |
| Free agent, airtime free | 6.29 | .315 | .077 |

::: {custom-style="Note"}
*Note.* Same parameters as Table 3. Airtime is 0.017 per call when charged and zero when free.
:::

Free airtime alone adds only 0.16 calls per request, because people still have to spend their own time. A free agent alone adds 1.72. Together they add 5.01, far more than the sum of the two. The agent is thus the larger factor, and free airtime turns a tolerable increase into a harmful one. In the model, then, no surge occurs without AI agents. The result also points to a practical lever. Providers now absorb the airtime of agent calls, and passing it on to users would restore part of the missing price without any new charge by the government.

Two qualifications follow. First, what matters is that another call by the agent is free, not that the agent is free to obtain. An agent sold for a flat monthly fee would leave each user's persistence unchanged as long as airtime is free (Proposition 3), although fewer people would have one. Second, removing the agent is not the best response. Doing so would raise welfare only from .077 to .087, because many people with legitimate needs would no longer call. Keeping the agent and restoring a modest price on each call would raise it to .230.

# 6. Empirical Implications

The model yields predictions that could be tested as the Korean case unfolds. Table 7 lists seven predictions, together with events that offer useful variation. We have not conducted these tests.

**Table 7. Testable Predictions and Research Designs**

| Prediction | Source of variation | Data needed |
|:-----------------------------|:-----------------------------|:---------------------|
| P1. Access to free agent calling increases contact with public offices | Local offices adopted restrictions on AI calls on different dates; compare offices before and after. SK Telecom subscribers received the government program's calling feature first | Daily calls by office, with caller numbers |
| P2. A subscription fee reduces the number of users but not attempts per remaining user | Pickle's planned paid tier in the first half of 2027 (Women's News 2026) | Call logs by user |
| P3. Attempts per request fall when users approach a binding limit | Pickle's daily usage limit, which resets at 4 a.m. (Edu-Focus 2026) | Call times and remaining allowance |
| P4. The last attempts on a request seldom resolve it | Position of each attempt within a request | Call records linked by request |
| P5. Free agent calling reduces self-help before contact | Same comparisons as in P1 | Visits to official help pages; share of calls whose answer is already published |
| P6. Repeated contact is lower where callers pay for airtime | End of SK Telecom's six months of free agent calls | Agent calls per user before and after |
| P7. Paying a subscription lowers the number of users but not persistence, for the same product | Pickle, free in Korea and Japan and paid in the United States | Attempts per request by country |

The seventh prediction holds the product constant while its price varies, although the countries differ in many other respects. The sixth prediction separates the price of airtime from the price of the agent, and it can be tested only if SK Telecom begins to charge when the free period ends.

Three features of the setting affect measurement. Calls from Pickle carry the company's registered numbers (IT Daily 2026), so offices could identify them from their own call logs. Calls from SK Telecom's assistant carry the user's number and cannot be identified in this way. That assistant also cannot dial special numbers or the nationwide numbers that many call centers use (TechM 2026), so a comparison across carriers is informative only for offices reached through ordinary local numbers. Restrictions on AI calls offer a further source of variation. Twelve of Seoul's 25 districts had adopted them by late December 2026 (Urban Talk 2026), and Jungnang District did so on November 30, ahead of the others (Korea Economic Daily 2026a). Because districts may have acted in response to rising calls, a study would need to examine trends before adoption.

The second prediction is the most informative. If attempts per user fall sharply after a flat fee is introduced, our emphasis on the marginal price is misplaced. Because the free tier is expected to remain, researchers will need to account for selection into the paid tier. If contact grows equally among users who face different prices, technology and not price is the more likely explanation. Any such study should measure resolved requests as well as call volume. A policy that reduces calls by turning away people with real needs would otherwise be mistaken for a success.

# 7. Discussion

## 7.1. Implications for Theory

Our first contribution is to place the counterparty within the study of agentic systems. Research on delegation usually asks whether an agent serves its user well. In our model it does, and that is precisely the difficulty. An agent that is loyal, patient, and free will press its user's case past the point at which society benefits. Alignment with the user is not the same as alignment with everyone the agent contacts.

The second contribution is to clarify what "free" means. Zero subscription prices attract users, whereas zero marginal prices sustain repeated contact. The two often occur together, which makes them easy to confuse, but they call for different remedies.

The third is to show that lower interaction costs can have opposite effects at different levels. Earlier work tends to treat frictions as either useful screens or harmful burdens. Our analysis suggests that both views can be right. Removing most of the friction from an interaction may help people, whereas removing the last of it prolongs contact and displaces effort that users could have made themselves.

## 7.2. A Lesson from Public Assistance

The debate over free AI in Korea recalls a much older one about public assistance in the United States. A long-standing criticism holds that assistance can weaken the incentive to work: when support is available without effort, and is withdrawn as earnings rise, effort becomes less rewarding. Murray (1984) argued that well-intended programs failed because their designers overlooked responses of this kind, and a large literature has since examined these incentive effects (Moffitt 1992).

Free AI invites the same concern in a different form. A free assistant removes two costs at once, the money that a service would normally require and the effort that a task would normally demand. Proposition 7 shows what follows. People make less effort to solve problems themselves, and they let the agent call again and again because doing so costs them nothing. The effect may be described as a disincentive to self-help. If Korea continues to expand free assistants without any limit on repeated contact, our model suggests that, where calls are costly to handle, the policy is likely to fail by its own standard. A program meant to improve access to public services would make those services harder to reach.

The parallel has limits that should be stated plainly. First, our result concerns the effort people make to resolve a request, not their willingness to hold a job. Whether free AI also reduces work effort more broadly is an open question that this paper does not address. Second, whether American public assistance failed remains contested, and the record varies widely across programs. In a study of 133 policy changes, Hendren and Sprung-Keyser (2020) find that direct investments in the health and education of low-income children delivered especially high returns, and that many paid for themselves. The lesson we draw is therefore about design: free provision goes wrong when a program fails to anticipate how people will respond. Third, free AI adds a problem of its own. When a person relies on an agent instead of making an effort, the cost of that choice falls directly on a third party, the official who must answer the call.

We can state the prediction in a form that evidence could reject. By failure we mean that public offices serve citizens worse with free agents than without them. If free agents spread while repeated contact stays free, three signs should appear together: calls should rise much faster than resolved requests, human callers should find it harder to reach an official, and fewer people should look for answers on their own before calling. If calls and resolved requests rise together, or if human callers wait no longer than before, the prediction is wrong for Korea. Failure is also avoidable. In our model, the same free assistant produces the lowest welfare of the policies in Table 4 when attempts are unlimited, and close to the highest when attempts are capped at four. The outcome depends on the design of the program and not on the decision to offer AI for free.

## 7.3. Voice Before Powerful Offices

So far we have treated the cost of calling as time. For some offices it may also be psychological. A tax office holds intimate details of a person's life, and a caller may worry about saying something careless that invites a closer look. The worry grows with each call and each minute, so it acts as a cost per attempt, just as time does. An agent that speaks for the caller removes both. In our model the worry is a higher $k_H$, and it changes the assessment of free agents. If hesitation raises $k_H$ from 0.10 to 0.20, only half of citizens call directly instead of three-quarters, and the share of requests resolved falls from 46% to 25%. Welfare without agents drops to .023, well below the .077 obtained when agents are free and unlimited. For citizens who are afraid to call, even an unrestricted agent is better than none, and an agent capped at four attempts is much better still (.231).

This possibility connects our analysis to critical social theory, which has a long history in information systems research (Ngwenyama and Lee 1997). Habermas (1984, 1987) distinguished communicative action, in which people seek mutual understanding by giving reasons that others may question, from strategic action, which aims only at a result. He also warned that administrative power can displace communication in everyday life. An agent that helps an intimidated citizen ask a question, understand the answer, or contest a decision may serve the emancipatory purpose in his work, because it lowers a barrier to being heard.

The same theory explains why repetition does not serve that purpose. An agent that asks one question for 30 minutes is not offering reasons or responding to them. It is applying pressure, which is strategic action in Habermas's sense. The official on the line, often a call center worker with little authority, is not the source of the power being resisted. An agent also cannot answer for the sincerity of what it says. Access to a first hearing and freedom to repeat without limit are therefore different goods, and only the first has a claim to be called emancipatory. This supports a cap over a ban. Refusing all AI calls, as tax offices have been instructed to do (Sejung Ilbo 2026), restores the barrier for those who find it hardest to call.

Research on American taxpayers supports parts of this argument. In a national survey of self-employed taxpayers, those who had been audited reported more fear, threat, and caution when thinking about the Internal Revenue Service (IRS) than a comparable group that had not, although average fear was modest in both groups, at 4.0 and 3.4 on a nine-point scale (Erard et al. 2018). A review of paid preparers lists fear of an audit, and the belief that a preparer reduces its risk, among the reasons people hire one (Book 2007). Preparers may therefore be a precedent for the agent as a shield. In another setting, people with a record of contact with the criminal justice system were less likely to deal with institutions that keep formal records, such as hospitals and banks (Brayne 2014). People also report less fear of disclosing information when they believe they are speaking to a computer and not to a person (Lucas et al. 2014).

Other evidence counsels caution. In a field experiment with the IRS, Bhargava and Manoli (2015) found that an additional mailing, simpler information, and clearer statements of benefits raised claims of a tax credit, whereas attempts to reduce the perceived costs of stigma, application, and audits did not. Nor is the shield secure. In a reporter's test of Pickle, an agent calling a person it had been told was a stranger gave out its user's mobile number without asking for consent (EBN 2026). Finally, a shield can protect concealment as well as privacy. In experiments that included a tax reporting task, people were more willing to seek dishonest outcomes when they could give an AI system a general goal instead of explicit instructions (Köbis et al. 2025). We found no study of whether fear of disclosure leads taxpayers to send an AI agent in their place, in Korea or elsewhere, and the reported rise in AI calls to tax offices could equally reflect lines that are hard to reach. The question deserves a direct test.

## 7.4. Implications for Practice and Policy

For platforms, the results favor building restraint into the agent. Limits on repeated calls about the same request, waiting periods before redialing, and clear identification of the caller as an AI would all address the source of the problem. Such measures should cost platforms little and could prevent the broader bans now under discussion.

The results also bear on how assistants are priced. In a market without free assistants, fewer people would use agents to make calls, and the total burden would probably be smaller. That observation does not justify high prices as such. A costly subscription with unlimited calling leaves the marginal price at zero, whereas an inexpensive service that charges for each call beyond a modest allowance does not. Because the efficient price depends on the *recipient's* handling cost, a provider that sets prices to cover its own costs or to earn a profit will reach it only by coincidence.

For governments, the analysis suggests an order of action. The first step is to require disclosure and set a cap on attempts, since a cap captures most of the available gain and is easy to explain. The right to end a call is a useful complement, but it is not enough on its own because an agent can redial. The second step is a charge or refundable deposit, levied on providers, for attempts beyond the cap. The third is a dedicated digital channel through which agents can submit requests without occupying a telephone line. At every step, people who rely on an assistant because of a disability should be exempt. Seoul's call center already makes an exception of this kind (Korea Economic Daily 2026a).

Governments that fund free assistants have an additional responsibility. A program's budget records what it costs to supply the service, but not what it costs the offices that receive the calls. We recommend estimating this second cost before such a program is launched. We found no public record showing whether this was done in Korea, and we draw no conclusion about what officials considered.

## 7.5. Limitations

Several limitations deserve mention. The model assumes that all requests are legitimate, and Section 5.5 assumes that self-help always succeeds. Deliberate harassment would strengthen the case for limits, but it might require penalties as well as prices. We treat the handling cost as constant, although a crowded office may face rising costs and longer waits, which would make the externality larger. We do not model competition among platforms, or a provider's decision about whether to pass a charge on to users. Real services may also impose usage limits, as Pickle does, so the user's cost of another attempt is not always zero. Finally, except for the cost estimates in Section 5.7 and the airtime rate in Section 5.8, the numerical results illustrate a mechanism. They do not measure the welfare effect of AI assistants in Korea, and the claim that free provision is a root cause of the reported surge remains a hypothesis until it is tested.

# 8. Conclusion

A telephone call to a public office once cost both parties something. AI agents have removed the cost on one side only. When assistants are free, users have no reason to stop, and the bill goes to officials and to the other citizens waiting in line. This is not an argument against free assistants. They can open doors for people whom public services have long been slow to reach. It is an argument for attaching a cost, or a limit, to the one action that burdens others: trying again. Neither free calling nor free public services began with the agent, but the agent brings them together in a way that no human caller could. The assistant can remain free. The hundredth call should not.

# Appendix. Proofs

**Proof of Proposition 1.** From Equation (3), $\bar{n}(b,k)\ge \ln(qb/k)/\ln(1/\delta)$, which tends to infinity as $k\to0$. The expected number of attempts is $E[N]=\sum_{i=1}^{\bar{n}}S_{i-1}$. Because $\sum_i q\delta^{i-1}$ converges and each $q_i<1$, the product $S_\infty=\prod_{i\ge1}(1-q_i)$ is strictly positive. As $S_{i-1}\ge S_\infty$ for all $i$, we have $E[N]\ge S_\infty\, \bar{n}(b,k)\to\infty$. The planner makes attempt $n$ only if $q_n b\ge k+c$. The efficient maximum is therefore at most $1+\ln(qb/c)/\ln(1/\delta)$ when $qb\ge c$, and zero otherwise, for every $k$. ∎

**Proof of Proposition 2.** The probability that a request is ever resolved is at most one, so expected gross benefit is at most $b$, and total gross benefit is at most $\int_0^1 b\,db=1/2$. Dropping the user's own cost, and using the bound from the previous proof,

$$W(k)\le \frac{1}{2}-c\,S_\infty\int_{1/2}^{1} \bar{n}(b,k)\,db .$$

The integral tends to infinity as $k\to0$, so $W(k)\to-\infty$. Since $W(k_H)$ is finite, there is a $\underline{k}>0$ such that $W(k)<W(k_H)$ for all $k<\underline{k}$. ∎

**Proof of Proposition 3.** The fee is sunk when the citizen decides whether to make attempt $n$, so the stopping rule $q_n b\ge k_A$ does not depend on $F$. Let $U(b,k)$ denote the citizen's payoff before the fee. A citizen subscribes if $U(b,k_A)-F\ge U(b,k_H)$. Since $U$ is nonincreasing in $k$, anyone who subscribes at some cost $k_0$ also subscribes at every lower cost. If the set of subscribers $A$ has positive measure at $k_0$, then for all $k_A\le k_0$ the office's cost is at least $c\,S_\infty\int_A \bar{n}(b,k_A)\,db$, which tends to infinity as $k_A\to0$. Total gross benefit remains at most $1/2$. ∎

**Proof of Proposition 4.** With charge $t=c$, the citizen makes attempt $n$ if and only if $q_n b\ge k+c$. The terms $q_i b-k-c$ in Equation (2) decrease in $i$, so $V_n(b;k)$ is maximized by including exactly those attempts for which the term is nonnegative. The two rules coincide. ∎

**Proof of Proposition 5.** As $k_A\to0$, every citizen with $b>0$ uses all $N$ permitted attempts. Integrating Equation (2) over $b$ gives $W_N=\sum_{i=1}^{N}S_{i-1}(q_i/2-c)$. Raising the cap from $N-1$ to $N$ changes welfare by $S_{N-1}(q_N/2-c)$, which is nonnegative if and only if $q\delta^{N-1}\ge 2c$. Because $q_N$ is decreasing, the largest $N$ that satisfies this condition is optimal, which gives Equation (6). For any finite cap and any $k_A\le k_H$, welfare is at least $-N(k_H+c)$. ∎

**Proof of Proposition 6.** Fix $b$ and let $m=\bar{n}(b,k_H)$ be the number of attempts the citizen is willing to make directly, with $m=0$ if the citizen does not call. By Proposition 4, welfare under the charge is $\max_n V_n(b;k_A)\ge V_m(b;k_A)$. Because $k_A\le k_H$, Equation (2) gives $V_m(b;k_A)\ge V_m(b;k_H)$, which is welfare under the ban. ∎

**Proof of Proposition 7.** For any fixed stopping point, the citizen's payoff is nonincreasing in $k$, so its maximum $U(b,k)$ is as well. Hence $\hat{e}(b,k)=b-U(b,k)$ is nondecreasing in $k$ and falls, weakly, as $k$ falls. Self-help imposes no cost on the office, so the planner prefers it when $b-e\ge \bar{V}(b;k)$, where $\bar{V}(b;k)=\max_n V_n(b;k)$. With $t=c$, the citizen's payoff from contact equals $\bar{V}(b;k)$ by Proposition 4, and the two criteria coincide. Without the charge, $U(b,k)\ge \bar{V}(b;k)$ because the citizen omits $c$, so $\hat{e}(b,k)$ is no greater than the efficient cutoff. ∎

**Proof of Proposition 8.** Since $U(b,k_A+t)$ is nonincreasing in $t$, $\hat{e}(b,t)$ is nondecreasing. For welfare, fix $(b,e)$ and consider each margin on which a price increase can change behavior. (i) A citizen using the agent drops attempt $n$ when $q_n b=k_A+t$. The welfare contribution of that attempt is proportional to $q_n b-k_A-c=t-c$, so dropping it raises welfare if $t<c$ and lowers it if $t>c$. Giving up contact altogether is the case $n=1$. (ii) A citizen switches from the agent to self-help when $b-e=U(b,k_A+t)$. The citizen's payoff from the agent differs from its contribution to welfare by $(c-t)E[N]$, so the switch changes welfare by $(c-t)E[N]$, which is positive if $t<c$ and negative if $t>c$. (iii) A citizen switches from the agent to direct calling when $t=k_H-k_A>c$. The private cost per attempt, and hence the number of attempts, is unchanged, but the real cost per attempt rises from $k_A+c$ to $k_H+c$, so welfare falls. Between these margins, a change in $t$ is only a transfer. Welfare is therefore nondecreasing for $t<c$ and nonincreasing for $t>c$. ∎

# References

::: {custom-style="Ref"}
120 Dasan Call Foundation (2025) Report on major operations, 332nd extraordinary session, Seoul Metropolitan Council (September), https://mas.smc.seoul.kr/attach/record/SEOUL/appendix/a11/A0069643.pdf. [In Korean.]

AI Leap (2026) Factsheet: AI Leap (April 1), https://e-estonia.com/wp-content/uploads/factsheet_ai_leap_1_04_26.pdf.

Al Jazeera (2026) What is 'AI for All', South Korea's free alternative to ChatGPT? (December 17), https://www.aljazeera.com/news/2026/12/17/what-is-ai-for-all-south-koreas-free-alternative-to-chatgpt.

Alatas V, Banerjee A, Hanna R, Olken BA, Purnamasari R, Wai-Poi M (2016) Self-targeting: Evidence from a field experiment in Indonesia. *J. Political Econom.* 124(2):371–427.

Baird A, Maruping LM (2021) The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. *MIS Quart.* 45(1):315–341.

Bhargava S, Manoli D (2015) Psychological frictions and the incomplete take-up of social benefits: Evidence from an IRS field experiment. *Amer. Econom. Rev.* 105(11):3489–3529.

Book L (2007) Study of the role of preparers in relation to taxpayer compliance with internal revenue laws. *National Taxpayer Advocate 2007 Annual Report to Congress*, vol. 2 (Taxpayer Advocate Service, Washington, DC).

Brayne S (2014) Surveillance and system avoidance: Criminal justice contact and institutional attachment. *Amer. Sociol. Rev.* 79(3):367–391.

Deshpande M, Li Y (2019) Who is screened out? Application costs and the targeting of disability programs. *Amer. Econom. J. Econom. Policy* 11(4):213–248.

EBN (2026) "It even gives out my number?" Gaps in the AI assistant Pickle (December 26), https://www.ebn.co.kr/news/articleView.html?idxno=1735149. [In Korean.]

Edu-Focus (2026) Pickle, $200 a month in the U.S. but free in Korea: When will it start charging? (November 30), https://www.edu-focus.com/news/570365. [In Korean.]

Erard B, Kasper M, Kirchler E, Olsen J (2018) What influence do IRS audits have on taxpayer attitudes and perceptions? Evidence from a national survey. *National Taxpayer Advocate 2018 Annual Report to Congress*, vol. 2 (Taxpayer Advocate Service, Washington, DC), 77–130.

Expatax (2026) Malta offers eligible residents a free year of ChatGPT Plus or Microsoft Copilot, https://expatax.mt/malta-offers-residents-a-free-year-of-chatgpt-plus/.

Galdin A, Silbert J (2025) Making talk cheap: Generative AI and labor market signaling. Working paper, arXiv:2511.08785.

Government Employees Pension Service (2026) Average standard monthly income of all public officials, 2026 (April 30), https://www.geps.or.kr/notiCommunication_notice_center/41683. [In Korean.]

Habermas J (1984) *The Theory of Communicative Action, Volume 1: Reason and the Rationalization of Society*. McCarthy T, trans. (Beacon Press, Boston).

Habermas J (1987) *The Theory of Communicative Action, Volume 2: Lifeworld and System*. McCarthy T, trans. (Beacon Press, Boston).

Hardin G (1968) The tragedy of the commons. *Science* 162(3859):1243–1248.

Hendren N, Sprung-Keyser B (2020) A unified welfare analysis of government policies. *Quart. J. Econom.* 135(3):1209–1318.

IT Daily (2026) AI assistants need telephone numbers too: The arrival of the "agent carrier" (November 25), https://www.itdaily.kr/news/articleView.html?idxno=243198. [In Korean.]

Köbis N, Rahwan Z, Rilla R, Supriyatno BI, Bersch C, Ajaj T, Bonnefon JF, Rahwan I (2025) Delegation to artificial intelligence can increase dishonest behaviour. *Nature* 646(8083):126–134.

Korea Economic Daily (2026a) Why public officials now miss their most difficult callers (December 19), https://www.hankyung.com/article/2026121895141. [In Korean.]

Korea Economic Daily (2026b) "The same question for 30 minutes, and another call after hanging up" (December 29), https://www.hankyung.com/article/202612297855i. [In Korean.]

Kraut RE, Sunder S, Telang R, Morris J (2005) Pricing electronic mail to solve the problem of spam. *Human–Comput. Interaction* 20(1–2):195–223.

Kyunghyang Shinmun (2026) "Endless complaints" until the desired answer: Unions urge government to block AI assistants (December 29), https://www.khan.co.kr/article/202612291620001/. [In Korean.]

Law Times (2026) Abuse of information disclosure requests grows though 8 in 10 appeals are dismissed (December 23), https://www.lawtimes.co.kr/news/articleView.html?idxno=231519. [In Korean.]

Loder T, Van Alstyne M, Wash R (2006) An economic response to unsolicited communication. *Adv. Econom. Anal. Policy* 6(1).

Loosemore T (2026) Agentic flooding: What we know, and what to do in response. Briefing note, Public Digital (December 15), https://loosemore.com/wp-content/uploads/2026/12/pd-x-agentic-flooding-15-dec-2026.pdf.

Lucas GM, Gratch J, King A, Morency LP (2014) It's only a computer: Virtual humans increase willingness to disclose. *Comput. Human Behav.* 37:94–100.

Mendelson H (1985) Pricing computer services: Queueing effects. *Comm. ACM* 28(3):312–321.

Mendelson H, Whang S (1990) Optimal incentive-compatible priority pricing for the M/M/1 queue. *Oper. Res.* 38(5):870–883.

Metro Seoul (2026) Are Korean mobile charges the most expensive? A misunderstanding created by partial statistics (September 28), https://www.metroseoul.co.kr/article/20260928500525. [In Korean.]

Moffitt R (1992) Incentive effects of the U.S. welfare system: A review. *J. Econom. Literature* 30(1):1–61.

Money Today (2026) Ministry of Science and ICT guarantees basic telecommunications access for all (April 9), https://www.mt.co.kr/tech/2026/04/09/2026040814021475861. [In Korean.]

Mothership (2026) Free 6 months' access to premium AI tools for S'poreans who take selected courses from Sep. 16 (September 16), https://mothership.sg/2026/09/free-6-months-access-premium-ai-tools-singapore/.

Moynihan D, Herd P, Harvey H (2015) Administrative burden: Learning, psychological, and compliance costs in citizen-state interactions. *J. Public Admin. Res. Theory* 25(1):43–69.

Murray C (1984) *Losing Ground: American Social Policy, 1950–1980* (Basic Books, New York).

Naor P (1969) The regulation of queue size by levying tolls. *Econometrica* 37(1):15–24.

Ngwenyama OK, Lee AS (1997) Communication richness in electronic mail: Critical social theory and the contextuality of meaning. *MIS Quart.* 21(2):145–167.

Nichols AL, Zeckhauser RJ (1982) Targeting transfers through restrictions on recipients. *Amer. Econom. Rev.* 72(2):372–377.

Ostrom E (1990) *Governing the Commons: The Evolution of Institutions for Collective Action* (Cambridge University Press, Cambridge, UK).

Parker GG, Van Alstyne MW (2005) Two-sided network effects: A theory of information product design. *Management Sci.* 51(10):1494–1504.

Pigou AC (1920) *The Economics of Welfare* (Macmillan, London).

PuriMagic (2026) Pickle, the AI secretary that also makes phone calls, reaches about 400,000 monthly users in Korea in 40 days (November 30), https://purimagic.substack.com/p/aipickle4040. [In Japanese.]

Rao JM, Reiley DH (2012) The economics of spam. *J. Econom. Perspect.* 26(3):87–110.

Resultsense (2026) OpenAI Malta deal gives residents free ChatGPT Plus for a year (May 18), https://www.resultsense.com/news/2026-05-18-openai-malta-national-chatgpt-plus-deal/.

Rochet JC, Tirole J (2003) Platform competition in two-sided markets. *J. Eur. Econom. Assoc.* 1(4):990–1029.

SBS News (2018) LG Uplus quietly charges for calls to public institutions (July 21), https://news.sbs.co.kr/news/endPage.do?news_id=N1004856647. [In Korean.]

Schmitz C, Hammond L, Chan A (2026) Characterizing agentic flooding of government services. *Proc. AAAI/ACM Conf. AI, Ethics, Soc.* 9(4):2266–2278.

Schuetz S, Venkatesh V (2020) Research perspectives: The rise of human machines: How cognitive computing systems challenge assumptions of user-system interaction. *J. Assoc. Inform. Systems* 21(2):460–482.

Sejung Ilbo (2026) National Tax Service troubled by AI proxy calls, up from 395 to 1,475 in a month (December 21), https://www.sejungilbo.com/news/articleView.html?idxno=61631. [In Korean.]

Seoul Shinmun (2026a) Dasan 120 reports a 96% response rate, but 3 in 10 calls never reach an agent (November 5), https://m.go.seoul.co.kr/news/2026/11/05/20261105500283. [In Korean.]

Seoul Shinmun (2026b) Agent vacancies persist at 120 Dasan Call (November 5), https://m.go.seoul.co.kr/news/2026/11/05/20261105500107. [In Korean.]

Shampanier K, Mazar N, Ariely D (2007) Zero as a special price: The true value of free products. *Marketing Sci.* 26(6):742–757.

Sisun News (2026) "AI for Everyone," a free AI assistant for all citizens, officially launches (December 15), https://www.sisunnews.co.kr/news/articleView.html?idxno=251716. [In Korean.]

Spence M (1973) Job market signaling. *Quart. J. Econom.* 87(3):355–374.

TechM (2026) Hands-on: Can SK Telecom's A.ll replace Pickle and Muse? (December 16), https://www.techm.kr/news/articleView.html?idxno=158371. [In Korean.]

Urban Talk (2026) "Call us yourself, not through AI": Public offices struggle with AI assistants (December 26), https://urban-talk.com/View.aspx?No=4374934. [In Korean.]

Women's News (2026) Pickle reaches one million users (December 15), https://www.womennews.co.kr/news/articleView.html?idxno=285735. [In Korean.]
:::
