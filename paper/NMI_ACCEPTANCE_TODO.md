# Nature Machine Intelligence — 엄격한 심사자 관점 점검과 Accept 필수 TODO

대상 원고: *Situation engineering: separating evidence applicability from availability in AI systems*
기준: SituationCatch-Bench **v0.2**, E5 재실행(2026-11-01), 사전 등록된 E6 다중 패밀리 재현과
E7 LLM 센서 연구(2026-11-02 사전 등록, `paper/PREREGISTRATION_E6_E7.md`, Amendment 1 포함). 모든 수치는 저장소의
감사 통과 원자료에서 나온 것이며, 이 문서는 근거 없는 결과를 만들지 않는다.

---

## 1. 심사자 총평 (지금 원고를 그대로 낸다면)

**예상 결정: editorial reject 또는 major revision.** 형식 요건(NMI Article 3,500단어·6개 디스플레이 항목·
150단어 초록, 참고문헌·그림 규격)은 모두 충족한다. 그러나 NMI가 요구하는 "기계지능에 대한 실질적 진전"의
근거가 아직 약하다. 남은 거절 사유는 형식이 아니라 **증거의 범위**다.

### 예상 거절 사유 (심각도순)

| # | 예상 심사 지적 | 현재 상태 | 해소 방법 |
|---|---------------|-----------|-----------|
| R1 | 핵심 증거가 **합성·자기설계(co-designed) 벤치마크**다. oracle 100%는 구성상 당연하다. | 원고가 이를 "conformance suite"로 명시. v0.2에서 정답 편향·최신성 지름길은 제거(통제 baseline 47–54%, 7개 ablation 모두 자기 범주만 300오류). | 독립 저자의 자연어 평가셋 (P0-2) |
| R2 | 제안된 개입(situation prompt)이 **효과가 없다** — 왜 이 프레임워크를 출판하나? | v0.2에서도 situation−structured = −2.9, −14.8, −2.9 %p. 원고는 이를 null-to-negative로 정직하게 보고하고, 예측 실패를 Discussion에 명시. | **부분 해소(E6)**: 사전 등록 판정 규칙상 3개 패밀리 중 1개만 CI>0 → "차이 없음". 유일한 양의 대비(Llama +19.5)는 추출기 산물로, 사후 민감도 분석에서 −1.9 [−7.1, +1.9]. 논문의 주장은 "situation 필드는 situation awareness가 아니다"로 유지. |
| R3 | **단일 공급자(Gemini)** 결과다. | **부분 해소(E6)**: 6개 모델·4개 패밀리(Gemini + 사전 등록 Meta·DeepSeek·Qwen), 다중 패밀리 감사 PASS. 남은 공백: Gemini 외 **독점(proprietary) 패밀리 없음**(Anthropic·OpenAI는 크레딧 소진으로 Amendment 1에서 제외, 한계로 명시). | Anthropic·OpenAI 모델로 같은 스크립트 재실행 (P0-1b) |
| R4 | "병목은 sensing"이라는 결론이 **규칙 기반 센서**에서만 측정됐다. LLM의 sensing 오류는 직접 측정되지 않았다. | **해소(E7)**: 4개 LLM이 규칙 센서와 같은 입력으로 state를 채워 같은 엔진에 투입. end-to-end 65.7% → 79.0–87.1%, 비시간 항목 71.1% → 85.6–96.1%, source conflict 0→100%, temporal은 모두 33–40%(텍스트에 시각 정보 없음). 결론을 "규칙 센서 특유의 gap + 텍스트에 없는 정보"로 수정. 사전 등록 해석 규칙의 두 분기 어느 쪽도 깔끔히 적용되지 않음을 그대로 보고. | — |
| R5 | "RAG" 조건이 실제 검색이 아니다. | **이번에 수정**: 항목당 claim ≤3개라 top-3가 전부이며, 실제 조작은 *메타데이터 제거*임을 본문·표·Methods에 명시. | 방해 문서가 섞인 코퍼스 검색 baseline (P1-2) |
| R6 | 인간 검증(IAA)이 없다. | 70문항 blind 패킷·Kaggle 노트북 준비 완료, v0.2로 재생성. | 주석자 3명 실측 (P0-3) |
| R7 | 통계: 군집이 7개뿐이라 bootstrap CI가 불안정. | **이번에 수정**: Methods에 "7개 군집, 근사·경계값 가능, 서술적 보고" 명시. | 더 많은 시나리오 패밀리 (P0-2와 함께) |
| R8 | "situation engineering"이 기존 개념(situation calculus, DST, belief revision)의 **재명명**이 아닌가. | Methods "Relation to prior formalisms"에서 차이를 명시. | 심사 대응에서 비교표 강조 (P2) |

