# 제안서 덱 키트 (TASK-20261120-007)

다크 제안서 레퍼런스의 **레이아웃·정보 구조만** 가져와 조립 공장(`data/assembly_factory/`)의 `deck` 어댑터가 읽는 재료로 만든 폴더다. 조립 코드는 공장에 있고, 여기에는 토큰·예시·시험 제작물만 있다.

레퍼런스의 브랜드명·문장·수치는 어디에도 옮기지 않았다. 색은 `assets/references/b2b-proposal-dark-20261120/README.md` 5절의 근사값이다.

## 들어 있는 것

| 경로 | 내용 |
|---|---|
| `tokens/dark_navy_neon.json` | 색 10개·글자 크기 9개. 덱의 겉모습은 이 파일만 바꾼다 |
| `examples/geo_card_sample/manuscript.md` | 상품 카드 원고(초안). 덱에 들어가는 모든 문장·숫자의 원본 |
| `examples/geo_card_sample/spec.json` | 위 원고를 3단 카드 1장으로 배치한 spec |
| `prototype/` | 시험 제작 1건의 결과: `deck.pdf`·`deck.html`·`preview_s01.png`·`qa_report.json`·`human_checklist.md`, 그리고 1차 실행에서 막힌 기록 `qa_report_run1_block.json` |
| `geo/baseline_log_template.csv` | GEO 측정 기록표 머리줄(007 6-5절) |

## 다시 만들기

```
cd C:\Users\User\bridge\data\assembly_factory
python -I -X utf8 run.py build ..\proposal_kit\examples\geo_card_sample\spec.json
```

## deck spec 최소 계약

007 5-2절 초안을 002의 spec 문법에 맞춰 고친 것이다.

| 필드 | 뜻 | 5-2절과 다른 점 |
|---|---|---|
| `spec_version` `job_id` `profile_id` `adapter:"deck"` `inputs[]` | 공장 공통 필수 | `profile` → `profile_id`. `inputs`(원고 파일) 추가 |
| `kind:"deck"` `theme` | 테마 = `tokens/<theme>.json` | 테마를 슬라이드마다가 아니라 덱에 하나 |
| `slides[].id` `layout` | 지금은 `triad_problem_solution_kpi`만 | `kpi_funnel_2col`은 미구현 → preflight가 거부 |
| `slides[].eyebrow` `title` `footer` | **전부 `{"text","source"}` 노드** | 맨 문자열 금지(source 잠금) |
| `cards[].no` `accent` | accent는 토큰의 `red`·`blue`·`green` | 그대로 |
| `cards[].title` `subtitle` `boxes[].title` `boxes[].lines[]` | 글 노드. `boxes[].emphasis:true`면 테두리 강조 | `boxes`의 속 모양을 정함 |
| `numbers[]` `derived[]` | 수치 검산 대상. derived는 `{value, op:"sum"|"product", operands[], source}` | 추가 |
| (없음) `client` | — | 뺐다. 고객이 정해지면 원고에 쓰고 글 노드로 넣는다 |

`text`가 `null`이거나 `XX`·`~`·`Target`·`TBD`·`[확인 필요]`가 남으면 build에 들어가지 않는다. 원고에 없는 숫자도 마찬가지다.

## 검사 (007 5-3절 8항목)

| # | 항목 | 규칙 ID | 구현 |
|---|---|---|---|
| 1 | 텍스트 넘침 | `deck.overflow` | 박스마다 남은 높이(pt)를 잼. 0 미만이면 block |
| 2 | 고아 글자 | `deck.orphan` | 마지막 줄 2자 이하 → warn |
| 3 | 자리표시자 | `text.placeholders` | build 전에 block |
| 4 | PDF 글 추출 | `deck.text_extractable` | 쪽당 50자 이상(PyMuPDF로 추출. `pdftotext`는 없음) |
| 5 | 글꼴 임베드 | `deck.font_embedded` | 전부 임베드 + 지정 글꼴 |
| 6 | 표 행/열 | — | **없음**(표가 있는 레이아웃을 안 만듦). 대신 `deck.box_count` |
| 7 | 대비 | `deck.contrast` | 토큰 색으로 계산(픽셀 측정 아님). 본문 3쌍 4.5:1 |
| 8 | 쪽 수 | `deck.page_count` | slides 수와 일치 |

## 알아 둘 것

- 글꼴은 이 PC의 맑은 고딕을 PDF에 넣는다. 밖으로 보내도 되는지는 확인하지 않았다(`license.font`가 not_checked) — 확인 전에는 외부 발송 금지.
- `deck.html`은 같은 spec으로 만든 미리보기이고 PDF와 줄바꿈이 다를 수 있다. 브라우저로 여는 확인은 안 했다.
- 예시 카드의 문구는 초안이다. 유진님 확인 전이며 고객사·가격·실적이 없다.
