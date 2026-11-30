# ISRE-2026-4569 수정 메모: 데스크 리젝 8개 항목 대응

원고(PDF 43쪽)를 전부 읽고 정리했습니다. 영어 초안 문단은 그대로 붙여 넣을 수 있게 썼습니다.
보충자료 코드(Online_Supplement.zip)는 이 세션에 없습니다. 그래서 다시 돌려야 하는 실험은 "필요한 실행"으로만 적었습니다.

---

## 0. 먼저 알아야 할 두 가지 (원고 안에 이미 답이 있음)

**(a) 페널티를 없애면 핵심 결과가 사라집니다.** Table 7의 ψ = 0 행을 보면 capacity가 dynamic 44.9–45.0, simultaneous 44.9–45.0으로 **차이가 0**입니다.
Table 4의 ψ = 0 행에서도 simultaneous는 capacity-scarce 균형 하나만 남습니다.
즉 "price commitment가 capacity를 높인다"는 결과는 ψ > 0일 때만 성립합니다. 리뷰어가 2·4번에서 지적한 내용이 원고 자체의 표로 확인됩니다.
가격과 이윤을 높이는 효과는 ψ = 0에서도 남습니다(이윤 18.9 vs 16.8).

**(b) Prop 4(b)와 Prop 5의 조건은 수치 설정 어디에서도 성립하지 않습니다.**
Prop 4(b)의 조건 2 − r ≤ β ≤ 1/r은 r ∈ [2 − β, 1/β]와 같습니다. 이 구간의 폭은 **(1 − β)²/β**입니다.

| β | 허용되는 r 구간 | 폭 |
|---|---|---|
| 0.90 | [1.100, 1.111] | 0.011 |
| 0.95 (base) | [1.050, 1.053] | 0.0026 |
| 0.98 | [1.020, 1.020] | 0.0004 |

원고의 그리드(4점, 8점, 16점, 0.31 비율 8점)와 c ∈ {0.1, 0.2, 0.3, 0.4}, β ∈ {0.9, 0.95, 0.98}의 모든 조합에서 가격 쌍 (L, H)를 전부 확인했습니다.
조건을 만족하는 쌍은 **16점 그리드, β = 0.9, (0.987, 1.060) 하나뿐**입니다. 이 조합은 Table 7에서 돌린 적이 없습니다.
게다가 수치 결과는 ρ = 2에서 나왔는데, 이는 Prop 4·5가 다루는 pure-strategy 극한과 멀리 떨어진 값입니다.
결론적으로 "Proposition 5 explains the numerical capacity result"(19쪽)라는 문장은 지금 상태로는 방어할 수 없습니다.
(확인 스크립트: `revision/check_prop_conditions.py`)

**두 가지를 합친 해석:** 수치에서 capacity를 높이는 건 Prop 5의 메커니즘이 아니라 **commitment × ψ의 상호작용**일 가능성이 큽니다.
가격을 commit한 상태에서 undercut하면 자기 용량을 넘는 수요가 몰리고, 그 초과분에 ψ가 매겨집니다. 그러니 용량을 넉넉히 확보할 유인이 생깁니다.
그래서 메시지를 다음처럼 바꾸는 걸 권합니다.

> **새 핵심 메시지:** Price commitment softens price competition at any capacity. It raises equilibrium capacity *only when turning away directed demand is costly to the provider that turns it away*. In API inference that cost is real: routers and aggregators demote providers that return rate-limit errors.

이렇게 바꾸면 ψ는 "결과를 만들어 내는 가정"이 아니라, 결과가 어떤 조건에 달려 있는지를 정하는 **연구 변수**가 됩니다. 리뷰어 2번 지적을 정면으로 받아들이는 방식입니다.

---

## 1. 시장을 하나로 좁히기 (리뷰어 3번)

**선택:** 여러 호스트가 똑같은 open-weight 모델(Llama 3.3 70B, DeepSeek 등)을 토큰당 가격으로 파는 **API 추론 시장**입니다.
이 시장을 고르면 모델 가정이 가장 자연스럽게 정당화됩니다.

