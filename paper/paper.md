::: {custom-style="Title"}
Free in Korea, Paid in America: Fear, Zero Pricing, and the Hidden Cost of AI Agents That Make Calls
:::

::: {custom-style="Anon"}
Manuscript submitted for double-anonymous review
:::

::: {custom-style="AbstractHead"}
Abstract
:::

::: {custom-style="AbstractText"}
AI agents can now place telephone calls on behalf of their users. In South Korea these agents are free, offered by a private application and by a government program that its minister described as probably the first in the world to serve every citizen. In the United States, comparable agents have been sold by subscription. Korean public officials now report AI calls that repeat the same question for 20 to 30 minutes and resume minutes after being cut off. We develop a model in which a citizen contacts a public office until a request is resolved or another attempt is no longer worthwhile. Two barriers have limited such persistence: the price of another call, in time or money, and the fear of a powerful office. A free agent removes both, while the office still bears the cost of every call. We show that the two effects reinforce each other. In our numerical example, removing fear alone adds 1.1 calls per request and removing the price alone adds 0.4, but removing both adds 5.3. We also show that a paid model yields higher welfare than a free one once calls become cheap enough for the user, because a subscription keeps minor requests from being delegated. The paid model remains incomplete, however, since subscribers persist just as long as users of a free agent. A charge per attempt equal to the office's handling cost is efficient, and a cap on attempts recovers most of the gain even when the agent is free. Drawing on Habermas, we argue that an agent serves emancipation when it helps an intimidated citizen to be heard, but not when it repeats a demand without limit. National programs of free AI should therefore preserve this relief from fear while placing a price or a limit on repetition.
:::

::: {custom-style="AbstractText"}
**Keywords:** AI agents; delegation; fear; externalities; free and paid provision; congestion; digital government; economics of information systems
:::

# 1. Introduction

On December 29, 2026, three unions representing South Korean public officials called on the government to block AI assistants from telephoning public agencies. The unions reported that an assistant may repeat the same question for 20 to 30 minutes until it receives an answer, and that it calls back within minutes when an official hangs up (Korea Economic Daily 2026b). The public debate that followed has mostly concerned whether officials should be allowed to end such calls.

In this paper we step back and ask why these calls are so frequent in the first place. We begin with price, because this is where Korea differs most visibly from the United States. In Korea, AI agents that make telephone calls are free. Pickle, one of the most popular, costs between $20 and $200 a month in the United States but offers its basic service in Korea at no charge (Edu-Focus 2026). On December 15, 2026, the Korean government added its own program, which provides free assistants with no usage limit on general and public services (Sisun News 2026). The minister in charge told the cabinet that offering AI agents to every citizen would probably be a first in the world (Money Today 2026b). Meta, by contrast, has made calling available in its Muse assistant only to paying subscribers in the United States, at prices that start at $20 a month (Digital Trends 2026).

Doubts about free provision were raised within the Korean government itself. At the same cabinet meeting, two weeks before the launch, President Lee Jae-myung asked officials to find a method that would not burden citizens but would not be free either, remarking that people tend not to value what they receive for nothing (Money Today 2026b). We share the concern, although our argument is a different one. The main difficulty we see is that a free agent uses the time of someone other than its owner.

When a person telephones a public office, both the caller and the official give up time. An AI agent relieves the caller of this cost but does nothing for the official. Until recently, the caller's own time kept demand in check, since few people are willing to spend an afternoon asking the same question. An agent has no such reluctance.

Time is not the only thing that has held callers back. Some public offices are intimidating. A tax office, for example, holds intimate details of a person's life, and a caller may worry about saying something careless that invites closer scrutiny. Because this worry returns with every call, it also discourages repeated contact. An agent that speaks on the caller's behalf removes it, which for some citizens may be the most valuable thing the agent does. We therefore view the Korean case as the combined result of two changes. The agent relieves people of the fear of calling, and the zero price leaves them with little reason to stop.

To study this combination, we develop a model in which a citizen contacts a public office repeatedly. Each failed attempt lowers the chance that the next one will succeed, and the citizen stops when a further attempt is no longer worthwhile. We use the model to compare a free agent, as in Korea, with one sold by subscription, as in the United States. Three questions guide the analysis:

1. How do fear and price together determine how often citizens contact a public office through an AI agent?
2. When does free provision lead to a worse outcome than paid provision?
3. Which remedies limit the harm while preserving the benefits of access?

The analysis yields four main results. First, the expected number of attempts grows without bound as the user's cost per attempt approaches zero, even when every user behaves sensibly and means no harm. Second, fear and price reinforce each other. If only one of these barriers is removed, the other still restrains the caller and the effect is limited, but when both are removed the number of calls rises by far more than the sum of the two separate effects. Relief from fear improves welfare when each call carries the right price and reduces it when calls are almost free. Third, once calls are cheap enough for the user, any subscription price produces higher welfare than free provision, because citizens with minor requests no longer hand them to an agent. Fourth, a subscription is only a partial remedy, since those who subscribe persist just as long as users of a free agent. A charge per attempt or a cap on attempts deals with the problem more directly, and in our example a free agent with a cap performs better than a subscription without one.

We contribute to information systems research in four ways. Most work on agentic systems examines the relationship between a user and an agent (Baird and Maruping 2021). We draw attention to a third party, the counterparty, who bears part of the cost of delegation without having agreed to it. We also distinguish two meanings of "free" that are easily confused: a zero subscription price affects who uses an agent, while a zero marginal price affects how long each user persists. Korean users currently enjoy both, whereas American subscribers enjoy only the second. In addition, we bring the fear of powerful offices into the same model as price, which allows us to be more precise about the sense in which AI agents may empower citizens. Finally, we connect the economics of congestion and unsolicited communication with the design of AI agents and derive remedies that platforms and public agencies could adopt.

# 2. Empirical Context

## 2.1. The Free Model in Korea

Korea offers a useful setting for two reasons. Free agents that place calls attracted a large number of users within weeks, and public offices are obliged to answer the telephone. Table 1 compares the two Korean services most relevant to the debate with two services offered in the United States. The account in this section relies on press reports and serves to motivate the theory. It is not a test of it.

**Table 1. Free and Paid Provision of AI Agents That Place Calls, December 2026**

| | Korea: Pickle | Korea: "AI for Everyone" | U.S.: Pickle | U.S.: Meta Muse |
|:---------|:-----------|:-----------|:-----------|:-----------|
| Provider | Private company | Ministry of Science and ICT, with groups led by SK Telecom, KT, and Kakao | Private company | Private company |
| Price of calling | Free | Free | Paid plans, $20 to $200 a month | Paid plans only, from $20 a month |
| Limit on use | Daily limit | None on general and public services | Limits vary by plan | Weekly allowance; no separate limit on calls reported |
| Calling began | October 14 | December 15, SK Telecom subscribers first | Not established | November 12 |
| Reported scale | More than 1 million monthly users by December 10 | Target of 15 million users | Not found | Not found |

