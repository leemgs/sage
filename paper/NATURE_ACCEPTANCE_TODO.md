# Nature — 엄격한 심사자 관점 점검과 Accept 필수 TODO (2026-12-04)

투고처를 *Nature* (Article)로 확정한 뒤 다시 점검했다. 이 문서는 `NMI_ACCEPTANCE_TODO.md`를 대체하며,
NMI 문서는 이력으로만 남긴다. NMI 형식의 마지막 원고는 커밋 `6733b06`에 있다.

형식 규칙의 근거는 Nature의 연구 논문 체크리스트(`nature.com/documents/nature-manuscript-checklist-research.pdf`,
2026-12-04 열람)다. nature.com의 formatting guide 페이지는 로그인이 필요해 읽지 못했다.

---

## 1. 총평 (지금 원고를 그대로 낸다면)

형식은 이제 Nature 체크리스트를 통과한다(아래 3절). **남은 위험은 형식이 아니라 편집 기준이다.** Nature는
분야를 넘어서는 중요성과 큰 진전이 있어야 리뷰로 보낸다. 현재 증거로는 **desk reject 가능성이 높다.**
근거는 다음과 같다.

- 강한 양성 결과(100.0% → 66.5% → 45.1%, ablation 7/7 범주 특이적)는 생성기와 해법이 같은 스키마를 공유하는
  **적합성(conformance) 시험**이다. 원고도 그렇게 밝힌다. 따라서 양성 결과는 구성상 정해진 것이다.
- 핵심 신경망 개입(명시적 situation 프롬프트)은 **효과가 없다(null)**. 정직하고 해석 가능한 null이지만,
  Nature가 기대하는 "더 나은 방법" 또는 "새로운 현상" 중 어느 쪽도 아니다.
- 자연어 증거(SituatedQA)는 날짜나 장소를 주면 정확도가 오른다는 결과다(+22–41점). 원고 스스로 "예상된 필요조건
  점검"이라고 부르며, SituatedQA 원 논문과 방향이 같다. 새 발견으로 읽히기 어렵다.
- 범위: 자연어 증거는 7개 범주 중 2개, 모델 2개. 독점 패밀리는 Gemini 하나. 최신 최상위 모델(GPT·Claude급)이 없다.

**권고:** 먼저 presubmission enquiry(`PRESUBMISSION_ENQUIRY.md`, Nature로 갱신함)로 편집자 판단을 받는다.
Article로 바로 내려면 P0-A(비순환적 양성 결과)가 사실상 필요하다. 거절되면 NMI 형식(커밋 `6733b06`)으로 되돌릴 수 있다.

## 2. 예상 거절 사유 (심각도순, 심사자 관점)

| # | 사유 | 원고의 현재 대응 | 남은 공백 |
|---|---|---|---|
| R1 | **중요성·참신성 부족**: "적용 가능성 ≠ 가용성"은 직관적이고, 시간·장소 정보가 필요하다는 것은 이미 알려짐 | 실패 유형을 형식화하고 7개 축 진단 도구 제공 | Nature급 새 현상이나 방법이 없다 → P0-A |
| R2 | **순환성**: 벤치마크와 해법이 같은 스키마 | 적합성 시험으로 한정해 서술 | 독립 데이터의 양성 결과 없음 → P0-A, P0-C |
| R3 | **핵심 개입이 null** | 사전 등록 판정 규칙으로 null을 명확히 보고 | "그럼 무엇이 효과가 있나"에 대한 답 없음 → P0-A |
| R4 | **모델 범위**: 무료 엔드포인트, 독점은 Gemini뿐, 최신 추론 모델 없음 | 9개 모델·7개 개발사 | P0-B |
| R5 | **자연어 범위**: 7개 범주 중 2개, 모델 2개 | 한계로 명시 | P0-C |
| R6 | **통계 검정력**: 모델당 n=210(범주당 30), 넓은 CI, 다중 비교 | 군집 부트스트랩 CI, "검출 불가"로 표현 | P0-D |
| R7 | **사후 분석 의존**: Llama 재채점, Flint 절단 | post hoc으로 표시 | 새 연구에서 사전에 규칙 고정 → P0-E |
| R8 | **사전 등록의 신뢰성**: Git 커밋 날짜는 저자가 바꿀 수 있음. 이 저장소는 2026-07-18에 이력을 재작성한 적이 있다. 사전 등록 E6–E10은 그 이후인 2026-11-02~17에 커밋되었지만, 심사자가 날짜만 보고 이를 확인할 수는 없다 | Methods에 Git 전용임을 공개 | 새 연구는 OSF 등 제3자 등록 → P0-E |
| R9 | **인간 일치도**: 자원봉사자 3명·70문항, 여러 칸에서 κ 0.20–0.49, temporal κ −0.07 | Gwet AC1 병기, 코드북 모호성 보고 | P1-A |
| R10 | **용어 신설("situation engineering")에 대한 반감**: situation calculus, DST, belief revision, context engineering 재명명이라는 비판 | 본문에서 "새 이름이 아니라 보완 계층" 명시. **제목에서 신조어 제거(이번)** | ED 비교표 → P1-D |
| R11 | **배치·실사용 근거 없음** | 증거 사다리 표에 "미완료"로 명시 | P1-C |
| R12 | **재현성**: API 모델은 버전이 사라짐 | 원응답·감사 로그 전부 공개 | 모델 버전·날짜를 Reporting Summary에 기재 |

