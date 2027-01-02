# sage docs

> SAGE 원고(`paper/`)를 뒷받침하는 문서 폴더입니다. 지금은 참고문헌 감사 보고서 1건이 있으며, 저자·심사자가 원고의 참고문헌 25개가 실재하고 정확하며 본문 인용과 맞는지 한 번에 확인할 수 있습니다.

![SAGE 참고문헌 감사 대시보드: 25개 검사, 23개 변경 없이 검증, 2개 수정, 허위·철회 0](figures/reference-audit-dashboard.svg)

<sub>📊 참고문헌 감사 대시보드(<a href="figures/make_figures.py"><code>figures/make_figures.py</code></a>로 생성): KPI 값은 감사 §1 인용, 분포는 감사 §3 행에서 산출. 항목별 상태는 감사 문서의 <a href="reference_audit_2026-12-31.md#status-board--every-entry-grouped-by-outcome">status board</a>에서 확인.</sub>

## 한눈에 보기

| 항목 | 값 | 근거 |
|---|---|---|
| 문서 수 | **1** (참고문헌 감사, 영어) | 이 폴더 |
| 기준 날짜 | 2026-12-31 | 파일명 / 감사 머리말 |
| 검사한 참고문헌 | **25** | 감사 §1 |
| 수정 | **2**건 (URL 1, 제목 하이픈 1) | 감사 §1, §2 |
| 허위 · 철회 | **0 · 0** | 감사 §1 |
| 상태 | ✅ 25 / 25 검증 · ⚠️ 저자 판단 메모 5건 (산출) | 감사 §1, §4 |

## 구조 지도

```mermaid
flowchart LR
    REF["paper/section/095_reference_nature.tex<br/>25 bibitem"] --> AUD["docs/reference_audit_2026-12-31.md"]
    MAIN["paper/main.tex<br/>cite 25개"] --> AUD
    AUD --> FIX["§2 수정 2건"]
    AUD --> NOTES["§4 저자 판단 메모"]
    AUD --> PRE["§5 기존 레포 메모<br/>SHA256SUMS 불일치"]
    FIX --> BUILD["paper/run.sh 재빌드<br/>main.pdf · supplementary.pdf"]
```

## 문서 카탈로그

| 문서 | 무엇을 담았나 | 날짜 | 읽을 때 |
|---|---|---|---|
| [reference_audit_2026-12-31.md](reference_audit_2026-12-31.md) | 참고문헌 25개 전수 실시간 검증(Crossref·OpenAlex·ACL·arXiv·OpenReview 등), 수정 2건 전후 비교, 재현 가능한 PDF 재빌드, 저자 판단 메모 | 2026-12-31 | 투고·수정 직전, 또는 심사자가 인용을 문제 삼을 때 |
| [figures/reference-audit-dashboard.svg](figures/reference-audit-dashboard.svg) | 감사 결과를 한 장으로 요약한 대시보드(KPI 카드, 결과 도넛, 식별자·검증 출처 막대). [`make_figures.py`](figures/make_figures.py)로 다시 생성 | 2027-01-02 | 10초 만에 상태를 보거나 발표 자료에 재사용할 때 |

## 어디서부터 읽을까

1. **현황만 빠르게** — 감사 문서 맨 위 *At a glance* 표와 원형 차트.
2. **무엇이 바뀌었나** — §2 수정 2건의 전/후와 근거.
3. **남은 판단** — §4 저자 판단 메모 5건(인용 키 연도 차이 등).
4. **특정 참고문헌 찾기** — §3 접힌 표를 펼쳐 인용 키로 검색.
5. **직접 재현** — §6 명령으로 PDF 재빌드와 체크섬 확인.