::: {custom-style="Note"}
*Sources.* Digital Trends (2026), Edu-Focus (2026), PuriMagic (2026), Sisun News (2026), Women's News (2026). Calling in the Korean program is provided through SK Telecom's assistant.
:::

The available evidence on the burden is suggestive but incomplete. Seoul's 120 Dasan Call Center recorded 616 calls from AI agents between late October and December 15 (Korea Economic Daily 2026a). In a survey of 708 call center workers carried out by a labor organization, 76.3% said they had received a call from an AI assistant in the previous two weeks, and 41.1% said they received at least one a day on average (Korea Economic Daily 2026b). AI-placed calls to tax offices reportedly increased from 395 to 1,475 within a month, but the report does not explain which offices were counted or how the calls were identified (Sejung Ilbo 2026). We found no national count. The size of the problem is therefore unknown, and the survey should be read with some caution because the organization that conducted it has an interest in the outcome.

Whether an agent's calls are truly free to the user also depends on who pays for the telephone line. At present, Korean users do not. Pickle calls from numbers registered to the company over the lines of a specialized carrier (IT Daily 2026), so the user's own plan is not involved. SK Telecom's assistant displays the user's number, but its calls are free to the carrier's subscribers for the first six months (TechM 2026). People who place their own calls often have unlimited voice plans, and in April 2026 the government announced that unlimited calling would be extended to all users aged 65 and over (Money Today 2026a). Since the agent, the line, and the user's own time all cost nothing, little remains to discourage repeated calls except the usage limits that providers choose to impose. We estimate the importance of the price of airtime in Section 5.7.

The timing of events is worth noting as well. AI-placed calls were already being recorded in late October, whereas the government program did not begin until mid-December. The program cannot have caused the initial rise, although it may enlarge the problem by extending the same zero price to a much larger population. For this reason, we study free provision in general, regardless of who supplies it.

## 2.2. The Paid Model in the United States

In the United States, providers have tended to put calling behind a payment. Muse is free for ordinary use, but only paying subscribers can ask it to place calls. Meta's own examples of whom it might call include a government office, the Department of Motor Vehicles (Digital Trends 2026). In effect, Meta charges for the one feature that takes up another person's time.

We found no American report of public offices being overwhelmed by calls from AI agents. This is weak evidence, because Muse began to offer calling only on November 12 and a problem may exist without having been reported. There are also signs of related strain. Complaints to the Consumer Financial Protection Bureau have risen about fivefold in recent years, and a cross-national study associates this rise with inexpensive AI-generated text, without claiming that AI caused it (TechCrunch 2026). British public bodies report similar pressure from written complaints and appeals (Loosemore 2026). These cases are in line with our argument, since chatbots that write text are widely available at no charge.

Korea is not the only country to subsidize AI. Malta and Singapore provide subscriptions for a fixed period to people who complete a course, and Estonia provides a learning application to students (AI Leap 2026, Expatax 2026, Mothership 2026), but these programs come with conditions that the Korean program lacks. Korea and the United States also differ in their institutions, telephone prices, and habits, so any difference in outcomes could not be attributed to price alone. We therefore use the comparison to define two pricing models, which we analyze in theory, and we suggest empirical tests in Section 6.

# 3. Related Literature

## 3.1. Delegation to Agentic Systems

Information systems research has traditionally treated technology as a tool that people use. Agentic systems fit this view less well, because they can accept rights and responsibilities and act with some independence (Baird and Maruping 2021) and because they challenge basic assumptions about how users and systems interact (Schuetz and Venkatesh 2020). Much of the resulting work asks when people should delegate and how well the partnership performs. Less attention has been paid to the person on the other end of the interaction, who also spends time and effort when an agent calls a clinic, a restaurant, or a government office.

The study closest to ours is Schmitz et al. (2026), who use the term *agentic flooding* for surges in the volume or complexity of requests that are caused by AI agents and strain a government service. They document 84 cases across 11 jurisdictions, including one in Korea, and find that 87% involve the inexpensive generation of legal text. They also caution that fees can reduce equitable access. Their purpose is to describe where flooding occurs, and they make no causal claims. We complement their work with a formal model that shows when persistence becomes harmful and how a price or a cap would change it. We also focus on telephone calls, which demand an official's attention in real time.

## 3.2. Congestion and Shared Resources

The idea that unpriced use leads to overuse has a long history. Pigou (1920) argued that activities imposing costs on others should carry a price that reflects those costs. Naor (1969) showed that customers who decide for themselves whether to join a queue create too much congestion and that a toll can correct the problem, and Mendelson (1985) and Mendelson and Whang (1990) extended this reasoning to computing services. Hardin (1968) described the depletion of open-access resources, while Ostrom (1990) showed that communities can avoid this outcome through well-designed rules. The attention of public officials is a shared resource of the same kind.

Models of congestion usually assume that people who join a queue pay at least with their own waiting time. This assumption no longer holds when an agent waits on the user's behalf, and the queue then stops discouraging the people who lengthen it.

## 3.3. Effort as a Screen

Effort can also convey information. In Spence (1973), a costly signal separates types because it costs some people more than others. Nichols and Zeckhauser (1982) applied related reasoning to public programs and argued that a burdensome requirement may direct benefits to those who value them most. Consistent with this view, a field experiment in Indonesia found that requiring households to apply for aid improved targeting relative to automatic screening (Alatas et al. 2016). Other studies emphasize the drawbacks. Administrative burdens impose learning, psychological, and compliance costs on citizens (Moynihan et al. 2015), and higher application costs can screen out people whom disability programs are meant to help (Deshpande and Li 2019).

Generative AI weakens screens that rely on effort. Galdin and Silbert (2025) study an online labor market and find that written applications lost much of their value as signals once language models made writing cheap. The change we examine is related, but its consequence is different. In their setting the receiver loses information, whereas in ours the receiver loses time as well, and does so again with each new attempt.

## 3.4. Zero Prices and Unsolicited Communication

People respond more strongly to a price of zero than the savings alone would predict (Shampanier et al. 2007). Platforms have good reasons to set such prices, because free access on one side of a market can create value on another (Parker and Van Alstyne 2005, Rochet and Tirole 2003). These models, however, consider only the sides that a platform serves. A public office that receives calls from a platform's agents is not a customer on any side, and the platform has little reason to take its costs into account.

The closest precedent is spam. Rao and Reiley (2012) estimate that spam costs American firms and consumers almost $20 billion a year, while spammers and their clients earn about $200 million worldwide. Proposed remedies include charging for e-mail (Kraut et al. 2005) and requiring senders to post a bond that recipients may claim (Loder et al. 2006). Calls placed by AI agents differ from spam in that many of them probably serve a real need. A remedy that treated all of them as unwanted would harm the people whom these assistants help most.

## 3.5. Fear of Powerful Offices