---

## 2. 제목 결정

**현 제목 유지(최종).** "Situation engineering: separating evidence applicability from availability
in AI systems"는 E6/E7 이후에도 정확하다: E6에서 같은 claim이라도 timestamp가 없으면 시간 의존 항목이
23–50%로 무너지고(가용성≠적용성), situation 프롬프트 효과는 주장하지 않는다. 대안 "Evidence
applicability, not availability, limits …"는 E7이 LLM 센서에서 sensing gap 대부분이 사라짐을 보였으므로
*인과적 병목*을 단정하는 제목은 오히려 근거가 약해졌다. 따라서 변경하지 않는다.

---

## 3. 이번에 원고에서 직접 고친 것 (근거 있는 수정만)

- **벤치마크 v0.2**: 범주 내 정답·최신성 균형화, 통제 baseline을 단일 "situation-blind" 계열로 정의,
  불용어 처리로 어휘 누출 제거. v0.1과 결과는 `data/v0.1/`, `results/v0.1/`에 보존.
- **모든 결정적 결과 재계산**: 100.0 → 66.5 → 45.1%, ablation 7/7 범주 특이적, 그림·보충표 재생성.
- **E5 전체 재실행**(같은 3개 모델): 0 실패, 무결성 게이트 PASS, 모든 기록 reasoning token 0.
- 초록·서론·결과·논의·evidence ladder의 E5 서술을 v0.2 감사 수치로 교체.
- 프레임워크 **예측의 성패를 논의에 명시**(통제 예측은 성립, 첫 신경망 예측은 불성립).
- RAG 조건의 실체(메타데이터 제거)를 명시, 7-군집 CI 한계, 분석계획 불변·호스팅 모델 재현성 한계 명시.
- 중복(관찰성 단락, 논의의 계층 목록·중복 수식) 제거 → 본문 3,350/3,500단어.
- 참고문헌 25개 재검증(24개 자동 확인, 1개는 PhilPapers·Stanford 기록으로 확인).
- **E6 (P0-1)**: 사전 등록 → Amendment 1(비용) → Meta·DeepSeek·Qwen 3,258건 실행, 실패 0, reasoning token 0,
  감사 PASS. Extended Data Table 2·4 추가, 결과 섹션 재작성. 사후 민감도 분석은 별도 표기.
- **E7 (P1-1 재설계)**: LLM 센서 4종, Extended Data Table 5. 보관 JSON을 사후 매핑하는 원안 대신, 사후
  조정 위험이 없는 사전 등록 센서 과제로 바꿈.
