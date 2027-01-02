# Confidence calibration of quantized multilingual language models

Code, analysis plans, and per-question outputs for the paper. The Korean notes below were written during the work.

| Paper | Files |
| --- | --- |
| Main study (4 models, English and Korean, NF4) | `run.py`, `analyze.py`, `recalibrate.py`, `results/main/` |
| Exploratory method comparison | `exploratory_soft_labels.py` |
| Confirmatory study (4 models, 5 languages, NF4/GPTQ/AWQ) | `quantize.py`, `extension.py`, `results/ext/` |
| Plan and success criterion, fixed before the confirmatory data | `EXTENSION_PLAN.md` (Korean; see the commit history for dates) |
| Post hoc split analysis, added after the results were known | `posthoc_stage1.py` |

Success criterion of the confirmatory study: the mean absolute gap improves on temperature transfer by at least
0.5 points over 60 combinations, the 95% bootstrap interval is above zero, and every model improves. It was **not met**
(-0.22 points, interval -0.84 to 0.60; `results/ext/ext_primary.csv`).

Reproduce the analyses from the stored outputs:

```bash
pip install -r requirements.txt
python analyze.py results/main
python extension.py results/ext
python posthoc_stage1.py results/ext
```

Each CSV in `results/` holds one model, precision, and language: item id, subject, answer key, and the probabilities of A-D.
Questions come from Global-MMLU and are not redistributed here.

---

# 예비실험: 양자화 후에도 확신도를 믿을 수 있는가

질문: 4bit 양자화가 모델의 확신도를 **한국어와 영어에서 다르게** 망가뜨리는가?

- 모델: Qwen3-1.7B, Kanana-1.5-2.1B (둘 다 승인 없이 다운로드)
- 데이터: Global-MMLU 한국어·영어 병렬 문항. 두 언어의 정답 표기가 다른 문항(약 0.8%)은 제외
- 조건: `bf16`(기준), `nf4`(4bit). 추가로 `int8`, `rtn2`~`rtn8`(모의 양자화) 지원

## 설치 (Windows PowerShell, RTX 50 시리즈)

```bash
cd quant_confidence
python -m venv .venv
.venv\Scripts\activate
pip install torch --index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
```

WSL2/Linux에서는 활성화 명령만 `source .venv/bin/activate`로 바꿉니다.
첫 실행 때 모델 약 8GB를 내려받습니다.

## 실행

```bash
# 1. 동작 확인 (언어당 20문항)
python run.py --n 20 --out results/smoke
python analyze.py results/smoke

# 2. 예비실험 (언어당 1,000문항)
python run.py
python analyze.py

# 3. 4bit에서 차이가 없을 때만: 3bit 추가 (같은 방식의 4bit와 비교)
python run.py --conditions rtn4 rtn3
python analyze.py
```

중단되면 같은 명령을 다시 실행하세요. 끝난 배치 다음부터 이어집니다.
`--auto-restart`를 붙이면 2분 넘게 멈추거나 오류로 끝났을 때 원인을 출력하고 자동으로 이어서 실행합니다.
메모리가 부족하면 `--max-tokens 4096`과 새 `--out` 폴더를 지정하세요.

## 결과 읽기

핵심 값은 과신(평균 확신도 − 정확도)이 양자화로 변한 양의 **한국어 − 영어 차이**입니다.
기준은 데이터를 보기 전에 정했습니다: 2%p 이상이고 Holm 보정 p < 0.05.

| 판정 | 다음 단계 |
| --- | --- |
| 차이 있음 | 본 실험 진행 |
| 의미 있는 차이 없음 | 3bit 확인, 그래도 없으면 주제 재검토 |
| 판단 불가(문항 부족) | 출력된 권장 문항 수로 `--n`을 늘리고 새 `--out`에 실행 (최대 약 13,900) |

`summary.csv`에는 조건별 정확도, ECE, Brier, AUROC, 오답률/답변율이,
`contrasts.csv`에는 언어 간 비교가 저장됩니다. 오답률/답변율의 답변 기준은
bf16의 확신도 중앙값(절반의 문항)으로 정해 나머지 절반에 그대로 적용합니다.

## 본 실험

예비실험 결과(언어당 1,000문항): 과신 변화의 한국어 − 영어 차이는 Qwen +4.0%p [+0.2, +7.7],
Kanana −1.1%p [−4.2, +2.0]로 둘 다 판단 불가. 두 모델 모두 양자화 전부터 30~37%p 과신했다.
그래서 본 실험의 질문은 **원본에서 맞춘 확신도 보정이 양자화 후에도 두 언어에서 똑같이 통하는가**로 바꾼다.