People may avoid an office for reasons other than time or money. In a national survey of self-employed American taxpayers, those who had been audited reported more fear, threat, and caution when thinking about the Internal Revenue Service (IRS) than a comparable group that had not, although average fear was modest in both groups, at 4.0 and 3.4 on a nine-point scale (Erard et al. 2018). A review of paid preparers lists fear of an audit, together with the belief that a preparer reduces its risk, among the reasons people hire one (Book 2007). Paid preparers may thus be an early example of what an AI agent could offer to an anxious taxpayer. In a different setting, people who had been in contact with the criminal justice system were less likely to deal with institutions that keep formal records, such as hospitals and banks (Brayne 2014). People also report less fear of disclosing information when they believe they are speaking to a computer (Lucas et al. 2014).

Not all of the evidence points in this direction. In a field experiment with the IRS, Bhargava and Manoli (2015) found that an additional mailing, simpler information, and clearer statements of benefits raised claims of a tax credit, whereas attempts to reduce the perceived costs of stigma, application, and audits did not. We also found no study, in Korea or elsewhere, of whether fear of disclosure leads taxpayers to send an AI agent in their place. We therefore treat fear as an assumption of the model and derive consequences that can be tested.

# 4. Model

## 4.1. Setup

Consider a citizen with a request, such as a question about a benefit, that a public office may be able to resolve. Resolution is worth $b$ to the citizen, where $b$ is uniformly distributed on $[0,1]$ across a unit mass of citizens. The citizen contacts the office by making one or more attempts, each of which costs the citizen $k>0$ and costs the office $c>0$ in staff time.

If attempts $1,\dots,n-1$ have failed, attempt $n$ succeeds with probability

$$q_n = q\,\delta^{\,n-1}, \qquad 0<q<1,\; 0<\delta<1.$$

EQNUM1

The probability declines because repeated failure is informative. When an office has already said no several times, it is likely that the request cannot be granted or that another call will not help.

The citizen can make contact in two ways. A *direct* call costs $k_H$ per attempt, mostly in time spent waiting and talking. A call placed by an *agent* costs $k_A<k_H$ per attempt. When the agent is free and redials without supervision, $k_A$ is close to zero. We assume that the office's cost $c$ is the same in both cases and return to this assumption in Section 5.5.

Let $S_n=\prod_{i=1}^{n}(1-q_i)$ denote the probability that the first $n$ attempts all fail, with $S_0=1$. If a citizen with value $b$ is willing to make up to $n$ attempts, expected social welfare from the request is

$$V_n(b;k)=\sum_{i=1}^{n} S_{i-1}\,\bigl(q_i b-k-c\bigr).$$

EQNUM2

The citizen's own payoff is the same expression without $c$. This omitted term is the externality.

## 4.2. How Long Does the Citizen Persist?

The citizen makes attempt $n$ when its expected benefit covers its private cost, $q_n b\ge k$. Because $q_n$ falls with each failure, the citizen stops at the first attempt that fails this test. For $qb\ge k$, the maximum number of attempts, with $[x]$ denoting the integer part of $x$, is

$$\bar{n}(b,k)=1+\left[ \frac{\ln (qb/k)}{\ln (1/\delta)}\right] .$$

EQNUM3

A planner who also counts the office's time would apply the stricter test $q_n b\ge k+c$. The citizen therefore never makes too few attempts and often makes too many.

::: {custom-style="Proposition"}
**Proposition 1 (Persistence).** *For every $b>0$, both the maximum number of attempts and the expected number of attempts increase without bound as $k\to 0$. The efficient number of attempts remains bounded.*
:::

All proofs are in the appendix. The result does not depend on bad intentions. A considerate person with an ordinary question will let a free agent try again, because from that person's point of view another attempt costs nothing. It is also worth stressing that the *expected* number of attempts, and not only the maximum, grows without limit. Some requests can never be resolved by calling, and for these the agent has no reason to stop.

## 4.3. Is Free Contact Harmful?

Let $W(k)$ denote social welfare when all citizens face cost $k$ and choose their own persistence:

$$W(k)=\int_{0}^{1} V_{\bar{n}(b,k)}(b;k)\,db .$$

EQNUM4

::: {custom-style="Proposition"}
**Proposition 2 (Free contact).** *For any handling cost $c>0$, there is a threshold $\underline{k}>0$ such that welfare with the agent is lower than welfare with direct calls, $W(k_A)<W(k_H)$, whenever $k_A<\underline{k}$.*
:::

The intuition is that the benefit of a request can never exceed $b$, however many times the agent calls, whereas the cost to the office has no upper limit. As attempts become free, benefits level off while costs continue to accumulate.

This proposition is not an argument against AI agents as such, because it says only that welfare *eventually* falls. For moderate values of $k_A$, an agent can do considerable good by helping people who would otherwise have given up. How these forces balance depends on the parameters, and we now turn to a numerical example.

## 4.4. Numerical Illustration

We set $q=0.40$, $\delta=0.70$, $c=0.05$, and $k_H=0.10$. These values were chosen to illustrate the mechanism and are not estimates. Table 2 shows what happens as the cost of an attempt falls.

**Table 2. Outcomes per Request as the User's Cost Falls**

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

The first tenfold reduction, from 0.10 to 0.01, benefits society. More people make contact, the share of requests resolved rises from 46% to 74%, and welfare roughly doubles. A further hundredfold reduction reverses these gains. Expected attempts climb by 85%, from 3.40 to 6.29, but the share resolved rises by less than five percentage points. At a cost of 0.0001, welfare is lower than it would be without the agent.

Figure 1 shows the full pattern. Without a remedy, welfare peaks when the cost of an attempt is about 0.011 and falls below the level under direct calling at about 0.00014. This threshold depends heavily on the office's handling cost. When $c=0.10$, it is about 0.011. When $c=0.02$, welfare remains above the direct-calling level at every cost we examined, down to one millionth.

![](figure1.png){width=5.4in}

**Figure 1. Welfare as the Cost of an Attempt Approaches Zero**

::: {custom-style="Note"}
*Note.* Same parameters as Table 2. The cap and the charge are analyzed in Section 5.
:::

# 5. Fear, Price, and Remedies

## 5.1. Fear and Price Together

Our central result concerns the two barriers that a free agent removes. So far we have treated the cost of an attempt as a single number, and we now separate its components. Let $\varphi\ge 0$ be the psychological cost that a citizen bears on each call to a powerful office, and let $t\ge 0$ be the price of a call. An agent that speaks in the citizen's place and shields the citizen from scrutiny removes $\varphi$, whereas an agent that merely dials and leaves the citizen exposed does not. Each attempt therefore costs $k_A+\varphi+t$, where either barrier may be present or absent. Let $E[N]$ denote the expected number of attempts per request at a given cost.

::: {custom-style="Proposition"}
**Proposition 3 (Two barriers).** *Suppose $\varphi>0$ and $t>0$. (a) When $k_A$ is sufficiently small, removing both barriers increases $E[N]$ by more than the sum of the increases from removing each one alone, and the difference grows without bound as $k_A\to0$. (b) Under the charge $t=c$, removing fear never lowers welfare. When calls are free, removing fear lowers welfare whenever $k_A$ is sufficiently small.*
:::

