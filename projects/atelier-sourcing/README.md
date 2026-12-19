---
title: "atelier-sourcing — 취향 특수 소싱 데스크 발행 팩 (공개분)"
kind: publish-pack
updated: 2026-12-18
audience: "유진 님 로컬 봇(버드/Orca/Claude Code) — 영문 X·Threads·Reddit 발행용 (한국 네이버·한국 SNS는 2026-12-18 중단)"
status: draft
---

# atelier-sourcing 발행 팩 — 공개분만

취향 특수 소싱 데스크(`https://yujin0049.github.io/atelier-sourcing/`)의 **공개 원고·발행 큐·규칙·사실표**다. 로컬 봇이 이 폴더만 읽고 **영문 바이럴 훅 20편 + (중단된) 블로그 20편·릴스 20종**을 순서대로 다룰 수 있게 정리했다.

> **경계 1줄:** 이 폴더에는 **공개해도 되는 것만** 있다. 중국 공장 협상 문구(C01~C10) · 공장 직링크 · 매입 원가 원본 · 마진 구조 · 내부 링크는 **여기에 없다**(내부 전용, `downloads/sourcing_share_master_package_20261218.md` §🔒).

## 0. 2026-12-18 결정 — 한국 트랙 중단, 해외(영문) 전면 전환

유진 님이 **2026-12-18** `«한국인묻으면 한철장사 및 알고리즘변화로인한 피로도대폭증가라 ㅎㅎ 해외가좋음 / 야그냥 블로그 닫고해외타깃하자»` 라고 결정했다.

| 항목 | 결정 |
|---|---|
| 네이버 블로그 20편 | **중단** — `publish-queue.csv` 1~20행 `status: paused` · 초안 파일은 보존(삭제 안 함) |
| 한국어 릴스·스레드·X 10쌍(R01~R10) | **중단** — 21~30행 `status: paused` · 초과 보존 |
| 새 기본 채널 | **영문 X · Threads · Reddit** + 영문 랜딩 `https://yujin0049.github.io/atelier-sourcing/en/` |
| 새 원고 | `global-hooks-20/` — 영문 바이럴 훅 20편(USD 표기) |
| 다시 켜는 방법 | 해당 행 `status`를 `draft`로 돌리고 `planned_date`를 다시 잡는다 |

전환 이유는 유진 님 판단 그대로다 — **한국인 상대는 «한철장사»** 이고, **네이버 알고리즘 변화로 같은 노력 대비 피로도가 급증**했다. 이 결정은 되돌릴 수 있지만, 되돌리려면 유진 님이 직접 말해야 한다(봇 임의 재개 금지).


## 1. 읽는 순서

| 순서 | 파일 | 무엇 |
|---|---|---|
| ⓪ | `global-hooks-20/` | **지금 쓰는 것** — 영문 바이럴 훅 20편(X·Threads·Reddit) + 복사용 HTML·큐 |
| ① | `rules.md` | 발행 규칙·금지·검수 5줄. **먼저 읽는다** |
| ② | `publish-queue.csv` | 30행 발행 큐(블로그 20 + 릴스·스레드·X 10쌍) — **30행 전부 `paused`** · `planned_date`·`status` |
| ③ | `blog-20/01-*.md` ~ `20-*.md` | 네이버 블로그 20편(중단·보존). 각 파일 프론트매터에 제목·키워드·타깃·CTA |
| ④ | `reels-sns-20.md` | 릴스 15초 대본 10종(R01~R10) + 스레드·X 10종(S01~S10) — 한국어(중단·보존) |
| ⑤ | `fear-hooks.md` | 공포·결핍 후킹 F01~F05(릴스·캡션·스레드·X 각 5벌) |
| ⑥ | `facts.md` | 공개 가능한 수치·출처·확인일 표. **여기 없는 수치는 쓰지 않는다** |
| ⑦ | `public-package.md` | 외부 공개 4종 목록·자가점검 5줄·내부 전용 제외 목록 |
| ⑧ | `gumroad-en/` | **Gumroad 영문 상품 런칭 키트** — $12 단품 · $19 번들 복붙·업로드 팩 · 검증·해시 (`README.md` · `facts.md`) |
| ⑨ | `../../../vault/70-research/R-gfw-info-tollbooth-6tracks-20261219.md` | **2026-12-19 후보 — «정보 시간차 요금소» 6트랙(전부 활성) + BJD·소규모 공방·앤틱 «리서치 검증 리포트»** (아래 §7) |

## 2. 발행 규칙 요약

