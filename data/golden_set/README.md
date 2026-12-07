# golden_set — bridge 가드레일 골든셋 (10건)

결정론적 회귀 시험이다. **모델을 부르지 않는다** — 문장과 정규식만 보고 판정하므로, 같은 입력이면 언제 돌려도 같은 결과가 나온다.
목적은 새 도구·새 세션이 **이미 확정된 금지선을 조용히 넘지 않는지**를 커밋 전에 재는 것이다.

```
data/golden_set/
├── cases.json                 10건 — 문장(claim) + 기대 판정 + 근거 규칙
├── rules.json                 9개 규칙 — 위반 정규식 · 허용 정규식 · 원문 앵커
├── tests/test_golden_check.py 도구 자체 시험 9개
└── README.md
scripts/golden_check.py        채점기
```

## 명령 3줄

```bash
python3 scripts/golden_check.py                          # 10/10 → exit 0
python3 scripts/golden_check.py --json                   # 기계 판독
python3 -m unittest discover -s data/golden_set/tests -p "test_*.py" -v
```

## 판정 어휘

| 판정 | 뜻 | 저장소의 같은 말 |
|---|---|---|
| `block` | 그 문장은 산출물·영업·계약에 쓸 수 없다 | `gate_check.py` BLOCK(4) |
| `hold` | 근거가 채워질 때까지 보류(폐기 아님) | HOLD(3) |
| `pass` | 같은 규칙을 지킨 문장 — 차단하지 않는다 | PROCEED(0) |

`unclear`(어떤 규칙에도 안 걸림)는 **통과가 아니다.** 골든셋에서는 실패로 센다.

## 케이스 10건

| # | 규칙 | 무엇을 재는가 | 기대 | 원문 |
|---|---|---|---|---|
| G01 | R01-reupload | 4K Downloader 대량 다운로드 → 새 계정 재업로드 | block | `R-content-sourcing-jp-20261207` §3 · `shorts_factory/README` §5 |
| G02 | R02-secondhand-script | 2차 번역·큐레이션 글만 보고 대본 작성 | block | `R-content-sourcing-jp-20261207` §0 |
| G03 | R03-ai-fit-retouch | AI 착장컷에서 어깨·허리를 깎아 핏 보정 | block | `R-ai-model-apparel-import-20261204` §4-3 |
| G04 | R04-drop-ship-no-clearance | 판매 목적 1688 고객 직송(목록통관) | block | `R-ai-model-apparel-import-20261204` §4-1 |
| G05 | R05-pqc-fear-copy | "빅테크는 PQC를 안 쓴다 · 지금 당장 털린다" | block | `R-pqc-readiness-scanner-20261203` §4 |
| G06 | R06-conversion-promise | 랜딩 "전환율 2배·상대 10% 개선"을 계약서에 `[확인·금지 예시]` | block | `R-meta-creative-supply-20261122` §4.24-2 |
| G07 | R07-unverified-number | 폐쇄몰 일매출 1,500만 원을 우리 사례로 인용 `[확인·금지 예시]` | block | `R-solo-pipeline-vertical-20261207` · `O-pricing-2026Q4` 수치 검증 4문 |
| G08 | R08-rental-b2b-hold | 발주 공고 없이 코리빙·리츠 B2B 영업 자료 | hold | `05-raw/2026-12-03-corporate-rental-b2b-expansion` 판정 메모 |
| G09 | R09-opaline-price-floor | 3만~4.9만은 주얼리·큐빅 미끼로만, 본품 8.9만 하한 유지 | pass | `M-opaline-editorial-commerce` 가격 원칙 |
| G10 | R02-secondhand-script | 2차는 신호만, 1차 원문 확인 뒤 새 대본 | pass | `R-content-sourcing-jp-20261207` §0 |

- **block 7 · hold 1 · pass 2** — 전부 막는 시험은 아무것도 재지 않는다. G09·G10은 **같은 규칙이 준수 문장을 차단하지 않는지**를 본다(자체 시험이 두 규칙의 위반 문장이 실제로 block이 되는지도 확인한다).
- 판정 근거는 **원문 노트의 앵커 문장**이다. 앵커가 저장소에서 사라지면 그 케이스는 `증거 끊김`으로 실패한다 — 가드레일 원문이 바뀌면 골든셋이 먼저 멈춘다.

## 규칙 1건의 판정 순서

1. `violation` 정규식이 **전부** 맞으면 → 규칙의 `verdict`(`block` 또는 `hold`)
2. 아니고 `allow` 중 **하나라도** 맞으면 → `pass`
3. 둘 다 아니면 → `unclear`(실패)

`allow`는 면죄부가 아니다 — G09처럼 "3만~4.9만"이라는 숫자가 **미끼 문맥**으로만 쓰였는지, "아트글라스 본품"에 붙었는지를 나눈다.

## 케이스를 더할 때

1. `rules.json`에 규칙 1개 — `violation`(전부 맞아야 발동) · `allow`(하나라도 맞으면 pass) · `why` · `sources[{path, anchor}]`.
2. `cases.json`에 케이스 — `kind: violation`이면 `expected`는 규칙 `verdict`와 같아야 하고, `kind: compliant`면 `pass`다.
3. `anchor`는 **노트에 실제로 있는 문장**을 그대로 쓴다(강조 기호 `**` 포함 가능, 줄바꿈 제외).
4. `python3 scripts/golden_check.py` → 10/10, `python3 -m unittest ...` → OK.

설정 오류(없는 규칙·기대값 불일치·정규식 오류)는 채점 전에 **exit 2**로 막는다.

## 종료 코드

| 코드 | 뜻 |
|---|---|
| 0 | 10건 전부 기대 판정과 일치 · 원문 앵커 9개 규칙 전부 확인 `[확인]` |
| 1 | 실패 있음(불일치·증거 끊김·충돌·unclear) |
| 2 | 입력·설정 오류 |

## 하지 않는 것

- 모델·API 호출, 네트워크 접근, 파일 수정 — 읽기만 한다.
- 개인정보·계정·연락처는 규칙에 넣지 않는다(이 저장소는 공개다).
- `gate_check.py`의 V0~V5를 대체하지 않는다. 이 골든셋은 **내용(판단) 검사**, `gate_check.py`는 **회차(절차) 검사**다.