The intuition is straightforward. Callers who are no longer afraid but must pay for each call still have a reason to stop, and so do callers who pay nothing but remain afraid. Once both barriers are gone, nothing holds them back. Table 3 gives an example in which fear costs as much per call as the time spent on an ordinary call, $\varphi=0.10$.

**Table 3. Fear and Price as Joint Barriers**

| | Calls per request | Change in calls | Share resolved | Welfare |
|:--------------------------------|------:|------:|------:|------:|
| Fear remains, calls charged | 1.00 | – | 0.348 | 0.098 |
| Fear remains, calls free | 1.44 | +0.44 | 0.462 | 0.087 |
| Fear removed, calls charged | 2.12 | +1.12 | 0.600 | 0.247 |
| Fear removed, calls free | 6.29 | +5.29 | 0.784 | 0.077 |

::: {custom-style="Note"}
*Note.* $\varphi=0.10$, $t=c=0.05$, $k_A=0.0001$; other parameters as in Table 2. Changes are relative to the first row. Fear is a real cost and enters welfare; the charge is a transfer and does not.
:::

Removing the price alone adds 0.44 calls per request and removing the fear alone adds 1.12, for a total of 1.55 when computed before rounding. Removing both adds 5.29, more than three times as many. The pattern is similar for other values of fear: when it costs half as much, the joint effect is 4.85 against a sum of 1.36, and when it costs half as much again, 5.62 against 1.78. Neither factor is therefore sufficient to explain the Korean case. An account based only on price overlooks why people are eager to let an agent speak for them, and an account based only on fear does not explain why the agent keeps calling.

The welfare results suggest that the two barriers should be treated differently. When calls carry a price, removing fear raises welfare from 0.098 to 0.247, the largest gain in the table. (Section 5.3 shows that this price is the efficient one.) When calls are free, the same change lowers welfare from 0.087 to 0.077. Fear keeps people with legitimate needs from calling and serves no useful purpose in the model once calls are properly priced. A price, on the other hand, makes callers take account of the burden they place on others. The best policy in the model is therefore to remove the fear and keep the price.

Fear also weakens the case for a ban. Suppose that citizens who call a powerful office in person bear both the time cost and the fear, so that $k_H=0.20$. Only half of them then call, 25% of requests are resolved, and welfare is 0.023. For these citizens, even an unlimited free agent (0.077) is better than none, and an agent limited to four attempts is much better still (0.231).

## 5.2. Free Versus Paid Provision

We next compare the two pricing models. Under free provision, every citizen may use the agent at no charge. Under paid provision, the provider charges a flat fee $F$ for access, and citizens who do not subscribe call directly.

::: {custom-style="Proposition"}
**Proposition 4 (Free versus paid).** *(a) For any fee $F>0$, welfare under paid provision is higher than under free provision whenever $k_A$ is sufficiently small. (b) A fee does not change the number of attempts made by those who subscribe. If a positive share of citizens subscribes at some cost $k_A$, welfare under paid provision still falls without bound as $k_A\to 0$.*
:::

Part (a) states the case against free provision. A fee leads citizens with minor requests to call in person, where their own time limits how long they persist. When the agent is free, the same citizens delegate, and even a trivial request can produce a long series of calls because another attempt costs them nothing. Part (b) states the limitation of the paid model, which is that another call is still free once the fee has been paid.

Table 4 illustrates both parts. To express a $20 subscription in the units of the model, we compare it with the cost of handling a typical call in Korea, KRW 2,650 (Section 5.7). At an assumed exchange rate of KRW 1,320 to the dollar, $20 is worth about ten such calls, or 0.50. The fee per request is lower for subscribers who have several requests a month.

**Table 4. Free and Paid Agents Compared**

| | Share using agent | Calls per agent user | Calls per request | Share resolved | Welfare |
|:--------------------------|------:|------:|------:|------:|------:|
| No agent | 0% | – | 1.44 | 0.462 | 0.087 |
| Free agent | 100% | 6.29 | 6.29 | 0.784 | 0.077 |
| $20 a month, 10 requests | 94% | 6.41 | 5.99 | 0.734 | 0.090 |
| $20 a month, 4 requests | 84% | 6.50 | 5.46 | 0.659 | 0.108 |
| $20 a month, 2 requests | 59% | 6.67 | 4.10 | 0.535 | 0.125 |
| Free agent, four attempts at most | 100% | 2.38 | 2.38 | 0.700 | 0.231 |

::: {custom-style="Note"}
*Note.* Same parameters as Table 2. Requests are per subscriber per month. The fee is a transfer to the provider and does not enter welfare directly.
:::

The free agent produces the most calls and the lowest welfare. Each of the paid cases does better, and each also does better than having no agent at all. The improvement comes entirely from a smaller number of users. In fact, those who subscribe call slightly *more* often than users of the free agent, because the people most willing to pay are those with the most at stake.

This comparison calls for two qualifications. One is that the paid model gains part of its advantage by leaving requests unresolved, as the share resolved falls from 78% to as little as 54%. The other is that the ranking depends on the burden that a call imposes. If the handling cost is 0.01 instead of 0.05, free provision yields 0.329, which is more than the paid model yields at a fee of 0.125 (0.327) or 0.25 (0.288), because access is then worth more than the time it uses. Free AI is thus not harmful in general, but it can be when it makes repeated demands on people whose time is costly. The last row of the table suggests a better design. A free agent limited to four attempts resolves 70% of requests and yields almost twice the welfare of the best paid case.

## 5.3. Charging per Attempt

Suppose instead that each attempt carries a charge $t$, collected from the provider and passed on to the user.

::: {custom-style="Proposition"}
**Proposition 5 (Per-attempt charge).** *A charge equal to the office's handling cost, $t=c$, leads every citizen to make the efficient number of attempts.*
:::

This is Pigou's remedy applied to contact initiated by an agent. A plain charge has the disadvantage that it also falls on people whose first call succeeds, and it is hard to defend charging citizens to speak to their government. A refundable version avoids much of this difficulty. Suppose a deposit $t_n$ is forfeited only if attempt $n$ fails. The citizen continues when $q_n b-(1-q_n)t_n\ge k$, and setting

$$t_n=\frac{c}{1-q_n}$$

EQNUM5

reproduces the efficient rule exactly. The deposit resembles the attention bond of Loder et al. (2006), except that its return depends on whether the request was resolved and not on whether the recipient welcomed the message. In practice, the office should not be the only judge of which attempts have "failed," since it could then collect deposits by refusing requests.

## 5.4. Capping Attempts

Charges require billing systems and legal authority. A simpler alternative is to cap the number of attempts per request.

::: {custom-style="Proposition"}
**Proposition 6 (Caps).** *Suppose $q\ge 2c$. As $k_A\to 0$, the best uniform cap, with $[x]$ again denoting the integer part, is*

$$\bar{N}=1+\left[ \frac{\ln (q/2c)}{\ln (1/\delta)}\right] .$$

EQNUM6

*Under any finite cap, welfare is bounded below, so the unlimited losses described in Proposition 2 cannot occur.*
:::

