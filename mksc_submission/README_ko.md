# Marketing Science 투고본: 변경 사항과 할 일

## 파일
- `word/Manuscript_MKSC.docx`: 본문 Word 파일. 수식은 Word 수식 개체, 참고문헌은 INFORMS 스타일, Letter 용지, 여백 1인치, 12pt, 줄 간격 2줄(약 29쪽).
- `word/Online_Appendix_MKSC.docx`: 온라인 부록 Word 파일.
- `word/Cover_Letter_MKSC.docx`: 커버레터. **빨간 글씨**로 된 자리(편집장 이름, 저자 정보, AI 사용 진술, 선택 문단)를 채우거나 지우세요.
- `tools/word_build/`: LaTeX에서 Word 파일을 다시 만드는 스크립트(`make.sh`).
- `main.tex`, `refs.bib`: 본문(블라인드 심사용). pdfLaTeX와 BibTeX로 컴파일합니다(Overleaf 권장). INFORMS 템플릿(`informs4.cls`, `[mksc,blindrev]`)으로 옮길 때는 본문을 복사하고 `\bibliographystyle{informs2014}`로 바꾸면 됩니다.
- `online_appendix.tex`: 온라인 부록(OA.1–OA.6). 40쪽 제한에 포함되지 않습니다.
- `preview/*.pdf`: Word 파일을 LibreOffice로 PDF로 바꾼 미리보기입니다.
- `code/`: 원고의 모든 수치를 재현하는 스크립트(`numpy`, `scipy`, `mpmath` 필요).

## 구조 변경 (ISR 원고 → MKSC)
| ISR 원고 | MKSC 원고 |
|---|---|
| Prop 1–11 (adoption, hits, CES, 시장구조, IT paradox) | **삭제** (별도 논문으로 분리하거나 버림) |
| Lemma 1, Prop 12, 13, 14, 15 | Lemma 1, **Prop 1, 2, 3, 4** |
| Prop 18 + 19(a)(c) | **Prop 5** (labels와 rankings) |
| Prop 16, 17, 19(b), C.1–C.3 | 온라인 부록 Prop OA1–OA3, OA.1–OA.3 |
| Section 4.9 + 4.10 calibration | Section 7.1–7.2 (축약) |
| Section 5 Korea (4쪽 + 그림) | Section 7.3 (1쪽 + 표 1개, 그림 삭제) |
| 명제 19개 | **명제 5개 + 보조정리 1개** |

- 초록: 약 190단어(규정은 약 100–200단어).
- 새로 추가한 부분: 가정 하나하나를 현실 근거와 연결한 Section 2.5 "The Assumptions in Context"(에디터의 realism 지적에 대응), marketing 문헌 중심의 contribution, logit+free entry의 선행 이론(Anderson, de Palma, Thisse 1992; Dranove and Jin 2010)과의 관계 명시.

## 재현 중 발견해 수정한 것
1. **원 Table 6의 γ=0.82 열**: 실제로는 γ=γ\*(0.38)=0.8217에서 계산된 값이었습니다. γ=0.82로 계산하면 F가 작을 때 부호가 음수로 바뀝니다(γ<γ\*이므로 Prop 3과 일치). 열 제목을 "γ=γ\*≈0.82"로 고치고, 본문에 γ=0.80에서는 모든 비용 수준에서 음수라는 점을 덧붙였습니다.
2. **Ranking offset 수치(20%, 31%, 4.0배)**: F=10⁻⁶에서 재현됩니다. 하지만 ψ를 고정한 채 F가 더 작아지면(예: 10⁻⁹) offset이 1% 수준으로 줄어듭니다. 원고에 F=10⁻⁶이라고 명시하고, 이 한계를 정직하게 적었습니다.
3. **Structural fit**: 다시 적합해 보니 median log appeal 격차는 −0.25(원고 −0.24)이고 비율은 약 78%(원고 79%)였습니다. 재현값으로 고쳤습니다.
4. 나머지(Table 1, γ\*, q\*, π=0.38, γ 0.59/0.81/1.02, break-even 4–7 streams)는 모두 재현됐습니다.

## 제출 전 꼭 확인할 것
- [ ] **AI 사용 공개**: ISR 에디터가 GenAI 사용을 의심했습니다. 이번 재작성도 AI 도구로 했으므로, INFORMS의 AI 사용 정책을 확인하고 cover letter나 acknowledgments에 공개하세요.
- [ ] 새로 넣은 참고문헌 3개(Anderson et al. 1992, Dranove and Jin 2010, EU AI Act Art. 50)의 서지 정보를 확인하세요.
- [ ] OA.1 (108개 구성), OA.4 (1,068개), OA.5 (162개)의 수치 검증은 원래 코드(`planA_model`)의 결과를 그대로 옮긴 것입니다. 원 코드로 다시 확인하세요.
- [ ] "\$7 per year"(Section 7.2)도 원고 값을 그대로 옮겼습니다.
- [ ] Melon 데이터는 원 코드(`melon_ai`)에 있습니다. 그림을 다시 넣고 싶으면 온라인 부록에 추가하세요.
- [ ] 블라인드 심사이므로 companion code 위치는 익명 링크로 제공하세요.
- [ ] Cover letter에는 ISR에서 desk reject된 이력이 아니라, 이 논문의 초점(disclosure + free entry)을 강조하세요.