## 3. 이번에 원고에서 직접 고친 것 (근거 있는 수정만, 새 결과 없음)

| 항목 | 이전 | 이후 | 근거 |
|---|---|---|---|
| 제목 | "Situation engineering: separating evidence applicability from availability in AI systems" (88자, 콜론) | **"Separating evidence applicability from availability in AI systems"** (65자, 문장부호 없음) | 체크리스트: 75자 이하, 문장부호 금지. 신조어를 빼면 R10 위험도 줄어든다. 내용은 원고가 실제로 보인 것(두 속성의 분리)과 같다 |
| 초록 | 149단어, 인용 없음, 키워드 | Nature 요약 문단 210단어, 인용 [1–3], 키워드 삭제 | 체크리스트: 230단어 이하, 인용 1개 이상. 숫자는 모두 본문 그대로(`check_numbers.py` 78/78) |
| 소제목 | 최대 70자 | 모두 40자 이하 | 체크리스트: 40자 이하 |
| 구성 순서 | Methods → 진술 → 참고문헌 | 본문 → 본문 참고문헌(1–13) → Methods → Methods 참고문헌(14–25) → 데이터/코드 → 감사의 글 → Funding → 저자 기여 → 이해 상충 → Ethics statement → Correspondence → Extended Data | 체크리스트 순서. 참고문헌 목록을 분리하고 번호를 이어 붙임 |
| 진술 | Funding이 감사의 글 안에 있음, Ethics는 Methods에만 있음 | Funding, Ethics statement, Correspondence를 별도 절로 | 체크리스트 필수 진술 |
| 본문 | 3,465단어 | 3,422단어: 중복되던 "three-stage stress test" 소절을 앞 소절에 합침, 서론 끝의 어색한 문장을 고침 | 결과 수치는 그대로 |
| 점검 스크립트 | NMI 기준 | Nature 기준(제목, 요약 인용, 소제목, 참고문헌 분리, 진술 순서, 범례 300단어) | `code/check_desk_reject.py` PASS |
| 문서 | NMI 대상 | 표지 편지, presubmission enquiry, 체크리스트, README를 Nature로 | |

본문 길이: 체크리스트에는 단어 제한이 없다. 2차 출처에 따르면 Nature formatting guide는 "전형적인 6쪽 Article은
요약 문단 포함 약 2,500단어"라고 한다(미확인). 현재 3,422 + 210단어이므로 **편집자가 축약을 요청할 수 있다.**
줄이려면 우선 Framework 절의 "Testable predictions"와 Discussion의 중복, Results의 E5–E10 세부 내용을 Methods나
보충자료로 옮기는 것이 좋다. 다만 사실 관계가 바뀌지 않도록 저자 판단으로 진행할 것을 권한다.

## 4. Accept를 위한 필수 TODO (우선순위)

### P0 — 없으면 Nature에서 거절 가능성이 높음 (추가 실험·검증 필요; 원고 편집만으로는 불가)