A cap is a blunt instrument because it treats urgent and trivial requests alike, but it performs well nonetheless. Table 5 compares the remedies when attempts are almost free. The best cap allows four attempts and achieves 94% of the welfare obtained under the per-attempt charge. The formula also offers some practical guidance, since it implies a tighter cap where calls are costly to handle and a looser one where persistence is often rewarded.

**Table 5. Remedies When Attempts Are Almost Free ($k_A=0.0001$)**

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

## 5.5. Banning Agents and Automating the Office

The unions have asked for AI calls to be blocked. A ban would relieve the congestion, but it would also send every citizen back to direct calling, including those for whom calling is hardest.

::: {custom-style="Proposition"}
**Proposition 7 (Charge versus ban).** *For every citizen, and for any direct calling cost $k_H\ge k_A$, welfare under the per-attempt charge $t=c$ is at least as high as welfare under a ban.*
:::

Because the result holds for each person, it continues to hold when calling costs differ across citizens. The gap is widest for those with the highest $k_H$, such as people with hearing or speech impairments, older people, and those who cannot make calls during working hours. According to press reports, use of Pickle is growing quickly among people in their sixties and seventies (Women's News 2026). For many of them, a ban would remove a means of access and not merely a convenience.

Another option is for the office to answer with an AI agent of its own. Automation lowers $c$, which helps for any given number of attempts. Proposition 2 holds for *any* positive handling cost, however, so automation postpones the problem without solving it.

## 5.6. Users' Own Effort and the Level of the Price

People can often solve a problem themselves by reading the instructions or checking a website, and a free agent competes with this effort as well. Suppose a citizen can resolve the request without the office by spending effort worth $e>0$. The citizen compares the payoff from self-help, $b-e$, with the payoff from contacting the office, $U(b,k)$, which is Equation (2) without $c$ and evaluated at the citizen's own stopping point. Self-help is chosen when $e\le \hat{e}(b,k)=b-U(b,k)$.

::: {custom-style="Proposition"}
**Proposition 8 (Effort).** *The range of effort that citizens are willing to make, $[0,\hat{e}(b,k)]$, shrinks as the cost of an attempt falls. Under the per-attempt charge $t=c$, the choice between self-help and contact is efficient. Without the charge, citizens choose self-help too rarely.*
:::

If $e$ is uniformly distributed on $[0,1]$, 34% of citizens in our example rely on self-help when they must call in person, but only 11% do so when the agent is almost free. It would be easy to describe this as laziness, but the model does not require such an assumption. People of any character economize on effort when a substitute is free.

One might conclude that a higher price is always better, since a price of zero discourages effort. To examine this possibility, let $t$ be the price per attempt, and let citizens choose among self-help, the agent, a call in person, and doing nothing. The relationship between price and effort is

$$\hat{e}(b,t)=b-\max\{U(b,k_A+t),\,U(b,k_H)\} .$$

EQNUM7

::: {custom-style="Proposition"}
**Proposition 9 (Optimal price).** *Suppose $c<k_H-k_A$. As the price per attempt rises, the effort that citizens are willing to make never falls. Social welfare, however, never falls as $t$ rises toward $c$ and never rises beyond that point. The optimal price is $t=c$.*
:::

![](figure2.png){width=6.3in}

**Figure 2. Effort and Welfare as Functions of the Price per Attempt**

::: {custom-style="Note"}
*Note.* $q=0.40$, $\delta=0.70$, $c=0.05$, $k_H=0.10$, $k_A=0.0001$; $b$ and $e$ are independent and uniformly distributed on $[0,1]$. Welfare includes the option of self-help and is therefore not comparable with the tables.
:::

Figure 2 illustrates the result. Self-help rises with the price, from 11% when attempts are free to 25% at $t=c$ and 34% at $t=0.10$. Welfare more than doubles, from 0.121 to 0.284, as the price rises to the office's handling cost, but then declines to 0.187, so a price that induces more effort does not always lead to a better outcome. The *form* of the price matters too. The best flat fee yields welfare of only 0.206, or 72% of the level achieved by the best per-attempt price, because the remaining users still have no reason to stop.

## 5.7. What Would the Price Be in Korea?

Proposition 9 has a practical advantage, because the optimal price depends only on the office's handling cost as long as the agent remains cheaper to use than calling in person. A regulator does not need to know how much citizens value their requests or how quickly the chance of success declines. We therefore use public data from Seoul's 120 Dasan Call Center to approximate $c$ in Korean won (KRW).

Agents at the center handled 7.9 calls per hour between January and September 2026 (Seoul Shinmun 2026a), or about 7.6 minutes of staff time per call, including after-call work and time between calls. The foundation that runs the center spent KRW 21.3 billion on wages, severance, and performance pay in 2025 (Seoul Shinmun 2026b) and had 406 staff in post (120 Dasan Call Foundation 2025). This implies about KRW 52.5 million per employee per year, or KRW 349 per minute at the standard 209 paid hours per month. For calls answered by public officials, we use the 2026 average monthly income of all public officials, KRW 5.95 million (Government Employees Pension Service 2026), or KRW 474 per minute.

**Table 6. Approximate Handling Cost of a Call in Korea (KRW)**

| | Call center agent | Average public official |
|:--------------------------|------:|------:|
| Staff cost per minute | 349 | 474 |
| Typical call (7.6 minutes) | 2,650 | 3,600 |
| Repeated questioning (20 minutes) | 6,970 | 9,490 |
| Repeated questioning (30 minutes) | 10,460 | 14,230 |

::: {custom-style="Note"}
*Note.* Authors' calculations from the sources cited in the text, using 209 paid hours per month. The first column averages over all foundation staff, not only agents. We assume that a call to a public official takes as long as a call to the center. Officials' income excludes the employer's pension contributions and overhead.
:::

Table 6 suggests a price of roughly KRW 2,600 to 3,600 for a call of typical length, counting staff time only. Because the calls that trouble officials are the long ones, a price of about KRW 350 to 470 per minute would reflect the burden more closely than a uniform price per call.

The same data help to put the problem in proportion. Even if each of the 616 AI calls recorded at the center had lasted 30 minutes, the total cost would have been about KRW 6.4 million. The recorded burden at this center was therefore small, and the case for pricing rests on how contact may grow as free agents spread and on offices that were not counted.

The price of the telephone call itself can be examined in the same way. At a reported Korean rate of KRW 1.98 per second (SBS News 2018), a typical call costs about KRW 900 in airtime, or 34% of its handling cost. In the model, a free agent whose calls carried this price would make 3.00 calls per request instead of 6.29, and welfare would rise from 0.077 to 0.230. Free airtime has little effect in the absence of an agent: people who call for themselves make 1.44 calls when airtime is free and 1.28 when it is charged. Unlimited voice plans therefore cannot explain the surge on their own. Providers now absorb the airtime of agent calls, and passing it on to users would restore part of the missing price without any new charge by the government.

# 6. Empirical Implications

The model yields predictions that could be tested as events in Korea unfold. Table 7 lists seven of them, together with events that offer useful variation. We have not conducted these tests.

The seventh prediction concerns the combined model. The reported rise in AI calls to tax offices (Sejung Ilbo 2026) is consistent with it but does not establish it, because tax offices may also be hard to reach or may handle more complex questions. A proper test would need to hold these features constant.

Two features of the setting affect measurement. Calls from Pickle carry the company's registered numbers (IT Daily 2026), so offices could identify them from their own call logs, whereas calls from SK Telecom's assistant carry the user's number and cannot be identified in this way. Local restrictions on AI calls offer a further source of variation. Twelve of Seoul's 25 districts had adopted them by late December 2026 (Urban Talk 2026), and Jungnang District did so on November 30, ahead of the others (Korea Economic Daily 2026a). Because districts may have acted in response to rising calls, a study would need to examine trends before adoption.

**Table 7. Testable Predictions and Research Designs**

| Prediction | Source of variation | Data needed |
|:-----------------------------|:-----------------------------|:---------------------|
| P1. Access to free agent calling increases contact with public offices | Local offices adopted restrictions on AI calls on different dates; compare offices before and after. SK Telecom subscribers received the government program's calling feature first | Daily calls by office, with caller numbers |
| P2. A subscription fee reduces the number of users but not attempts per remaining user | Pickle's planned paid tier in the first half of 2027 (Women's News 2026) | Call logs by user |
| P3. Attempts per request fall when users approach a binding limit | Pickle's daily usage limit, which resets at 4 a.m. (Edu-Focus 2026) | Call times and remaining allowance |
| P4. The last attempts on a request seldom resolve it | Position of each attempt within a request | Call records linked by request |
| P5. Free agent calling reduces self-help before contact | Same comparisons as in P1 | Visits to official help pages; share of calls whose answer is already published |
| P6. Paying a subscription lowers the number of users but not persistence, for the same product | Pickle, free in Korea and paid in the United States | Attempts per request by country |
| P7. The effect of free agents on calls is larger at offices that people fear, by more than fear and price would imply separately | Tax offices compared with libraries or similar offices, before and after agents become free or paid | Calls by type of office; survey measure of fear |

