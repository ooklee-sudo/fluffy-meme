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

중단되면 같은 명령을 다시 실행하세요. 끝난 파일은 건너뜁니다.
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

## 알아둘 점

- 1,000문항은 작은 차이를 잡기에 부족할 수 있습니다. 40문항 시험의 분산으로는 최소 검출 차이가 대략 7%p입니다.
- 문항 수를 늘려 다시 볼 때 예비실험의 p값을 논문 결과로 쓰지 마세요. 문항 수를 먼저 정한 본 실험의 결과를 씁니다.
- `rtnK`는 가중치만 반올림한 모의 양자화라 속도와 메모리 이득은 없습니다.
- 객관식 확신도만 측정합니다. 자유 생성의 환각은 이 실험으로 말할 수 없습니다.
- 한국어 문항은 번역본이라 번역 품질의 영향이 섞일 수 있습니다.

테스트: `python -m pytest`
