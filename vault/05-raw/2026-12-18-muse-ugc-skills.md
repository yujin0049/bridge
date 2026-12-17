---
type: raw
status: promoted
promoted_to: R-muse-ugc-7step-pipeline-20261218
promoted_at: 2026-12-18
topic: muse-ugc-skills
source: https://github.com/Frio99/muse-ugc-skills (README.md · README.en.md · skills/muse-ugc-video/{SKILL.md · steps/0-setup~7-edit.md · templates/prompts.md · scripts/*.py} · skills/photo-reverse-prompt/SKILL.md · muse2api-patch/* · LICENSE — 2026-12-18 07:4x KST 직접 shallow clone `fa027b6` · GitHub API repo metadata) · 유진 님 지시 2026-12-18 07:36 «ㄱ» (X `https://x.com/dbnnvvsh/status/2133446080729841996` — 본문 HTTP 403 `[미확인]`)
promote_to: R-muse-ugc-7step-pipeline-20261218
module: reels
created: 2026-12-18
tags: [raw, muse, ugc, ai-video, agent-skill, muse2api, b2b-reels, 20261218]
---

# 2026-12-18 — Muse 7단계 실사 UGC 스킬 «muse-ugc-skills» — bridge 반영 요청 (유진 님 지시 «ㄱ»)

## 원문 취지 (정제 전 · 요약)

- 유진 님이 **2026-12-18 07:36 KST** X 링크(`@dbnnvvsh` · `https://x.com/dbnnvvsh/status/2133446080729841996`)와 GitHub `Frio99/muse-ugc-skills`를 보내고 **«ㄱ»** 이라 지시했다. **게시물 본문은 열지 못했다**(HTTP 403) `[미확인]` — 판단 근거는 저장소 원문이다.
- 대상: `https://github.com/Frio99/muse-ugc-skills` — MIT(© 2026 Frio 弗里). Agent Skills 2개(`muse-ugc-video` · `photo-reverse-prompt`) + 단계 문서 8개(0 준비 + 1~7) + 영어 프롬프트 템플릿 4종 + Python 스크립트 3개(+공용 1) + `muse2api` 계정 동시성 패치. 설치 명령은 `npx skills add Frio99/muse-ugc-skills -g`.

## 확인한 사실 (같은 날 · 저장소 직접 열람)

- **규모·신선도:** 생성 2026-12-05 09:42Z · 마지막 푸시 2026-12-05 10:16Z · **이후 커밋 0** · 커밋 4 · 릴리스·태그 0 · **★100 · 포크 18 · 오픈 이슈 2** · API `size` 46 KB(작업본 172 KB) · 파일 20개 · HEAD `fa027b6` `[확인·1차·GitHub API/저장소]`.
- **핵심 3개:** ⑴ **정체성 기준 이미지(定妆母图) 1장에서만** 모든 컷의 사람을 파생(생성 클립 프레임 재사용 금지 — 얼굴 표류) ⑵ 클립마다 프레임을 뽑아 모도·제품과 나란히 붙이는 **대조 검수**(`review_sheet.py` · ffmpeg · 칸 360×640·6열·클립당 기본 5프레임) ⑶ 사용자 지적을 `my-rules.md`에 **검사 가능한 규칙**으로 누적 → 그 단계가 **2편 연속 새 지적 없이 통과하면 자동 검수로 졸업**, 거부 1회면 원점 `[확인·1차·SKILL.md]`.
- **수동/자동 3분할** `[확인·1차·steps/0]`: 생 이미지 = Gemini 웹/앱 **Nano Banana Pro**(무설정) ↔ Gemini API(`gemini-3-pro-image-preview`, 이미지당 과금) · 생 비디오 = **Muse 웹** 수동 ↔ **Docker + muse2api** · 편집 = CapCut 수동 ↔ **Hypit**(Node 22.15+). 수동 경로는 **현금 0원**, 자동 경로는 유료 API·크레딧.
- **불변 규칙 5개** `[확인·1차·SKILL.md]`: 생성 프롬프트는 **전부 영어**(중국어는 얼굴이 더 «모델 같아진다»는 저자 주장) · 얼굴은 모도 1장에서만 · 제품은 실물과 동일(변형·문자 변화·좌우 반전 = 재작업) · 모델 교체 가능 · 단계마다 사람 승인.
- **단계별 체크리스트** `[확인·1차·steps]`: 모도 6항목(피부 결·중립 표정·눈 뜨고 전얼굴·옷·**참고 인물과 다른 얼굴**·화면 문자 없음) · 콘티 7(단일 클립 약 10초 상한·인과 순서·결과 2.5초 정지·고정 카메라) · 첫 프레임 8 · 영상 검수 9(같은 사람·제품 무변형·대사 완결·억양·자체 자막 없음·감정·동작·B-roll 움직임) · 편집 9(반 문장 컷 금지·오프닝 들숨 0.2초 페이드·반응 시간 약 2초·결과 2.5초·자막 2~3단어).
- **편집표가 «단어» 기준** `[확인·1차·steps/7]`: *\"B01 盖在 A02 上：从 electrolyte sticks 说完开始\"* 처럼 **초가 아니라 대사 단어에 클립을 건다** → 재생성·순서 변경에도 위치 유지. 납품 2판(사용자 언어 자막 검수판 + 영어만 투입판), 9:16 H.264.
- **코드 실체** `[확인·실행]`: 스크립트 4개는 **표준 라이브러리만**(서드파티 import 0) — 이 컨테이너(Python 3.12 · FFmpeg n9.0.2)에서 `py_compile` **exit 0**, `review_sheet.py --help` 정상. **이미지·영상 생성은 0회**(키·계정·크레딧 없음) `[미측정]`.
- **muse2api** `[확인·1차·README]`: `czg86389-hub/muse2api`(MIT)가 **Muse 웹 앱을 로컬 API로 감싼다** — **Muse에 공식 영상 API가 없다**. 관리 페이지(`127.0.0.1:18610/admin`)에 **Muse 세션 쿠키 `hatch_sess`를 손으로 붙여넣어** 계정 등록. 패치는 **v1.6.14(`7034398`)** 기준, `MUSE2API_ACCOUNT_CONCURRENCY`(기본 1 · 저자 6 · 7 이상 미측정), `shm_size: 3gb`. 저자 경고 — *\"Muse 官方没有公布…上限\"* · *\"只用自己的账号，别批量刷量\"* · **127.0.0.1 바인딩**.