```bash
python run.py --main --auto-restart   # 예비실험에 쓰지 않은 12,926문항
python analyze.py results/main
python recalibrate.py results/main
```

### 분석 계획 (본 실험 데이터를 보기 전에 고정)

- **문항:** 예비실험 1,000문항을 뺀 나머지 전부. 절반은 보정용, 절반은 평가용.
- **보정:** temperature scaling. bf16에서 언어별로 맞춘 T를 nf4에 그대로 적용한다.
- **1차 지표(하나):** 보정 후 과신의 양자화 전후 변화, 한국어 − 영어.
  판정은 차이 2%p 이상이고 Holm 보정 p < 0.05 (모델 × 조건 전체를 함께 보정).
  신뢰구간이 ±2%p 안이면 "의미 있는 차이 없음".
- **2차 지표:** 언어별 과신 변화, ECE, NLL, 영어 T를 한국어에 쓴 경우, 보정 전 과신 차이와 답변 기준의 오답률(`analyze.py`).
- **재보정 비용:** nf4에서 k = 50~1,000문항으로 T를 다시 맞춘다. 전체로 맞춘 ECE보다
  1%p 이내인 경우가 90% 이상인 가장 작은 k를 "충분한 문항 수"로 본다.
- **모델 추가:** 다국어 대 한국어 특화 비교는 탐색적 결과로만 보고한다.

계획을 바꾸면 이유와 시점을 여기에 남기고, 논문에도 밝힌다.

### 계획 변경 기록

**2027-01-01, 본 실험 결과를 분석하기 전.** 노트북 실행이 전원 문제로 계속 끊겨 클라우드 GPU로 옮긴다.

- 모델을 4개로 늘린다: Qwen3-1.7B, Qwen3-8B, Kanana-1.5-2.1B, Kanana-1.5-8B.
  1차 지표와 판정 기준은 그대로이며, Holm 보정은 4개 비교 전체에 적용한다.
- 노트북에서 일부 끝난 본 실험 결과는 분석하지 않고 버린다. 모든 조건을 같은 서버에서 처음부터 돌린다.
- 배치 크기는 16,384토큰, 최대 64문항으로 바꾼다(모든 조건에 동일).
- 모델 크기와 계열에 따른 차이는 탐색적 결과로만 보고한다.
- 실행 스크립트: `cloud.sh`

## 알아둘 점

- 1,000문항은 작은 차이를 잡기에 부족할 수 있습니다. 40문항 시험의 분산으로는 최소 검출 차이가 대략 7%p입니다.
- 문항 수를 늘려 다시 볼 때 예비실험의 p값을 논문 결과로 쓰지 마세요. 문항 수를 먼저 정한 본 실험의 결과를 씁니다.
- `rtnK`는 가중치만 반올림한 모의 양자화라 속도와 메모리 이득은 없습니다.
- 객관식 확신도만 측정합니다. 자유 생성의 환각은 이 실험으로 말할 수 없습니다.
- 한국어 문항은 번역본이라 번역 품질의 영향이 섞일 수 있습니다.

테스트: `python -m pytest`

## 본 실험 결과 (2027-01-02)

언어당 12,926문항, RTX 6000 Ada, 코드 `07441f4`. 원본과 표는 `results/main/`.
1차 지표: bf16에서 맞춘 보정을 nf4에 그대로 썼을 때의 과신 변화, 한국어 − 영어(%p).

| 모델 | 차이 [95% CI] | Holm p | 판정 |
| --- | --- | --- | --- |
| Qwen3-1.7B | +2.9 [+1.5, +4.3] | 0.00015 | 차이 있음(한국어 쪽) |
| Qwen3-8B | −3.3 [−4.3, −2.3] | <0.0001 | 차이 있음(영어 쪽) |
| Kanana-1.5-2.1B | −0.5 [−1.6, +0.6] | 0.40 | 의미 있는 차이 없음 |
| Kanana-1.5-8B | −1.7 [−2.7, −0.6] | 0.0027 | 판단 불가(0과는 다르지만 2%p 이상인지 불확실) |

양자화가 한국어의 확신도를 일관되게 더 망가뜨린다는 가설은 지지되지 않았다. 방향이 모델마다 다르다.