- `audit_multifamily.py`가 게이트웨이를 하나의 패밀리로 세던 오류를 개발사 기준으로 수정(테스트 추가).
- 초록 148/150, 본문 3,408/3,500단어, 디스플레이 항목 ≤6, Extended Data 5개(인용 순서), overfull 0.
- **E8 (무펀딩, 무료 엔드포인트만; 사전 등록 + Amendment 1)**: 모든 성공 호출 비용 0.
  - E8a: NVIDIA Nemotron·rednote dots·Recursive Flint, 모델당 630+210건, 감사 PASS(3개 개발사).
    H1 +0.5 [0.0, +1.9], −6.7 [−17.1, 0.0], −11.9 [−24.8, −1.0] → 판정 규칙상 차이 없음. H2 전 모델 성립
    (temporal RAG 50.0–56.7% vs structured 96.7–100%). 민감도 재채점도 판정 불변. 사후 점검: Flint는 추론을
    끌 수 없어 출력 한도 절단(situation 84/210)이 음의 대비를 만듦(절단 없는 항목 0.0 [−3.1, +2.3]).
  - E8b: SituatedQA temporal 300문항, Nemotron·dots. NL-H2 성립(+22.2, +26.7, 통제 항목은 0 포함),
    NL-H1 불성립(+4.7 [0.0, +9.4], −2.7 [−6.6, +1.0]). 질문 원문은 라이선스 미기재로 재배포하지 않음.
  - Extended Data 6–8 추가, 결과·Methods·초록·논의 반영. 초록 148/150, 본문 3,496/3,500단어, overfull 0.

---

## 4. Accept를 위한 필수 TODO (우선순위)

### P0 — 없으면 거절 가능성이 높음 (추가 실험·검증 필요)

**P0-1. 독립 모델 패밀리로 E5 확장** — *R2, R3* — **완료(오픈웨이트 3개 패밀리)**
- 결과: 판정 규칙 미충족(차이 없음), H2는 모든 패밀리에서 성립. 원고 반영 완료.

**P0-1b. 독점 패밀리 추가(남은 공백)** — *R3*
- `anthropic/claude-sonnet-5.5`, `openai/gpt-6.1-sol`로 `code/run_e6_e7.sh`의 모델 목록만 바꿔 실행.
  새 사전 등록 Amendment로 고정한 뒤 실행할 것. 예상 비용: 원래 실행이 약 $5에서 소진된 점으로 볼 때
  **$15–30 이상**(실행 전 OpenRouter 가격표로 확인). 담당: 크레딧 충전 후 Claude 실행 가능.

**P0-2. 독립 저자의 자연어 평가** — *R1, R7* — **부분 완료(E8b temporal + E9 geographic/scope, 2개 모델)**
- E9 (사전 등록 + Amendment 1): SituatedQA geographic 297문항. 지역 명시 효과 +29.6 [+22.9, +36.2],
  +40.7 [+33.2, +48.3]; situation − structured −2.7 [−6.7, +1.3], −6.1 [−9.6, −2.9]. dots 제공자가 총기 허가
  질문 3개를 매번 거부(HTTP 400)해 두 모델 모두에서 제외(Nemotron 300개 전체 민감도 분석은 결론 동일).
- 남은 범주(observer, counterfactual, source conflict, modality, hidden premise)는 접근 가능한 무료 자연
  데이터가 없음. P0-1b(독점 패밀리)는 무료 엔드포인트가 모두 오픈웨이트라 무료로 불가.
- 내용: 생성기를 모르는 사람이 쓴 자연 질문·증거(목표 1,200 시나리오, 3개 도메인; 보충 Note 14의
  사전 명세). 최소한 SituatedQA 전체 temporal split 등 공개 자연 벤치마크로 12개 스모크 테스트를 대체.
- 담당: 데이터 라이선스·저자 섭외는 사용자, 실행·분석은 Claude 가능.

**P0-3. 인간 주석 일치도(IAA) 실측** — *R6* — **완료(2026-11-22)**
- 결과: Fleiss κ world 0.92, answer 0.72, source 0.49, observer 0.43, scope 0.36, action 0.25,
  modality 0.20, temporal −0.07(코드북 문항 모호). 다수결–정답 일치 97–100%(temporal 63%).
  주석자 1의 빈 answer 1칸(저장 누락)은 본인에게 다시 받아 채움(Cato), 70문항 전체로 계산. Methods·보충 Note 10·Discussion 반영.
- 보완(2026-11-29): 6개 칸에서 한 라벨이 82–94%를 차지해 κ가 낮아짐(kappa paradox). Gwet AC1 0.73–0.98(temporal 제외),
  temporal은 AC1 −0.06·쌍별 일치 47%로 쏠림이 아닌 실제 불일치. `code/human_agreement_robustness.py`, 보충 Table 3.
  남은 보완: temporal_state 문구를 고친 뒤 같은 70문항 재주석(사람 필요).