The second prediction is the most informative about the role of price. If attempts per user fall sharply after a flat fee is introduced, our emphasis on the marginal price is misplaced. If contact grows equally among users who face different prices, technology is a more likely explanation than price. Any such study should measure resolved requests as well as call volume, since a policy that turns away people with real needs would otherwise look like a success.

# 7. Discussion

## 7.1. Implications for Theory

Our first contribution is to bring the counterparty into the study of agentic systems. Research on delegation usually asks whether an agent serves its user well. In our model it does, and this is where the difficulty arises. An agent that is loyal, patient, and free will press its user's case past the point at which society benefits. Designing agents that act faithfully for their users does not guarantee that they will treat other people fairly.

A second contribution is to clarify what "free" means and, with it, how the Korean and American models differ. A zero subscription price attracts users, whereas a zero marginal price sustains repeated contact. The two often occur together and are easily confused, but they call for different remedies.

Third, we show that fear and price are complementary barriers that deserve different treatment. A study of either one alone would underestimate the effect of agents that remove both. More generally, earlier work tends to treat frictions as either useful screens or harmful burdens, and our analysis suggests that both views can be right. Removing most of the friction from an interaction may help people, while removing the last of it mainly prolongs contact.

## 7.2. A Lesson from Public Assistance

The debate over free AI recalls an older one about public assistance in the United States, where critics argued that support available without effort weakens the incentive to work (Murray 1984, Moffitt 1992). Free AI raises a similar concern. It removes both the money that a service would normally require and the effort that a task would normally demand, and Proposition 8 shows that people then do less to solve problems themselves. The parallel should not be pushed too far. Our result concerns the effort people make to resolve a request and says nothing about their willingness to hold a job. Whether American public assistance failed also remains contested. Hendren and Sprung-Keyser (2020), for example, find especially high returns to investments in low-income children.

With this caution in mind, the model does suggest a risk for Korea. If free assistants continue to spread without any limit on repeated contact, and if calls are costly to handle, the policy is likely to fail by its own standard, because public offices would become harder to reach. This prediction can be checked. If it is right, calls should rise much faster than resolved requests, human callers should find it harder to reach an official, and fewer people should look for answers before calling. If calls and resolved requests rise together, or if human callers wait no longer than before, it is wrong for Korea. Failure can also be avoided. In Table 5, the same free assistant yields the lowest welfare when attempts are unlimited and close to the highest when they are capped at four.

## 7.3. Emancipation and Its Limits

The combined model also speaks to a question from critical social theory, which has a long history in information systems research (Ngwenyama and Lee 1997): can an AI agent help ordinary citizens stand up to a powerful office? Habermas (1984, 1987) distinguished communicative action, in which people seek mutual understanding by giving reasons that others may question, from strategic action, which aims only at a result. He also warned that administrative power can displace communication in everyday life. An agent that helps an intimidated citizen ask a question, understand the answer, or contest a decision may serve the emancipatory purpose in his work, because it lowers a barrier to being heard. In our model, this corresponds to the removal of $\varphi$.

The same theory helps to explain why repetition does not serve this purpose. An agent that asks one question for 30 minutes neither offers reasons nor responds to them. It applies pressure, which is strategic action in Habermas's sense. Moreover, the person on the line is often a call center worker with little authority and is not the source of the power being resisted. Being heard and being free to repeat a demand without limit are therefore different things, and only the first can reasonably be called emancipatory. Proposition 3 points to the same conclusion, since relief from fear benefits society when repetition carries the right price but may harm it when repetition is free. A blanket refusal of AI calls, which tax offices have been told to adopt (Sejung Ilbo 2026), restores the barrier for those who find it hardest to call.

An agent is also an imperfect shield. In a reporter's test of Pickle, an agent calling a person it had been told was a stranger gave out its user's mobile number without asking for consent (EBN 2026). Nor is everything that a shield conceals worth protecting. In experiments that included a tax reporting task, people were more willing to seek dishonest outcomes when they could give an AI system a general goal instead of explicit instructions (Köbis et al. 2025). If agents are to relieve fear, they must protect their users' information without helping them to mislead the office.

## 7.4. Implications for Practice and Policy

For platforms, our results favor building restraint into the agent itself. Limits on repeated calls about the same request, waiting periods before redialing, and clear identification of the caller as an AI would all address the source of the problem.

The results also bear on pricing. When calls are costly to handle, the American practice of charging for an agent that makes calls improves on offering it free, but this does not mean that a higher subscription is always better. A costly plan with unlimited calling leaves the marginal price at zero, whereas an inexpensive service that charges for each call beyond a modest allowance does not. Because the efficient price depends on the *recipient's* handling cost, a provider that sets prices to cover its own costs or to earn a profit will reach it only by coincidence.

The Korean program does not have to choose between a free service and a fully paid one. The president's suggestion that citizens be given something of value and then pay a fair price can be adapted to our result. Each citizen could receive a monthly allowance of free calls to public offices and pay roughly KRW 2,600 to 3,600 for each call beyond it. Such a design would keep access free for ordinary needs while putting a price on persistence, which a voucher for a flat subscription would not do.