**P0-A. 비순환적 양성 결과 (R1–R3, 가장 중요).** 적용 가능성 상태를 추출·검증하는 시스템(예: LLM 센서 + SCQA
검증 + 답변/질문/보류 정책)이 **독립 자연 벤치마크**(SituatedQA 전체, FreshQA, PAT-Questions, TimeQA, TDBench)에서
같은 자원을 쓴 기준선(RAG, 구조화 프롬프트, CoT, 시간 인식 검색)보다 낫다는 사전 등록 비교가 필요하다. 결과가
null이면 그대로 보고한다. 담당: 실행과 분석은 Claude가 할 수 있고, API 비용과 데이터 라이선스 확인은 사용자 몫이다.

**P0-B. 최신 독점 모델 (R4).** `PLAN_P0_1B_PROPRIETARY.md` 계획(Claude, GPT, Gemini Pro급; 추론 켬/끔 둘 다)을
사전 등록으로 고정한 뒤 실행한다. 예상 비용은 계획서 참조. 담당: 크레딧은 사용자, 실행은 Claude.

**P0-C. 나머지 5개 범주의 자연어 증거 (R2, R5).** observer, counterfactual, source conflict, modality, hidden
premise. 생성기를 모르는 사람이 쓴 문항이 필요하다(보충 Note 14의 사전 명세). 담당: 데이터 저자 섭외는 사용자.

**P0-D. 검정력 (R6).** 사전 검정력 분석으로 n을 정하고(예: 모델당 ≥ 1,000문항 또는 4,200 전체), 다중 비교 보정을
사전에 지정한다.

**P0-E. 제3자 사전 등록 (R7, R8).** 새 연구(P0-A–D)는 실행 전에 OSF나 AsPredicted에 등록하고, 재채점과 절단 처리
규칙도 미리 고정한다.

### P1 — 심사 통과 가능성을 크게 높임

- **P1-A. 인간 주석 2차 (R9):** temporal_state 코드북 문구를 고친 뒤 새 주석자(≥ 5명, 가능하면 훈련된 주석자)로 같은
  70문항 + 신규 문항을 다시 주석한다. 담당: 사용자(섭외).
- **P1-B. 방해 문서 검색:** 독립 코퍼스(P0-C)에서 top-k 검색으로 "관련성 ≠ 적용성"을 검색 문제로 검증한다.
- **P1-C. 실사용·에이전트 과제 (R11):** 일정이나 정책 질의처럼 상태가 바뀌는 도구 사용 과제에서 상태 검증이
  잘못된 행동을 막는지, 그리고 비용과 지연이 얼마인지 측정한다.
- **P1-D. 선행 형식론 비교표 (R10):** situation calculus, event calculus, DST, AGM belief revision, context
  engineering 대비 무엇이 새로운지 보여주는 표. ED가 10/10이므로 보충자료에 넣거나 ED 하나를 교체한다.

### P2 — 권장

- few-shot과 self-consistency 기준선(E10 확장), 다국어 점검, Zenodo DOI(되돌릴 수 없으므로 사용자 결정).

## 5. 제출 행정 (사용자만 가능)

1. **Ethics:** 성균관대에 "기관 윤리 심의 불필요" 표현이 맞는지 확인한다(이제 별도 Ethics statement 절에 있음).
2. **표지 편지:** 추천 및 제외 심사자, 프리프린트 여부를 채운다. Nature 독자에게 왜 중요한지 설명하는 문단은
   저자의 판단이 필요하므로 지어내지 않았다.
3. **최종 제출 형식:** Nature는 최종본에서 본문 그림과 Extended Data를 별도 파일로 받고(ED 표는 이미지), 그림
   Source Data는 그림당 엑셀 통합 문서 하나(패널당 시트 하나)로 받는다. 지금 리뷰용 PDF에는 그림이 본문 안에 있다.
4. **Nature formatting guide 확인(로그인 필요):** 본문 길이와 초기 투고 때 그림을 별도 파일로 내야 하는지.
5. **Reporting Summary**, ORCID 연결, subject terms(1–4개)를 투고 시스템에서 입력한다.
6. **커밋 해시:** 원고를 바꾼 마지막 커밋을 투고 양식과 enquiry에 쓴다(`SUBMISSION_CHECKLIST.md` 4절 0번).
