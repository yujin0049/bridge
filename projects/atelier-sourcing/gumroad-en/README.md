---
title: "atelier-sourcing · Gumroad 영문 상품 패키지 ($12 단품 · $19 번들)"
kind: product-kit
updated: 2026-12-19
audience: "유진 님 — Gumroad에 복붙·파일 업로드만 하면 되는 영문 디지털 상품 런칭 키트"
status: live
---

# atelier-sourcing · Gumroad 영문 상품 패키지 — $12 단품 / $19 번들

유진 님이 해외 달러 판매 채널(1순위 Gumroad)용 **영문 마스터 DB 상품 패키지** 제작을 «어»로 승인(2026-12-18)해 만든 런칭 키트다. Gumroad 계정을 열고 **복붙 + 파일 업로드만으로** 바로 판매할 수 있는 상태로 만들었다. `[확인·자체]`

> **2026-12-19 10:03 KST 게시 완료 (`live`)** — 한국 은행 계좌(KRW) 정산 연결 후 두 상품 모두 **Published** `[확인·자체·2026-12-19 게시 보고]`:
> - **$12 단품** `https://yujinspire67.gumroad.com/l/atelier-sourcing-master-db`
> - **$19 번들** `https://yujinspire67.gumroad.com/l/atelier-sourcing-master-db-bundle`
> 실제 판매 0건 · 잔액 `$0` · 최소 정산 `$100` · 정산 수요일 `[미확인·첫 정산 전]`.

## 1. 상품 2종 (복붙·업로드용)

| SKU | Gumroad 상품명 | 가격 | URL slug | 업로드 파일 | 크기 |
|---|---|---|---|---|---|
| 단품 | `ATELIER SOURCING — 4-Taste 1688 Factory Keyword & Cost DB (2026.12)` | $12 | `atelier-sourcing-master-db` | `downloads/atelier_sourcing_en_kit_20261218.zip` | 42 KB `[확인·산출물]` |
| 번들 | `ATELIER SOURCING — Master DB + AI Sourcing Prompt Pack (2026.12)` | $19 | `atelier-sourcing-master-db-bundle` | `downloads/atelier_sourcing_en_bundle_20261218.zip` | 49 KB `[확인·산출물]` |

- **단품 zip**: `READ_ME_EN.md` + `atelier_sourcing_master_db_en_20261218.html` (2파일) `[확인·산출물]`
- **번들 zip**: 단품 2파일 + `ATELIER_SOURCING_AI_PROMPT_PACK_EN_20261218.md` — AI 소싱 프롬프트 12종 `[확인·산출물]`
- **커버**: `downloads/gumroad_cover_1280x720_20261218.png` — 1280×720 · 16:9 · 1.28 MB. 기존 `atelier_sourcing_cover_20261218.png`(1344×756 · 텍스트 없음)를 1280×720으로 다운스케일해 재사용 `[확인·실측]`
- **썸네일(선택)**: `downloads/gumroad_thumbnail_1024x1024_20261218.png` — 1024×1024 · 같은 정물 정사각 크롭 `[확인·실측]`
- **복붙 키트**: `downloads/gumroad_listing_copy_en_20261218.md` — 제목 · 한 줄 요약 · SEO 설명 · 상세 설명 · Additional details · 태그 · 카테고리 · 업로드 체크리스트 `[확인·산출물]`

## 2. 상품 본품(영문 마스터 DB) 구성

- 4대 취향 20품목 카드 — A1~A5 가구·조명·오브제 / B1~B5 꾸뛰르·빈티지 의류·부자재 / C1~C5 보석·원석·아트글라스·실버 / D1~D5 하이엔드 네일·파츠 `[확인·산출물]`
- 1688·타오바오 중국어 검색어 100개(품목당 5개) — 공정·재질어, 원클릭 복사 + 카드별 «Copy all 5» `[확인·산출물]`
- 실측 단가·MOQ + 근거 리스트(상품명·가격·MOQ·공급자·확인일 2026-12-18) `[확인·산출물]`
- **USD 착지원가 계산기** — 공장가(¥)·수량·단위 중량·운송 방식(자동/특송/항공/해상)·관세 프리셋(0/6.5/8/13%)·FX(기본 ¥7.28 = US$1)·중국 내 운송·수입 VAT/GST·통관·검품·포장 + **US Section 321 de minimis 토글** + 대행 견적(20%) + 권장 판매가 ×3.5/×4.5 `[확인·산출물]`
- 포장·검수 체크 5개·리스크 3개(품목별) · 중국어 협상 문구 10종(복사 버튼 + 영문 설명) · 워크플로 6단계 · 수수료 구조 · 소규모 공방 의뢰 플레이북 · 수입 체크·수집 한계 `[확인·산출물]`
- 20품목 착지원가 예시는 계산기와 같은 식(FX 7.28 · 중국 내 ¥0 · VAT 0% · 통관 $30 · 포장 $0.40 · 보험 0.3%)으로 재계산 — 카드 표와 계산기 기본값(A2 `$7.89`) 일치 `[확인·실측]`
- 원화·한국 개인정보·직장·계좌 노출 0건 — 한글 0자 · `₩`/`KRW`/`Korea` 0건. 1688 검색어·협상 문구는 중국어 원문 유지 + 영문 설명 병기 `[확인·검색]`
- 오프라인 동작: 외부 의존은 Google Fonts 링크뿐(오프라인 시 시스템 폰트로 폴백) — 계산기·복사·필터·검색은 `file://`에서 그대로 동작 `[확인·실측]`

