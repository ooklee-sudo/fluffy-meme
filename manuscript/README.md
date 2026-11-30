# 원고 조립과 남은 일

## 구조
- 섹션 파일: `00_front.md`(제목·초록) → `01_introduction.md` → `02_literature.md` → `03_model.md` → `04_analysis.md` → `05_evidence.md` → `06_discussion.md`(6절, 7절) → `07_references.md` → `A_appendix.md`(증명, 실험 세부).
- `python3 -I sim/build_manuscript.py`가 표(`sim/section5_tables.py`가 분석 결과 JSON에서 생성)와 그림(`figures/`)을 채워 `manuscript/manuscript_draft.md`를 만들고, 일관성 검사를 돌린 뒤 pandoc으로 `manuscript_draft.docx`를 만든다.
- 그림 생성: `python sim/make_figures.py` (numpy, matplotlib). 표 입력 JSON: `sim/table4_two_component.py`, `sim/free_crosscheck_analysis.py`, `sim/free_transfer_decomposition.py`.
- 이전 초안 파일(`msom_draft_*.md`)은 상태 메모와 주장 대장을 위해 남겼고 더 이상 원고의 원본이 아니다.

## 자동 검사가 확인하는 것
미해결 자리표시자, 옛 문자열(0.39, ISR 등), 핵심 숫자 (80,036; 11,352; 0.40; 0.74), 그림 1–4와 표 1–6의 캡션과 본문 참조, 명제 1–4, 한글·상태 태그 잔존, 본문 인용의 참고문헌 존재(단순 규칙이라 완전하지 않음).

## 아직 확인되지 않은 것 (투고 전에 해결)
1. ~~참고문헌 서지~~ **확정**: DeCCaF(8명, arXiv v3), Milgrom–Shannon, Topkis, Grassmann, Lee–Cohen, Naor, **Whitt(1993, POM 2(2):114–161, DOI 10.1111/j.1937-5956.1993.tb00094.x)**, **Allen(1990, 2판, Academic Press, ISBN 0-12-051051-0)**. 남은 것: 초판(1978)과 Cunneen의 원출처는 확인하지 못함(근사의 귀속).
1b. **비용 출처 확인 결과 (부록 C)**: 본문을 직접 확인한 것은 SQM 백서($8.82/호, 1.4회, $12.35/해결), BLS 두 페이지, Optoro COO의 30% 발언(CNBC 2025-06). **추가 확인**: EU261 Article 7 금액은 채택본 원문(legislation.gov.uk)에서 확인, Moffatt 금액은 Dentons 기사와 Fox Business 보도에서 직접 인용 확인, Javelin 백서 서지(Apgar, 2026-01-29) 확인. 판결 원문·Gartner 페이지·Mastercard 글·Javelin 전문은 접근이 막혀 2차 요약에 의존하며, 차지백 $128은 대형 이커머스 200곳 표본이다. **정정**: 재문의 비용은 Kustomer가 $14–30(출처 없음)이라 쓰고 이전의 "$8–16"은 근거가 없었다. SQM의 $12.35는 재문의 비용이 아니라 해결당 비용이다.
2. ~~보조정리 A1(자기 인계 포함)~~ **검증 완료** (`sim/chain_selftransfer.py`, `sim/check_proofs_selftransfer.py`): 무작위 40개 파라미터에서 a_c, z_c, P_c의 단조성, 임계의 H·d에 대한 단조성(동률 1e-9 허용), 검증 가치의 단조성·포화·포락선 항등식 위반 0건. 명제 3(d)(자기 인계에 대한 단조성)는 결합 논증으로 증명.
3. ~~그림 1–3의 파라미터~~ **달러 보정으로 갱신 완료**: 그림 1은 F=$12.35/22/44, 그림 2는 θ_h=0과 0.5 두 패널(자기 인계가 검증의 가치를 낮춰 검증 채택 칸이 줄어듦), 그림 3은 오류가 잦은 DeepSeek 유형(최대 손실 7~17%, 오류가 드문 Sonnet 유형에서는 0.1% 미만). 숫자는 `figures/figure_numbers.json`에서 원고와 캡션에 자동으로 채워진다.
4. ~~비용 파라미터~~ **달러로 보정함** (`sim/calibration.py`, 원고 부록 C). 사람 인계 $8.82(범위 $6–13.5), 오답 수리 $12.35(재문의 1회), 단계 비용·완료 확률·오류율은 우리 로그에서 측정. **남은 문제**: (i) 출처가 벤더·2차 자료라 SQM, ICMI, Gartner 원문 확인이 필요하고, (ii) 오답 비용 F는 도메인마다 다르며 $22와 $44는 근거 없는 가정이고, (iii) 지연 비용 ω는 BLS 중위 임금을 고객 시간 가치로 쓴 가정이다. **도메인별 F 근거(부록 C 표 C3, `sim/f_domains.py`)**: 소매 $29–157(반품 처리 $10–30 + 차지백), 항공 $8.8–609(Moffatt v. Air Canada CA$812, EU261 €250–600; 중대 사례 비율은 관측 불가라 가정), 코딩은 개발자 임금 $65/시간(시간 수는 가정). 소매 반품·차지백 비용의 1차 출처는 확인하지 못했다(벤더 자료). 도메인별 θ도 따로 추정했다(표 7): 효과는 소매에 집중되고 항공(50과제)은 구간이 넓어 검출 불가. 보정 결과 임계는 F/H 비율에 거의 전적으로 좌우된다 (F가 인계의 약 1.4배이면 횟수 규칙이 거의 작동하지 않고, 2.1배 이상이어야 5회 이내).
5. ~~경쟁 논문~~ **본문 확인 완료**: Wang & Rachev, Lin & Zhang, Lykouris & Weng(초록·서론·BACID 알고리즘·키워드 검색), Turan(전문), DeCCaF(초록·서론·키워드 검색; TMLR 2024 게재 확인). 남은 것: 투고 중인 저널(동시 심사 가능성) 확인.
6. **AI 사용 공개**: 이전 심사에서 AE가 AI 작성을 의심했다. 이 원고의 작성 과정에 AI가 쓰였다면 투고 저널(INFORMS/M&SOM)의 정책을 확인해 공개 요건을 따를 것. 문체를 사람이 다시 읽고 다듬는 것도 필요하다.
7. 분량(본문 약 5,500단어 + 부록)과 저널 양식 점검, 그림의 흑백 인쇄 가독성.
8. 결과의 한계는 본문 5.5, 6.3에 적어 두었다: 한 에이전트·한 도메인의 인계율 증가, 추정기 의존(DeepSeek), 탐색적 분석, 직접 조작하지 않은 검증.

