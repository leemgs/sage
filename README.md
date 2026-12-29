<p align="center">
  <img src="paper/assets/sage-logo.png" alt="SAGE research logo" width="360">
</p>

# SAGE

SAGE는 인공지능이 질문에 답하거나 행동을 결정할 때 단순히 관련 정보를 검색하는 데 그치지 않고, 시간, 범위, 정보 출처, 사건의 확정 여부, 관찰자의 지식 및 현실·가상 세계와 같은 현재 상황 상태를 명시적으로 구성하고 검증해야 한다는 **Situation Engineering** 연구입니다. 이 저장소는 상황 인식형 질의응답 구조인 SCQA와 SituationCatch-Bench를 통해 상황 정보의 누락이나 손상이 AI의 판단 정확도에 미치는 영향을 재현 가능하게 분석합니다.

## 현재 연구 산출물

- **SituationCatch-Bench v0.2**: 7개 상황 범주의 통제형 진단
  4,200개와 고정 생성 시드, 항목별 출력을 포함합니다. 범주마다 정답과
  주장 최신성을 균형화해 상수 답이나 "가장 최근 주장" 규칙이 우연 수준을
  넘지 못합니다(v0.1과 그 결과는 `paper/data/v0.1/`, `paper/results/v0.1/`에 보존).
- **SCQA 참조 구현**: oracle gold state에서 100.0%, 생성된 claim
  text에서 결정적으로 추정한 state에서 66.5%, 해당 state를
  의도적으로 손상한 조건에서 45.1%의 exact action-and-answer
  accuracy를 기록합니다.
- **Audited E5 pilot**: Gemini-family 3개 모델, 범주별 30개씩
  총 210개 항목에서 direct/structured/explicit-situation prompt를 매칭해
  평가했습니다(v0.2). Explicit-situation prompt는 세 모델 모두에서 structured
  prompt보다 높지 않았고(−2.9, −14.8, −2.9%p), 한 모델에서는 유의하게
  낮았습니다.
- **E6 사전 등록 다중 패밀리 재현**: Meta·DeepSeek·Qwen 모델(−4.3, +19.5, −0.5%p).
  사전 등록 판정 규칙(3개 중 2개 패밀리에서 CI>0)을 충족하지 않아 "차이 없음"으로
  보고합니다. +19.5는 추출기 산물이며, 사후 민감도 분석에서는 어떤 모델도 0보다 높지
  않습니다. Timestamp 없는 claim은 모든 패밀리에서 시간 의존 항목에 실패합니다(23–50%).
- **E7 LLM 센서**: 규칙 센서와 같은 입력으로 LLM이 state를 채우면 end-to-end가
  65.7% → 79.0–87.1%로 오르지만, 텍스트에 없는 시각 정보는 복원하지 못합니다.
- **Retrieval 및 natural-text checks**: timestamp 등 메타데이터 없이 같은
  claim을 주는 RAG는 전체 79.4%(structured 86.3%, situation 79.5%)였고,
  temporal 항목에서 44.4%로 무너졌습니다. SituatedQA 12개 스모크 테스트도
  포함하지만, 이 결과는 확증 결과가 아닙니다.

이 수치들은 구조화된 통제 환경과 단일 provider-family에서의 진단
결과입니다. 자연적으로 발생한 질문에 대한 일반적 성능 향상,
다중 모델 family 재현, 또는 배치 안전성을 입증하는 결과로 해석하면
안 됩니다.

## 저장소 구성

실행 가능한 소스와 개발 의존성은 `code/`에, 논문 및 연구 결과물은
`paper/`에 두는 2개 폴더 원칙을 적용합니다. 저장소 루트에는 안내, 인용,
라이선스와 저장소 설정 파일(`CITATION.cff`, `.zenodo.json`, `LICENSE`)만 유지합니다.

```
code/
├── scqa/engine.py                # SCQA 참조 구현 (상황 state 구성·검증 엔진)
├── run_diagnostic.py             # SituationCatch-Bench 생성 + 그림 2-4 데이터
├── make_figures.py               # 그림 2-4
├── run_experiments.py            # gold / predicted / corrupted-state 평가
├── run_e5.py                     # E5 실행 드라이버 (experiment_manifest.e5.json)
├── run_multimodel_eval.py        # provider별 LLM 평가 러너 (raw JSONL, 재개 가능)
├── run_e6_e7.sh, run_e8.sh, run_e9.sh, run_e10.sh   # 사전 등록 실험 실행 스크립트
├── audit_*.py, *_stats.py, make_*_table.py          # 무결성 감사, 통계, 논문 표 생성
├── annotation_cli.py, annotation_workbooks.py       # 독립 annotation 패킷·점수
├── check_reproducibility.sh      # clean clone 재현 검사 (PyPI 접근 필요)
├── make_submission_bundle.sh     # 제출 파일 묶음 → dist/nmi_submission/
├── requirements-dev.txt, requirements-diagnostic.txt
└── tests/                        # pytest 테스트
paper/
├── main.tex, supplementary.tex, section/, supplementary/, sn-jnl.cls, run.sh
├── data/                         # SituationCatch-Bench v0.2, LLM/RAG 샘플, SituatedQA ID 목록, v0.1/
├── results/                      # 항목별 결과, raw 응답(raw*/), 감사·통계, human_iaa/, simulated_iaa/
├── figures/, source_data/, annotation_packets/, presentation/, assets/
├── PREREGISTRATION_E6_E7.md, _E8.md, _E9.md, _E10.md
└── SHA256SUMS.txt                # 주요 산출물 체크섬
```