## 3. 검증 (2026-12-18)

| 항목 | 결과 |
|---|---|
| `python3 scripts/vault_index.py --strict` | exit 0 (깨진 링크 0) `[확인·실행]` |
| `python3 scripts/golden_check.py` | 10/10 (exit 0) `[확인·실행]` |
| `python3 scripts/gate_check.py data/agent_loop/runs/2026-12-18-gumroad-en-kit.json --strict-numbers` | exit 0 · PROCEED (V0~V5 PASS) `[확인·실행]` |
| 헤드리스 Chromium (`file://`, 오프라인) | 콘솔 오류 0 · 카드 20 · 필터 5/5/5/5 · 검색·빈 결과 안내 · 계산기 기본값 A2 $7.89 · de minimis 토글 · 프리셋 · 복사 버튼 130개 동작 `[확인·실측]` |
| 정적 검사 | 카드 20 · 검색어 100 · 문구 10 · 복사 버튼 130 · 중복 id 0 · JS 참조 id 누락 0 · 내부 앵커 누락 0 · 미닫힘 태그 0 `[확인·실측]` |

검증 스크립트: `/workspace/work/atelier-gumroad-en/test_html.py` · 빌드 스크립트: `/workspace/work/atelier-gumroad-en/build_master_db_en.py` (워크스페이스 작업본 — 공개 저장소에 커밋하지 않음).

## 4. Gumroad에서 할 일 (유진 님만 할 수 있는 단계)

1. Gumroad 로그인 → **New product** → **Digital product** `[설계]`
2. `downloads/gumroad_listing_copy_en_20261218.md` §1($12 단품)·§2($19 번들)의 영문 블록을 그대로 붙여넣기 `[설계]`
3. Content 탭에 zip 업로드 → Cover에 1280×720 PNG 업로드 → Share 탭 카테고리(`Business & Money › Entrepreneurship › Resources` 중 가장 가까운 항목) + 태그 10개 `[설계]`
4. Preview → Publish → 시크릿 창에서 구매 버튼·파일 다운로드 확인 `[설계]`

상세 체크리스트는 복붙 키트 §3에 있다. `[확인·산출물]`

## 5. 경계

- **2026-12-18 제작 시점:** 계정 생성 · KYC · 결제 · 게시 · 외부 발송 0건. → **2026-12-19 게시:** 정산 계좌(KRW)·상품 2개 게시 완료 · 실제 판매 0건 · 구매자용 PayPal Connect 미연결 `[확인·자체·2026-12-19 게시 보고]`.
- **이 저장소는 공개**이므로 유료 상품 원본(HTML·zip·프롬프트 팩)과 커버 이미지는 bridge에 커밋하지 않았다. 파일은 `/workspace/downloads/`에 있고 해시는 `facts.md`에 적었다. `[설계]`
- 이 노트에는 공개해도 되는 것(상품명·가격·구성·검증 결과)만 적었다. `[설계]`
- Gumroad 수수료 산수: `10% + $0.50` — $12 → $1.70(14.2%) · 순 $10.30 / $19 → $2.40(12.6%) · 순 $16.60. Discover 경유 주문은 +30%. `[확인·R-global-pivot-en-channels-20261218]`
- 태그는 Gumroad 편집기 기준 최대 10개·각 2–20자, 커버는 최소 1280×720 px·50 MB 미만, 썸네일은 최소 600×600 px — Gumroad Help 2026-12-18 열람. `[확인·공식 도움말]`

## 6. 연결

- 상위: `../README.md` (atelier-sourcing 발행 팩) · `../facts.md` · `../rules.md` (영문 채널 규칙 §I) · `../global-hooks-20/`
- 조사: `vault/70-research/R-global-pivot-en-channels-20261218.md` (Gumroad 정산·수수료)
- 원본(한국어): `downloads/sourcing_master_catalog_20261218.html` · `downloads/sourcing_master_catalog_20261218.md`
- 산출물 해시·사실표: `facts.md`