- 내용: v0.2 패킷 3개를 독립 주석자 3명이 작성 → Kaggle 노트북으로 Fleiss κ 산출.
- 담당: **사용자**(주석자 섭외). 절차: `paper/annotation_packets/KAGGLE_STEP_BY_STEP.md`.

### P1 — 심사 통과 가능성을 크게 높임

**P1-1. LLM의 state 추출 정확도 직접 측정** — *R4* — **완료(E7)**
- 남은 점: claim-level slot 점수는 어휘 차이로 결정 정확도와 잘 맞지 않음(본문에 명시). 의미 기반 slot
  매핑은 새 사전 등록 없이는 하지 않는다.

**P1-2. 방해 문서가 포함된 실제 검색 baseline** — *R5*
- 내용: 항목별 claim에 다른 항목의 claim(방해물)을 섞은 코퍼스에서 top-k 검색. "관련성 ≠ 적용성"을 검색 문제로 검증.
- 주의: 이 벤치마크의 항목들은 같은 인물명·사건 템플릿을 공유하므로, 다른 항목의 claim은 어휘적으로
  구별되지 않는 방해물이 되어 검색 실패와 적용성 실패를 분리하지 못한다. 독립 코퍼스(P0-2)에서 수행할 것.

**P1-3. 사전 등록**: E6/E7은 git 커밋으로 완료. P0-2는 실행 전 같은 방식으로 고정하고, 가능하면 OSF에도 등록.

**P1-4. E6 자연어 점검 확대** — **완료(E8b, 300문항; 12문항 스모크 테스트를 대체)**.

### P2 — 권장

- 강한 프롬프트 baseline — **부분 완료(E10, 사전 등록)**: CoT·self-reflection을 E8a 3개 모델에 추가(1,260건, 비용 0).
  situation − CoT: dots +0.5 [−1.9, +3.8], Nemotron −6.2 [−16.7, 0.0], Flint −12.9 [−22.4, −4.8];
  situation − self-reflection: +0.5 [0.0, +2.4], −6.7 [−17.1, 0.0], +1.4 [−10.5, +12.9] → 판정 규칙상 차이 없음.
  Flint는 출력 한도 절단이 많음(self-reflection 94/210). Extended Data Table 10(한도 10개 도달), 본문 3,500/3,500.
  few-shot(결과를 본 뒤 프롬프트 작성 필요)과 self-consistency(무료 한도 초과)는 미실행.
- R8 대응용 비교표(situation calculus·DST·belief revision 대비 무엇이 새로운가)를 Extended Data로.
- 다국어·다중모달 확장은 범위 밖으로 명시 유지.

---

## 5. 제출 행정 (사용자만 가능)

- [ ] Zenodo로 저장소 아카이브 → **DOI**를 Data/Code availability에 기입 (`.zenodo.json` 준비됨).
- [ ] Nature Portfolio **Reporting Summary**와 Editorial Policy Checklist 작성(제출 시스템에서).
- [ ] 커버레터(`paper/COVER_LETTER.md`)의 추천 심사자·제외 요청·프리프린트 여부 기입.
- [ ] 생성형 AI 사용 고지는 Methods에 있음 — 실제 사용 범위와 일치하는지 저자 확인.

---

## 6. 판단 요약 (E6/E7 이후)

**예상 결정: major revision 가능 수준, 단 desk reject 위험은 여전히 중간.** R3·R4는 상당 부분 해소되었고
R2는 다중 패밀리 null로 "결과가 일반적"임을 보였다. 남은 핵심 거절 사유는 **R1(합성 벤치마크)과 R6(인간
검증 없음)**이며, 이는 사람·데이터가 필요하다(P0-2, P0-3). 독점 패밀리 부재(P0-1b)는 심사자가 지적할
가능성이 높지만 비용만으로 해결된다. 지금 제출한다면 커버레터 Version A(업데이트됨)를 쓰되, P0-2·P0-3
없이 Article로 내는 위험을 감수하는 것이고, 보수적으로는 Version B(presubmission enquiry)가 안전하다.