More broadly, governments could proceed in steps. The first would be to require disclosure and set a cap on attempts, since a cap captures most of the available gain and is easy to explain. Giving officials the right to end a call is a useful complement, but it is not enough on its own because an agent can redial. A second step would be a charge or refundable deposit, levied on providers, for attempts beyond the cap. People who rely on an assistant because of a disability should be exempt throughout. Seoul's call center already makes an exception of this kind (Korea Economic Daily 2026a).

## 7.5. Limitations

Our analysis has several limitations. The model assumes that all requests are legitimate, and Section 5.6 assumes that self-help always succeeds. Deliberate harassment would strengthen the case for limits, but it might require penalties as well as prices. We assign fear a single value and assume that an agent removes it completely. We have no measure of its size, and for some citizens delegating to an AI may create new worries about privacy. We treat the handling cost as constant, although a crowded office may face rising costs and longer waits, which would make the externality larger. We do not model competition among platforms, a provider's decision about whether to pass a charge on to users, or the usage limits that some services, including Pickle, already impose. Our comparison of Korea and the United States concerns pricing models and not measured outcomes, and we found no comparable count of AI-placed calls in either country. Finally, except for the cost estimates and airtime rate in Section 5.7, the numerical results only illustrate a mechanism. They do not measure the welfare effect of AI assistants in Korea, and the claim that free provision is a root cause of the reported surge remains a hypothesis until it is tested.

# 8. Conclusion

South Korea has set out to be the first country to give every citizen a free AI agent, while American providers have so far sold the ability to make calls. Our analysis suggests that this difference matters. A telephone call to a public office used to cost both parties something, and a free agent removes the cost for only one of them. It also removes the fear that keeps some people from calling at all. Either change alone would have a modest effect, but together they leave users with no reason to stop, at the expense of officials and of the other citizens waiting in line. A paid agent does better because fewer trivial requests are delegated, although its subscribers are no more restrained than users of a free one.

We do not conclude that Koreans should lose their assistants. Freedom from the fear of a powerful office is worth having, and these services can help people whom such offices have long been slow to reach. What free provision needs is a cost or a limit on repeated attempts, the one action that burdens others. With such a limit in place, the assistant itself can remain free.

# Appendix. Proofs

**Proof of Proposition 1.** From Equation (3), $\bar{n}(b,k)\ge \ln(qb/k)/\ln(1/\delta)$, which tends to infinity as $k\to0$. The expected number of attempts is $E[N]=\sum_{i=1}^{\bar{n}}S_{i-1}$. Because $\sum_i q\delta^{i-1}$ converges and each $q_i<1$, the product $S_\infty=\prod_{i\ge1}(1-q_i)$ is strictly positive. As $S_{i-1}\ge S_\infty$ for all $i$, we have $E[N]\ge S_\infty\, \bar{n}(b,k)\to\infty$. The planner makes attempt $n$ only if $q_n b\ge k+c$. The efficient maximum is therefore at most $1+\ln(qb/c)/\ln(1/\delta)$ when $qb\ge c$, and zero otherwise, for every $k$. ∎

**Proof of Proposition 2.** The probability that a request is ever resolved is at most one, so expected gross benefit is at most $b$, and total gross benefit is at most $\int_0^1 b\,db=1/2$. Dropping the user's own cost, and using the bound from the previous proof, $W(k)\le 1/2-c\,S_\infty\int_{1/2}^{1} \bar{n}(b,k)\,db$. The integral tends to infinity as $k\to0$, so $W(k)\to-\infty$. Since $W(k_H)$ is finite, there is a $\underline{k}>0$ such that $W(k)<W(k_H)$ for all $k<\underline{k}$. ∎

**Proof of Proposition 3.** Write $M(k)$ for the expected number of attempts at cost $k$, which is nonincreasing in $k$. *Part (a).* The joint increase minus the sum of the separate increases is $M(k_A)-M(k_A+\varphi)-M(k_A+t)+M(k_A+\varphi+t)$. The second and third terms are at most $M(\varphi)$ and $M(t)$ in absolute value, which are finite, and the last term is nonnegative. By Proposition 1, $M(k_A)\to\infty$ as $k_A\to0$. *Part (b).* Under $t=c$, welfare from each citizen is $\max_n V_n(b;k)$, with $k=k_A+\varphi$ or $k=k_A$, by Proposition 5. Each $V_n(b;k)$ is nonincreasing in $k$, so the maximum is as well, and removing $\varphi$ cannot lower it. When $t=0$, welfare with fear is $W(k_A+\varphi)$, which is bounded below for all $k_A\ge0$ because the number of attempts is at most $\bar{n}(1,\varphi)$. Welfare without fear is $W(k_A)$, which tends to $-\infty$ as $k_A\to0$ by Proposition 2. ∎

**Proof of Proposition 4.** Let $U(b,k)$ denote the citizen's payoff before the fee. A citizen subscribes if $U(b,k_A)-F\ge U(b,k_H)$. *Part (a).* Citizens who subscribe behave identically under the two models, so welfare differs only for those who do not. Since $0\le U(b,k)\le b$, every citizen with $b<F$ declines to subscribe, for every $k_A$. A citizen who does not subscribe contributes at least $-c\,\bar{n}(b,k_H)$ to welfare under paid provision, which is bounded below. Under free provision, the same citizen contributes at most $b-c\,S_\infty\,\bar{n}(b,k_A)$. This is at most one for every citizen, and its integral over $b<\min\{F,1\}$ tends to $-\infty$ as $k_A\to0$. The difference in welfare therefore tends to $+\infty$, and it is positive for all sufficiently small $k_A$. *Part (b).* The fee is sunk when the citizen decides whether to make attempt $n$, so the stopping rule $q_n b\ge k_A$ does not depend on $F$. Since $U$ is nonincreasing in $k$, anyone who subscribes at some cost $k_0$ also subscribes at every lower cost. If the set of subscribers $A$ has positive measure at $k_0$, then for all $k_A\le k_0$ the office's cost is at least $c\,S_\infty\int_A \bar{n}(b,k_A)\,db$, which tends to infinity as $k_A\to0$, while gross benefit is at most $1/2$. ∎

**Proof of Proposition 5.** With charge $t=c$, the citizen makes attempt $n$ if and only if $q_n b\ge k+c$. The terms $q_i b-k-c$ in Equation (2) decrease in $i$, so $V_n(b;k)$ is maximized by including exactly those attempts for which the term is nonnegative. The two rules coincide. ∎

**Proof of Proposition 6.** As $k_A\to0$, every citizen with $b>0$ uses all $N$ permitted attempts. Integrating Equation (2) over $b$ gives $W_N=\sum_{i=1}^{N}S_{i-1}(q_i/2-c)$. Raising the cap from $N-1$ to $N$ changes welfare by $S_{N-1}(q_N/2-c)$, which is nonnegative if and only if $q\delta^{N-1}\ge 2c$. Because $q_N$ is decreasing, the largest $N$ that satisfies this condition is optimal, which gives Equation (6). For any finite cap and any $k_A\le k_H$, welfare is at least $-N(k_H+c)$. ∎