| 모델 요소 | 이 시장에서의 대응 |
|---|---|
| Homogeneous service | 같은 모델 가중치를 서빙함 (양자화·지연 차이는 한계로 명시) |
| Costless overflow (식 3) | OpenRouter 같은 라우터가 429나 오류가 나면 다른 호스트로 자동 fallback |
| Posted price | 토큰당 list price, 라우터에 공개 |
| Capacity unit (node) | 해당 모델을 서빙하는 GPU replica (예: 8×H100 한 대) |
| Provisioning lag | GPU 확보, 배포, 부하 테스트 |
| Contraction cost 0.3·FC | reserved GPU 계약의 조기 해지 비용 |
| ψ | 라우터의 uptime 기반 우선순위 하락, enterprise SLA credit |
| Duopoly | 한 모델 패밀리에서 실제 트래픽의 대부분을 받는 상위 호스트 2곳 (데이터로 확인 필요) |

> ⚠️ OpenRouter의 fallback과 uptime 기반 라우팅 방식은 **현재 공식 문서로 확인한 뒤** 인용하세요. 원고에 이미 OpenRouter (2026)가 참고문헌으로 들어 있습니다.

**영어 초안 (Section 3 앞에 둘 "3.0 Market context"):**

> We study the market for serverless API inference on open-weight models. Several independent hosts serve the same model weights (e.g., Llama 3.3 70B) behind an OpenAI-compatible endpoint and post a price per million tokens. Customers are developers who send requests either directly or through a router that forwards each request to a listed host and, when that host returns a rate-limit or capacity error, retries it at another host. A transaction is one request served at the posted price of the host that serves it. A host's capacity is the number of model replicas it runs, each a fixed bundle of GPUs with a throughput of κ requests per period. Adding a replica requires securing GPUs and deploying and testing the model, which takes time (the one-period lag); releasing one before the end of a reservation contract forfeits part of its cost (the contraction cost). Because the weights are identical across hosts and routing is automated, this is the segment of AI infrastructure in which the homogeneous-good, frictionless-overflow benchmark is most defensible. We do not model GPU rental markets, in which the traded unit is hardware time, or hyperscalers' capital expenditure, which serves many products at once.

**서론 첫 문단:** H100 렌탈 가격과 hyperscaler capex 데이터를 빼세요. 대신 이미 만들어 둔 LiteLLM 패널에서 **같은 모델의 호스트 간 토큰 가격 분포와 추이**를 쓰면 됩니다.
예: "For Llama 3.1 70B, the median host price fell from X to Y between ..., while the cross-host spread remained Z."
Table 9의 GPU 렌탈 행들도 이 데이터로 바꾸거나 삭제하세요.

---

## 2. Service penalty 재설계 (리뷰어 2·4번)

### 2.1 명세 바꾸기
현재 식 (4)는 ψ·max(0, d_i − K_i)입니다. 경쟁사가 결국 처리한 요청에도 페널티가 붙습니다.
아래 두 가지 버전을 **둘 다** 돌려서 보고하세요.

- **ψ_R (router/reputation penalty):** 지금 식을 유지하되 해석을 바꿉니다. 페널티를 내는 쪽은 고객이 아니라 라우터의 순위 하락입니다. 거절은 최종 서비스 여부와 상관없이 거절한 호스트에게 비용이 됩니다. 이 해석은 1절의 시장 설정에서 나옵니다.
- **ψ_U (unserved-only penalty):** 끝내 처리되지 못한 요청에만 페널티를 매깁니다.
  ψ_U · max(0, d_i − K_i − max(0, K_j − d_j)), 즉 내가 넘긴 요청 중 경쟁사도 처리하지 못한 몫입니다. 리뷰어가 요구한 버전입니다.

### 2.2 필요한 실행 (보충자료 코드로)
- C0(simultaneous)과 C2(committed)를 ψ ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6}에서, ψ_R과 ψ_U 각각에 대해, 8점과 16점 그리드로 돌립니다.
- 결과 그림 하나: x축 ψ, y축 capacity(C2 − C0). 선은 ψ_R/ψ_U × 그리드로 4개.
- **해석 규칙을 미리 정해 두세요.**
  - ψ_U에서도 C2 − C0 > 0이 유지되면 → "commitment raises capacity when rejection is costly"를 그대로 주장합니다.
  - ψ_R에서만 유지되면 → 결과를 "라우터 기반 시장에 특유한 결과"로 좁힙니다. 이것도 LLM 시장의 특징을 활용한 기여가 됩니다(리뷰어 1번에 대한 답).
  - 둘 다 무너지면 → capacity 결과를 내리고, 기여를 "commitment raises prices; capacity response is not robust"로 바꿉니다.