---

## 7. 판단 갱신 (E8–E10 이후, 2026-11-18)

- **해소된 것:** 모델 다양성(9개 모델·7개 개발사, 일부 사전 등록), 자연어 증거의 첫 두 범주(시간 E8b, 지역 E9),
  강한 프롬프트 기준선(CoT·self-reflection, E10). 세 결과 모두 같은 방향: situation 프롬프트는 이득이 없고,
  적용 조건 변수(타임스탬프·날짜·지역) 자체가 결정적이다.
- **남은 거절 사유:** 나머지 5개 범주의 자연어 증거, Gemini 외 독점 패밀리(P0-1b — 유료 크레딧 필요,
  계획은 `PLAN_P0_1B_PROPRIETARY.md`). R6(인간 주석)은 2026-11-22 완료: 3명·70문항, answer κ 0.72,
  상태 칸은 대부분 0.20–0.49, temporal 칸은 코드북 모호로 −0.07.
- **공간:** 본문 3,500/3,500단어, Extended Data 10/10개. 새 결과는 보충자료로 보내거나 기존 내용을 줄여야 한다.
- **권고:** P0-3이 완료되어 Article 투고도 가능하다. 다만 상태 칸 일치도가 낮고 독점 패밀리가 하나뿐이므로,
  편집자 의견을 먼저 듣는 presubmission enquiry(커버레터 Version B)가 여전히 더 안전하다.

---

## 8. 데스크 리젝 재점검 (2026-11-23)

| 항목 | 기준(Nature 계열 일반 지침·제3자 안내 기준, 공식 페이지는 로그인 필요로 미확인) | 현재 |
|---|---|---|
| 초록 | ≤150단어 | 149 |
| 본문 | ≤3,500단어 | 3,500 |
| Methods | 약 3,000단어 이내 | 4,046 → **2,999** (미수행 프로토콜을 보충 Note 15로 이동) |
| 표시 항목 | ≤6 | 그림 4 + 표 2 |
| Extended Data | ≤10 | 10 |
| 참고문헌 | ≤50, 첫 인용 순서 | 25, 순서 일치, 모두 인용됨 |
| 그림 설명 | ≤350단어 | 38–74 |
| 필수 문단 | Data/Code availability, Author contributions, Competing interests, 윤리 | 모두 있음. 윤리 문단의 "인간 참여자 없음"을 주석자 3명 기술로 수정 |
| 폭 | 본문 영역 초과 없음 | 본문·보충 PDF 전 페이지 측정, 초과 0, Overfull 0 |
| 참고문헌 실재·정확성 | Crossref, arXiv, ACL Anthology, NeurIPS, Open Library 대조 | 25/25 확인, SituatedQA 저자 표기 1건 수정 |

### 8.1 재점검 (2026-11-24): 단어 수 계산 오류 수정

이전 점검의 단어 수 계산은 `%`를 LaTeX 주석으로 보고 줄 끝까지 지웠는데, `66.5\%`처럼 이스케이프된
퍼센트 기호 뒤의 문장까지 지워 실제보다 적게 셌다. 올바르게 세면 초록 154, 본문 3,622, Methods 3,013단어로
세 가지 모두 한도를 넘었다. 의미를 바꾸지 않는 압축으로 **초록 149, 본문 3,497, Methods 2,989**로 맞췄다.
점검은 이제 `code/check_desk_reject.py`(한도·표시 항목·참고문헌 순서·필수 문단·자리표시·폭·Overfull·
Extended Data/보충 Note 참조)와 `code/check_references.py`(25개 참고문헌을 원 기록과 대조)로 재현된다.
참고문헌 재검증(`code/check_references.py`, 결과 `paper/results/reference_check.json`): **25/25 일치**.