## 업데이트: 오프라인 정책 평가 (5.5절, 부록 D)
- `sim/policy_eval.py`로 11,352개 런을 재현해 규칙별 비용 비교 (Table 9, Table D1). 결과: 오류 앞선 무음 실패가 대부분(26%/5%/7%), 단순 규칙은 F/H≤2.5에서 손실, 명제 1 임계는 손실을 피하고 DeepSeek F=44에서만 소폭 이득.
- A1을 "메시지 종류는 관측, 거짓 여부는 모름"으로 수정(3절, 4절 Remark).
- 가정: 인계 후 사람이 정확히 해결, 거짓 메시지 비중은 시나리오(10%/30%), 고객서비스만.
- 남은 일: 새 저널(DSS/JMIS 등)에 맞춰 커버레터·초록 재작성.

## POM 형식 (현재 투고처)
- 산출물: `WhenToEscalate_POM_main.docx`(본문, 1.5배 줄간격·11pt·여백 1인치, LibreOffice 기준 26쪽; 수식이 빠진 값이므로 Word에서 32쪽 이내인지 확인), `WhenToEscalate_POM_E-Companion.docx`(부록 A–D, 별도 파일로 업로드, 파일 지정 "E-Companion"), `CoverLetter_POM.docx`.
- 빌드: `python3 -I sim/build_manuscript.py` (manuscript_main.md / E-Companion.md 생성 후 docx 변환; 중간 docx는 삭제하고 위 이름으로 복사).
- 제목 25단어 이내, 초록 350단어 이내(약 290), 키워드 6개, 이중맹검(저자명·사사 없음). 1쪽은 제목+초록만.
- 참고문헌은 POM 예시 형식(Hayes, R. H., G. P. Pisano. 1996. …)으로 변환. 본문 인용은 저자·연도.
- 제출 전 확인: 커버레터의 [ ] 항목(부서 편집장, AI 사용 고지, 관련 연구), 이중맹검을 위해 공개된 초안·GitHub 저장소 비공개 처리, Allen(1990)/Whitt(1993) 서지 재확인, AI 사용 고지 정책.