### 2.3 영어 초안 (식 4 바로 뒤)

> The penalty ψ is the cost to a host of turning away a request that its price attracted. We interpret it as the reduction in future routing priority that aggregators impose on hosts that return capacity errors, together with service credits owed to contracted customers. Because the router, not the customer, imposes this cost, it is incurred whether or not another host eventually serves the request. Section 6.x reports a variant in which only requests that no host serves are penalized, and Figure X shows how the main comparisons depend on ψ under both specifications. With ψ = 0 the commitment effect on capacity disappears (Table 7), so we treat ψ as a parameter of interest rather than a nuisance parameter.

---

## 3. Market-share 벤치마크 (리뷰어 2번)

**권장: 빼세요.** 수요를 capacity에 비례해 배분하면 capacity를 늘리는 게 유일한 경쟁 수단이 되므로, 과잉투자는 정의상 나옵니다(13쪽의 원고 자신의 설명도 그렇습니다).
대신 **social planner 벤치마크**(총잉여 극대화)를 넣으세요. 수요가 비탄력적이므로 planner는 서비스 가치(p̄ − c)와 holding·adjustment 비용을 맞바꿉니다.
그러면 "Bertrand 용량이 joint-profit과 planner 사이 어디에 있는가"라는 의미 있는 비교가 됩니다.
Section 9.1의 "Share-based competition invites overbuilding" 단락은 삭제하거나, 각주에서 "reduced-form share rule의 함의"라고 한 줄로만 남기세요.

---

## 4. 이론과 수치 연결: Prop 4·5 점검표 (리뷰어 2번)

본문 7.2 끝이나 부록에 아래 표를 넣으세요. 0절 (b)의 계산 결과입니다.

**Table X. Do the conditions of Propositions 4(b) and 5 hold in the numerical settings?**

| Grid | c | β | Grid price pairs (L,H) with 1<r<2 satisfying Prop 4(b) | … satisfying Prop 5 |
|---|---|---|---|---|
| 4-point (base) | 0.3 | 0.90 / 0.95 / 0.98 | 0 / 0 / 0 | 0 / 0 / 0 |
| 8-point | 0.3 | 0.90 / 0.95 / 0.98 | 0 / 0 / 0 | 0 / 0 / 0 |
| 16-point | 0.3 | 0.90 / 0.95 / 0.98 | 1 / 0 / 0 | 1 / 0 / 0 |
| 8-point, floor 0.465 | 0.3 | 0.90 / 0.95 / 0.98 | 0 / 0 / 0 | 0 / 0 / 0 |
| 8-point | 0.1, 0.2, 0.4 | all | 0 | 0 |

이 표를 넣으면 7.2의 위상이 바뀝니다. 아래 둘 중 하나를 고르세요.

- **(권장) 위상 낮추기:** Prop 4·5를 "mechanism benchmark"로 소개하고, "Proposition 5 explains the numerical capacity result" 문장을 지웁니다.
  영어 초안:
  > The conditions of Propositions 4(b) and 5 require the margin ratio r to lie in an interval of width (1 − β)²/β, which is 0.0026 at β = 0.95, and no pair of adjacent grid prices in our numerical settings satisfies them (Table X). The propositions therefore do not establish the numerical results. They isolate one channel—committed prices preserve a margin that makes a second unit of capacity worth defending—which we then test numerically, where the penalty ψ turns out to be necessary for the capacity effect (Section 7.x).
- **(강화) 이론 확장:** 다중 가격 그리드와 ψ > 0을 포함하는 일반화를 증명합니다. 성공하면 강력하지만 시간이 많이 듭니다.

---

## 5. 강건성: 남는 결과만 주장하기 (리뷰어 4번)

원고의 Table 4·7·8 기준으로 분류했습니다.