- **영문 채널이 기본**(2026-12-18~): X · Threads · Reddit + `/en/` 랜딩. 한국어 블로그·SNS는 `paused`.
- **하루 1~2편**, 같은 훅을 X·Threads에 동시에 올리지 않고 **문장을 바꿔** 쓴다(플랫폼 중복 감점).
- **CTA 링크는 글당 1개**: `https://yujin0049.github.io/atelier-sourcing/en/` — X는 첫 리플, Threads는 본문 끝, Reddit은 본문 안 1개.
- **익명 톤**: 실명·재직 기관·학교·연락처·계좌를 쓰지 않는다.
- **숫자**: `facts.md`에 있는 값만, 기준일과 함께. 환율은 `1위안 = 199.62원`(2026-12-18 11:23 하나은행) — 발행일 환율이 다르면 다시 계산하거나 «예시» 표기.
- **사진 2~3장**(검색 화면·상세 사양·포장/검수) · 글 끝에 **다음 편 예고 한 줄**.
- **블로그 톤 = X식 훅**(2026-12-18 유진 님 «x식으로 올려»): 첫 1~2줄은 단정·숫자로 꽂는 훅, 본문은 1~2줄마다 줄바꿈한 짧은 구어체(반말), 어려운 용어·한자어는 빼고 숫자 비교만. 중국어는 복붙 한 줄만.

## 3. 이 폴더에 없는 것 (의도적으로)

| 내부 전용 | 이유 |
|---|---|
| 중국 공장 협상 복붙 문구 **C01~C10**(+보너스 3줄) | 공장과 조건을 조율하는 «일하는 방식» — 외부 공개 금지 |
| **공장 직링크·매입 원가 원본·마진율** | 우리 견적의 근거. 공개하면 협상력이 사라진다 |
| **내부 링크**(의뢰 폼 편집 주소·응답 ID 등) | 계정·권한 |
| **개인 신상** | 실명·연락처·계좌·직장·학교 — 공개물 어디에도 쓰지 않는다 |

## 4. 자동화 경계

로컬 봇이 해도 되는 것과 안 되는 것을 나눈다.

- **해도 된다(읽기·준비)**: 원고 읽기, 큐 갱신(`status`, `planned_date`), 초안 복사, 사진 파일 경로 정리, 발행 전 검사 5줄 실행.
- **사람 승인이 필요하다(H1)**: **실제 게시·예약 발행**, 댓글·DM 응답, 계정 로그인·2차 인증, 광고 집행.
- **하지 않는다**: 자동 댓글·자동 DM, 다계정 운영, 자동 로그인·세션 재사용, 타인 게시물·이미지 복제.

## 5. 검증

```
python3 scripts/vault_index.py --strict      # 링크·상태값 (이 폴더는 vault 밖이라 영향 없음)
python3 scripts/golden_check.py              # 10/10
ls projects/atelier-sourcing/blog-20 | wc -l  # 20
ls projects/atelier-sourcing/global-hooks-20  # hooks-20-en.md · hooks-20-en.html · queue-en.csv
python3 -c "import csv;print(sum(1 for _ in csv.DictReader(open('projects/atelier-sourcing/publish-queue.csv'))))"  # 30
python3 -c "import csv;print(set(r['status'] for r in csv.DictReader(open('projects/atelier-sourcing/publish-queue.csv'))))"  # {'paused'}
```

## 6. 원본·정본

- 원고 원본: 워크스페이스 `downloads/naver_blog_sourcing_20posts.md` · `downloads/sourcing_sns_hooks_and_china_prompts.md`(§0~②, §④, §⑤) · `downloads/sourcing_share_master_package_20261218.md`
- 반영 결정·근거: `vault/70-research/R-fear-scarcity-offer-ladder-20261218.md`
- 사이트 소스: `projects/yujin0049.github.io/atelier-sourcing/index.html` (별도 레포)
- 이 팩은 `downloads/naver_blog_sourcing_20posts.md`의 **현재 본문(X식 훅 버전)**을 그대로 옮긴다. 문구를 바꾸려면 원본을 먼저 고치고 여기로 다시 옮긴다(2026-12-18 2차 리라이트 반영).

## 7. 2026-12-19 후보 — «정보 시간차 요금소» 6트랙 · BJD·소규모 공방·앤틱 «리서치 검증 리포트» (유진 님 «적용해»·«이거 참고해서 해보자»·«아니 전부다 적용할건데»)