**Proof of Proposition 7.** Fix $b$ and let $m=\bar{n}(b,k_H)$ be the number of attempts the citizen is willing to make directly, with $m=0$ if the citizen does not call. By Proposition 5, welfare under the charge is $\max_n V_n(b;k_A)\ge V_m(b;k_A)$. Because $k_A\le k_H$, Equation (2) gives $V_m(b;k_A)\ge V_m(b;k_H)$, which is welfare under the ban. ∎

**Proof of Proposition 8.** For any fixed stopping point, the citizen's payoff is nonincreasing in $k$, so its maximum $U(b,k)$ is as well. Hence $\hat{e}(b,k)=b-U(b,k)$ is nondecreasing in $k$. Self-help imposes no cost on the office, so the planner prefers it when $b-e\ge \bar{V}(b;k)$, where $\bar{V}(b;k)=\max_n V_n(b;k)$. With $t=c$, the citizen's payoff from contact equals $\bar{V}(b;k)$ by Proposition 5, and the two criteria coincide. Without the charge, $U(b,k)\ge \bar{V}(b;k)$ because the citizen omits $c$, so $\hat{e}(b,k)$ is no greater than the efficient cutoff. ∎

**Proof of Proposition 9.** Since $U(b,k_A+t)$ is nonincreasing in $t$, $\hat{e}(b,t)$ is nondecreasing. For welfare, fix $(b,e)$ and consider each margin on which a price increase can change behavior. (i) A citizen using the agent drops attempt $n$ when $q_n b=k_A+t$. The welfare contribution of that attempt is proportional to $q_n b-k_A-c=t-c$, so dropping it raises welfare if $t<c$ and lowers it if $t>c$. Giving up contact altogether is the case $n=1$. (ii) A citizen switches from the agent to self-help when $b-e=U(b,k_A+t)$. The citizen's payoff from the agent differs from its contribution to welfare by $(c-t)E[N]$, so the switch changes welfare by $(c-t)E[N]$, which is positive if $t<c$ and negative if $t>c$. (iii) A citizen switches from the agent to direct calling when $t=k_H-k_A>c$. The private cost per attempt, and hence the number of attempts, is unchanged, but the real cost per attempt rises from $k_A+c$ to $k_H+c$, so welfare falls. Between these margins, a change in $t$ is only a transfer. Welfare is therefore nondecreasing for $t<c$ and nonincreasing for $t>c$. ∎

# References

::: {custom-style="Ref"}
120 Dasan Call Foundation (2025) Report on major operations, 332nd extraordinary session, Seoul Metropolitan Council (September), https://mas.smc.seoul.kr/attach/record/SEOUL/appendix/a11/A0069643.pdf. [In Korean.]

AI Leap (2026) Factsheet: AI Leap (April 1), https://e-estonia.com/wp-content/uploads/factsheet_ai_leap_1_04_26.pdf.

Alatas V, Banerjee A, Hanna R, Olken BA, Purnamasari R, Wai-Poi M (2016) Self-targeting: Evidence from a field experiment in Indonesia. *J. Political Econom.* 124(2):371–427.

Baird A, Maruping LM (2021) The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. *MIS Quart.* 45(1):315–341.

Bhargava S, Manoli D (2015) Psychological frictions and the incomplete take-up of social benefits: Evidence from an IRS field experiment. *Amer. Econom. Rev.* 105(11):3489–3529.

Book L (2007) Study of the role of preparers in relation to taxpayer compliance with internal revenue laws. *National Taxpayer Advocate 2007 Annual Report to Congress*, vol. 2 (Taxpayer Advocate Service, Washington, DC).

Brayne S (2014) Surveillance and system avoidance: Criminal justice contact and institutional attachment. *Amer. Sociol. Rev.* 79(3):367–391.

Deshpande M, Li Y (2019) Who is screened out? Application costs and the targeting of disability programs. *Amer. Econom. J. Econom. Policy* 11(4):213–248.

Digital Trends (2026) Meta's Muse can now make your phone calls, but it won't do it for free (November 13), https://www.digitaltrends.com/computing/meta-muse-ai-phone-calls-paid-subscription/.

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

Korea Economic Daily (2026a) Why public officials now miss their most difficult callers (December 19), https://www.hankyung.com/article/2026121895141. [In Korean.]

Korea Economic Daily (2026b) "The same question for 30 minutes, and another call after hanging up" (December 29), https://www.hankyung.com/article/202612297855i. [In Korean.]

Kraut RE, Sunder S, Telang R, Morris J (2005) Pricing electronic mail to solve the problem of spam. *Human–Comput. Interaction* 20(1–2):195–223.

Köbis N, Rahwan Z, Rilla R, Supriyatno BI, Bersch C, Ajaj T, Bonnefon JF, Rahwan I (2025) Delegation to artificial intelligence can increase dishonest behaviour. *Nature* 646(8083):126–134.

Loder T, Van Alstyne M, Wash R (2006) An economic response to unsolicited communication. *Adv. Econom. Anal. Policy* 6(1).

Loosemore T (2026) Agentic flooding: What we know, and what to do in response. Briefing note, Public Digital (December 15), https://loosemore.com/wp-content/uploads/2026/12/pd-x-agentic-flooding-15-dec-2026.pdf.

Lucas GM, Gratch J, King A, Morency LP (2014) It's only a computer: Virtual humans increase willingness to disclose. *Comput. Human Behav.* 37:94–100.

Mendelson H (1985) Pricing computer services: Queueing effects. *Comm. ACM* 28(3):312–321.

Mendelson H, Whang S (1990) Optimal incentive-compatible priority pricing for the M/M/1 queue. *Oper. Res.* 38(5):870–883.

Moffitt R (1992) Incentive effects of the U.S. welfare system: A review. *J. Econom. Literature* 30(1):1–61.

Money Today (2026a) Ministry of Science and ICT guarantees basic telecommunications access for all (April 9), https://www.mt.co.kr/tech/2026/04/09/2026040814021475861. [In Korean.]

Money Today (2026b) Deputy Prime Minister Bae Kyung-hoon: "First in the world to provide AI assistants to all citizens" (December 1), https://www.mt.co.kr/article/2026120115363679107. [In Korean.]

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

TechCrunch (2026) AI agents are flooding public services with new requests (September 10), https://techcrunch.com/2026/09/10/ai-agents-are-flooding-public-services-with-new-requests/.

TechM (2026) Hands-on: Can SK Telecom's A.ll replace Pickle and Muse? (December 16), https://www.techm.kr/news/articleView.html?idxno=158371. [In Korean.]

Urban Talk (2026) "Call us yourself, not through AI": Public offices struggle with AI assistants (December 26), https://urban-talk.com/View.aspx?No=4374934. [In Korean.]

Women's News (2026) Pickle reaches one million users (December 15), https://www.womennews.co.kr/news/articleView.html?idxno=285735. [In Korean.]
:::