| 결과 | 판정 | 근거 | 처리 |
|---|---|---|---|
| Prop 2 (scarcity → reservation price) | 정리(theorem) | 모든 설정에서 성립 | 유지 |
| Bertrand capacity ≥ joint-profit capacity | 강건 | 20개 시나리오 전부 | 유지 (그리드·ψ별로 명시) |
| Profit dissipation (44–87%) | 강건 | 전부 | 유지 |
| Commitment가 고정 capacity에서 가격을 올림 | 강건 | Table 6, Table 7 ψ=0에서도 이윤 상승 | **새 1순위 결과로 격상** |
| Commitment가 capacity를 올림 | **조건부** | ψ=0에서 사라짐, 16점 그리드에서는 유지(58.7 vs 45–47.5) | ψ의 함수로 보고 (2절) |
| Simultaneous의 다중균형 / capacity-heavy 균형 | **취약** | 8·16점 그리드, c=0.1·0.4, ψ=0에서 사라짐 | 헤드라인과 초록에서 삭제, 6절의 robustness 논의로 이동 |
| 균형별 후생 순위 (소비자 vs 총잉여) | 취약 | 위 다중균형에 의존 | 9.1 "Equilibrium selection is a policy variable" 단락은 9.2(suggestive)로 내림 |
| 고정 capacity에서의 Edgeworth cycle | 취약 | 원고도 인정 (20–21쪽) | 그림 3은 부록으로 |

**권장 기본 설정 변경:** 기본 그리드를 4점에서 **16점**으로 바꾸고, 4점 결과는 부록으로 옮기세요. 그러면 "그리드가 거칠어서 생긴 결과"라는 비판이 원천적으로 사라집니다.

**원고 안에서 발견한 불일치 (리뷰어 4번의 "apparent inconsistencies"):**
1. 7.4절 본문은 "unique across all **nine** starting points … simultaneous pricing (**nine** starts)"인데, Table 7 주석은 "**two** for dynamic pricing, **three** for simultaneous pricing"입니다.
2. 7.1절은 "converges … from all nine starting points"인데, Table 8 주석은 "range over **three** starting points"입니다.
3. 7.4절 "dynamic pricing yields strictly more capacity … in 11"에서 demand growth-skewed(60.0 vs 45.1–60.0)와 ψ=0(44.9–45.0 vs 44.9–45.0)은 strict가 아닙니다. 11이라는 숫자는 맞지만, **예외 중 하나가 ψ=0이라는 사실을 본문에 써야** 합니다.
4. 같은 ρ = 2인데 Table 4의 ρ=2 행(4점 그리드, 47.3–49.6)과 Table 7 base(8점, 45.0–45.7)는 그리드가 다릅니다. 표 제목에 그리드를 명시하세요.
5. Table 4의 다중균형 11개 중 2개(FC×2, ρ=0.5)는 수렴하지 않은 run이 포함돼 있습니다. "11 of 20"이 아니라 "9 of 20 among converged runs (11 including two scenarios with non-converged runs)"로 쓰세요.
6. 시작점 수가 3–4개뿐이라 다중균형 탐색이 부족합니다. 최소 50개 random start로 늘리고, basin share(각 균형으로 수렴한 비율)를 보고하세요.

---

## 6. Repricing 회귀 삭제 (리뷰어 4번)

8.3절 전체를 삭제하세요. 9.2 "Repricing frequency" 단락의 마지막 문장("Our exploratory check … untested")도 지웁니다.
Section 10에 한 줄만 남기면 됩니다.

> A test of the repricing prediction requires a direct record of price changes; we are collecting a daily panel of host-level prices and availability for this purpose.

LiteLLM 패널은 회귀용이 아니라 **1절의 시장 묘사(서론 데이터)** 용도로 재활용하세요.

---

## 7. 과장 표현 낮추기 (리뷰어 2번)