- **무엇:** 국내·영어권에서 못 구하는 **BJD·인디돌 · 소규모 공방(한정·예약제) · 앤틱·빈티지**를 사진·링크 1장에서 출발해 ① 원천 공방·정품 경로 ② 예약·제작 주기 ③ **리캐스트·표절 의심 신호** ④ **셴위 중고 시세** ⑤ 실측 단가로 정리한 **«리서치 검증 리포트»** — 단순 샤오홍슈 소개·**구매대행 아님**(무재고·무통관·무반품) `[설계]`.
- **가격 후보 `[제안]`:** 건별 **₩15,000~30,000 / $15~$45**(복잡도에 따라) — **유진 님 확정 전** · **`$12/$19` Gumroad 가격·구성은 그대로** · 네이버 블로그 30행 `paused` 그대로.
- **면책 1줄 고정(필수):** «사진 기반 리서치 참고용이며 최종 진품(정품) 보증이 아닙니다.» — «진품 보장»·«정품 100%» 금지 `[설계]`.
- **수익 사다리(전자책·가이드·강의·코칭) 4계층 `[제안]`:** Tier 0 **0원**(`1688-keyword-tool`·3분 숏폼·X 스레드·무료 AI 한도) → Tier 1 **$12~$19**(`ATELIER SOURCING` 영문 DB·프롬프트·키트 — **확정 가격 그대로**) → Tier 2 **$49~$99 / ₩59,000~₩99,000**(«1인 크로스보더 소싱·AI 아비트라지 워크플로» 강의·PDF — **1~6트랙 증명 뒤**) → Tier 3 **$150~$500**(1:1 세팅·맞춤 리서치) — **지어낸 실적·수강생 수 0** · «수익·조회수 약속» 금지 · 영문(세계) 우선 · `TASK-20261219-007`.
- **트랙 1~6 인박스:** `tasks/inbox/TASK-20261219-001.md`~`007.md` · 정본 `vault/70-research/R-gfw-info-tollbooth-6tracks-20261219.md` · 모듈 `vault/10-modules/M-b2b-reels.md` 「정보 시간차 요금소 6트랙」.
- **경계:** 게시·의뢰 응대·결제·계정은 **H1(유진 님)** · 이번 반영에서 계정·결제·게시·외부 발송 **0건** · **0원**.

## 8. 2026-12-19 — 랜딩·1688 툴 오류 3건 수정 (관세 정정 · 포지셔닝 · 체크아웃)

- **커밋:** `yujin0049/yujin0049.github.io` `5e8ab39` (2026-12-19) · 수정 파일 `atelier-sourcing/en/index.html` · `1688-keyword-tool/en/index.html`(신규) · `1688-keyword-tool/index.html`(EN 링크) · `1688-keyword-tool/README.md`.
- **관세 정정 (2026-12-19 확인):**
  - **US de minimis($800·Section 321) 전 국가 정지** — 2025-08-29 EO 14324 → 2026-06-24 CBP 규정(91 FR 37789 / 37801, 우편 규정 91 FR 66638로 2027-01-20 연장) → 2027-07-01 법정 폐지(P.L. 119-21 §70531(b)). 모든 상업 화물이 informal/formal entry + 전액 CIF 과세. 면세로 남은 것은 정당한 선물(≤$100)·여행자 휴대품(≤$200)뿐.
  - **미·중:** IEEPA 관세는 2026-02-23 종료 → Section 122 10% surcharge(2026-02-24~07-24) 종료 → 2026-07-24부터 **Section 301 강제노동 관세 +12.5%**(HTS 9903.05.31) + 기존 Lists 1–3 +25% / List 4A +7.5%. 2026-12-03 USTR 초과생산능력 제안(최대 20%/40%, 의견 ~2027-01-05), truce 조치·exclusions·항만수수료 정지는 2027-01-09/10 만료 예정으로 연장 공표 전(트럼프 12/10·중국 상무부 12/17 연장 의사 언급).
  - **EU:** 2026-07-01 €150 관세 면세 폐지(Council Reg (EU) 2026/382) → **€3/item line 정액 관세**(2026-07-01~2028-07-01) + 수입 VAT €0부터(IOSS ≤€150).
  - **UK:** VAT £0부터 · **£135 관세 relief 유지**(폐지 2028-10 이전, GOV.UK 2026-10-28).
- **사이트 변경:** ⑴ `atelier-sourcing/en/` — 계산기 목적국 모드(US/EU/UK/Other)로 교체(구 `$800 면세` 로직 삭제), **04 Verification Brief** 섹션 신설(*1-Item Factory vs Middleman Verification & Current Landed Cost Brief*) + **체크아웃 영역**(Tally 직결 · Gumroad 실 URL `atelier-sourcing-master-db` $12 / `-bundle` $19 · 무료 1688 체커 링크). Gumroad 상품 2건은 `Unpublished`(PayPal 정산 연결 후 Publish 시 활성) — `GUMROAD_URL_TBD` 주석 유지. ⑵ `1688-keyword-tool/en/` — 영문 글로벌판 신설(US·EU·UK 통관 체커, 한국어판 $150·KC는 한국어 탭 전용), 한·영 전환 링크.
- **사실 정정 메모:** Klips는 **$9.99/mo(세금 포함) · 30일 $1,895 · 누적 $1,909 · MRR $1,804 · 구독 209**(TrustMRR/Stripe 12/16) — `$12.99` · `MRR $1,851` 아님. 정본은 `downloads/six_tracks_live_research_20261219.md`.
- **⚠ 후속:** `global-hooks-20/hooks-20-en.md` **#05($800 문장)·#10·#20** 과 `rules.md` 21번에 구 de minimis 전제가 남아 있음 — 게시 전 재작성 필요(사이트에는 구 문구 0건).