## 요구 사항

- Python 3.12. SCQA와 평가 코드는 표준 라이브러리만 사용합니다.
- 테스트: `pytest`, annotation workbook: `openpyxl` (`code/requirements-dev.txt`)
- 벤치마크 생성과 그림: `numpy`, `pandas`, `scipy`, `matplotlib` (`code/requirements-diagnostic.txt`)
- 논문 빌드: `pdflatex` (BibTeX 불필요)

## 빠른 재현

```bash
python code/run_diagnostic.py      # 벤치마크 + 그림 2-4 데이터 (requirements-diagnostic.txt 필요)
python code/make_figures.py
PYTHONPATH=code python code/run_experiments.py
PYTHONPATH=code python -m pytest -q code/tests
cd paper && ./run.sh
```

실험 산출물을 검사하는 추가 명령은 다음과 같습니다.

```bash
python code/audit_e5.py paper/results/raw/e5_gemini_*.jsonl \
  --data paper/data/situationcatch_llm_sample.jsonl \
  --conditions direct structured situation
python code/make_rag_table.py
cd paper && sha256sum -c SHA256SUMS.txt
bash code/check_reproducibility.sh   # clean clone에서 재생성 후 커밋된 파일과 비교
```

`code/tests/test_check_numbers.py`의 일부 테스트는 git history(논문 파일의 마지막
변경 commit)를 확인하므로 전체 history가 있는 clone에서 실행해야 합니다.

Annotation CLI는 빈 입력, 중복/누락된 항목 ID, 잘못된 CSV 행을 명시적으로 거부합니다. 실제 연구 데이터 없이 검증하려면 `python -m unittest discover -s code/tests -p test_annotation_input_validation.py`를 실행하세요.

## LLM 실험 재실행

E5 실행 계획은 API key 없이 `python code/run_e5.py --dry-run`으로
확인할 수 있습니다. `python code/run_e5.py --provider mock --smoke 5`는 비용 없이
실행 경로만 검사하며, 결과는 git에서 제외되는 `dist/e5_mock/`에만 기록됩니다.
실제 재실행은 manifest에 고정된 provider(OpenRouter)를 사용하므로
`OPENROUTER_API_KEY`와 provider 사용료가 필요합니다. E6·E7은
`bash code/run_e6_e7.sh`, 무료(`:free`) 엔드포인트만 쓰는 E8·E9·E10은
`bash code/run_e8.sh`, `bash code/run_e9.sh`, `bash code/run_e10.sh`로 실행·재개합니다
(E8b·E9는 SituatedQA 로컬 사본과 `code/prepare_situatedqa_eval.py`,
`code/prepare_situatedqa_geo_eval.py`로 만든 샘플이 필요합니다).
지원하는 키 환경변수 이름은 `OPENROUTER_API_KEY`, `GEMINI_API_KEY`,
`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `XAI_API_KEY`입니다.

평가 코드는 실제 API 응답을 raw JSONL로 보존하며, 누락된 model call을
가상 결과로 대체하지 않습니다. Human agreement는 실제 annotator 파일에서만
계산합니다. 세 명의 자원 annotator가 70개 층화 subset을 독립적으로 평가한 결과와
처리 절차는 [`paper/results/human_iaa/`](paper/results/human_iaa/README.md)에 있습니다.

## 논문 제출 상태

`paper/main.pdf`와 `paper/supplementary.pdf`는 `paper/run.sh`로 각각
3-pass `pdflatex` build를 수행합니다. 제출 전에는 저자가 다음
항목을 반드시 확인해야 합니다.

- 저자명, ORCID, 소속, 연락처와 blind-review 설정
- funding, competing-interests, 기관·고용주 공개 승인의 정확성
- 제출본을 고정하는 Git commit 또는 release tag
- 실제 archive deposit 후에만 기재할 DOI

Gemini 외 독점(proprietary) model family와 temporal 외 범주의 독립
natural-text corpus는 아직 완료되지 않은 확증 과제입니다(오픈웨이트·무료 모델 6개 개발사
복제, SituatedQA temporal 300문항 연구 E8, geographic 297문항 연구 E9, 더 강한 prompting
baseline 연구 E10, 자원 annotator 3명의 human inter-annotator agreement는 완료). 저장소는 이를 완료된 실험으로 주장하지 않습니다.
상세한 제출 gate는 [`paper/REVIEWER_READINESS.md`](paper/REVIEWER_READINESS.md),
재현 범위와 제한은 [`paper/README.md`](paper/README.md)에 있습니다.

## 연구 목적과 펀딩

이 연구는 어떠한 연구비나 수익도 받지 않은 **비영리·무펀딩 연구**입니다. 전 세계 연구자들의
연구 활동을 돕기 위한 재능 기부로 수행되며, 코드·데이터·결과를 MIT 라이선스로 공개합니다.
사전 등록된 E8·E9 실험은 비용 없이 재현할 수 있도록 무료(`:free`) 모델 엔드포인트만 사용합니다.

## 라이선스

코드, 논문 소스와 함께 배포되는 연구 산출물은 저장소 루트의
[`LICENSE`](LICENSE)에 명시된 MIT 라이선스로 재사용할 수 있습니다. 제3자
데이터에는 각 원출처의 라이선스가 별도로 적용됩니다.