| 현재 표현 | 수정안 |
|---|---|
| "commitment sustains tacit collusion" / "tacit collusion is sustainable for intermediate discount factors" (초록, 3쪽, 18쪽) | "in a two-price benchmark with ample capacity, a matching strategy that sustains the high price is a Markov perfect equilibrium for β in [2 − r, 1/r], an interval of width (1 − β)²/β" — "tacit collusion"은 이 조건과 함께 한 번만 사용 |
| "scarcity makes the reservation price dominant" (초록) | "when total installed capacity does not exceed demand, the reservation price strictly dominates lower prices in the stage game" |
| "abundance leaves markups bounded by twice the price step" | "when each firm alone can serve demand, pure-strategy stage-game equilibria have markups of at most twice the local grid step" |
| "capacity is the only source of market power" (10쪽) | "in the simultaneous-move stage game, margins above the grid bound arise only in states where total capacity falls short of demand" |
| "creates a high-capacity equilibrium that simultaneous pricing rules out" (초록) | "in the two-price benchmark, a high-capacity equilibrium exists under committed but not under simultaneous pricing; numerically, the capacity effect requires a positive cost of turning away demand" |
| "price commitment, not the timing of capacity decisions, raises equilibrium capacity" | "… raises equilibrium capacity in the scenarios we solve, provided turning away demand is costly" |
| "Multiplicity is therefore a feature of the model, not an artifact" (15쪽) | 삭제 (그리드를 세밀하게 하면 사라지므로 원고 스스로와 모순) |

---

## 8. Besanko et al. (2010)과의 차별점 (리뷰어 1번)

리뷰어가 말한 "price competition involving lumpy capacity investments"는 원고가 인용한 Econometrica 2010(learning-by-doing)이 아닐 가능성이 높습니다. **Besanko, Doraszelski, Lu & Satterthwaite (2010), "Lumpy capacity investment and disinvestment dynamics," *Operations Research* 58(4)** 를 가리키는 것으로 보입니다. 원문을 확인해서 제품시장 경쟁이 어떤 형태인지(가격인지 수량인지, rationing 방식) 정확히 쓰고 인용에 추가하세요.

**영어 초안 (Related Literature 끝에 둘 문단, 2절 결과가 유지된다는 가정 아래):**

> Besanko et al. (2010) study lumpy capacity investment and disinvestment in a dynamic oligopoly and show that such games generate preemption races and multiple equilibria. We take their framework as given and ask a question it does not address: how the *timing of price commitments* interacts with capacity investment. Two features of API inference markets motivate the question and drive our results. First, posted per-token prices are list prices that hosts revise infrequently relative to the speed at which demand moves, so prices are effectively committed between revisions. Second, requests are routed automatically across hosts that serve identical model weights, and routers demote hosts that return capacity errors, so turning away demand is costly to the host even when a rival serves it. We show that neither feature alone raises capacity: commitment without a rejection cost raises prices but leaves capacity unchanged, and a rejection cost without commitment does not sustain the capacity-heavy outcome on fine price grids. Together they raise equilibrium capacity by roughly one replica per host. This interaction, rather than the separation result or the stage-game characterization, which follow known logic, is the paper's main economic contribution.

> 마지막 두 문장의 숫자와 "neither feature alone" 주장은 **2.2절 실행 결과가 나온 뒤에** 확정하세요. 두 번째 부분("a rejection cost without commitment does not sustain…")은 Table 4의 ψ = 0.6 행(simultaneous에서도 capacity-heavy만 남음, 4점 그리드)과 충돌할 수 있습니다. 16점 그리드에서 ψ = 0.6을 돌려 확인해야 합니다.

Prop 1~3은 "contribution"에서 내리고 "Preliminaries"로 재배치하세요. 리뷰어 1번이 말한 대로 구조적 가정에서 나오거나 기존 논리이기 때문입니다.

---

## 9. 작업 순서

1. **실행:** ψ_R/ψ_U × ψ 7개 값 × 8/16점 그리드 × C0/C2, random start 50개 이상 → 이 결과에 따라 메시지가 확정됨
2. 결과에 맞춰 0절의 새 핵심 메시지와 8절 차별점 문단을 확정
3. 1절 시장 정의 반영, 서론 데이터 교체, Table 9 정리
4. 3절(벤치마크 교체), 4절(Prop 점검표), 6절(회귀 삭제), 7절(표현 수정) 반영
5. 5절 불일치 6개 수정
6. 초록 재작성 (마지막에)