## 냉정 메모

- **한국어口播는 저자가 «커버 밖»** 이라고 적는다 — 체크리스트는 단일 인물·실내·제품 소지 장면 한정, **비영어·야외·다인·펫·앱 시연**은 이슈로 알려달라는 **미탐색 영역** `[확인·1차·README]`. 억양 항목도 영어 전제(*\"American, absolutely not British\"*) `[확인·1차·템플릿]`.
- **비공식 래퍼 = 리스크 위치가 유진 님 개인 Muse 계정**이다. 세션 쿠키는 자격증명이므로 레포·채팅·클라우드 금지. **약관 조항은 열람 0건** `[미확인]` → 상품화·고객 대행 전 1차 확인.
- **Muse 출력 해상도·fps·최대 길이 비공개** `[미확인]` → 우리 납품 9:16 1080×1920·30fps와 다를 수 있어 편집 단계 정규화 필요.
- **감각 판정이 섞여 있다** — «자연스러움»은 편마다 흔들린다. 계약·검수표에는 **객관 항목만**.
- 13일 된 1인 저장소(생성 당일 커밋 4개로 종료) → **파일럿으로만**.

## 판정 메모 (2026-12-18 · 유진 님 지시로 같은 세션 승격)

- **판정: 승격** → [[R-muse-ugc-7step-pipeline-20261218]] 신설. **리서치 + 도입 위치 `[설계]`** · 새 모듈·가격·티어·게이트 0건 · 설치·계정·결제·게시 0건 · **0원**.
- **3조건:** ⑴ 실행 가치 — [[M-b2b-reels]] 「실사 칸」의 **사람 컷 조달 경로** + **`review_sheet.py` 대조 검수 도구**가 바로 붙는다 ⑵ 근거 — 저장소 20개 파일 전부 열람 + GitHub API + 스크립트 실행 확인 ⑶ 중복 아님 — 기존 [[R-lowcost-ai-video-pipeline-20261216]]은 **제품·공간·질감**의 원가 절감, [[R-code-motion-pipeline-20261123]]은 **글자·숫자 코드 모션**, 이 노트는 **사람 얼굴·입모양·검수 루프**다 `[확인·1차·저장소]`.
- **연결:** [[00-raw-inbox]] · [[M-b2b-reels]] · [[R-muse-ugc-7step-pipeline-20261218]] · [[R-lowcost-ai-video-pipeline-20261216]] · [[R-code-motion-pipeline-20261123]] · [[R-cinetic-v3-motion-skill-20261217]]
