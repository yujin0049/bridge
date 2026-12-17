---
type: raw
status: promoted
promoted_to: R-humanoit-3d-character-tiktok-20261217
promoted_at: 2026-12-17
topic: humanoit
source: https://x.com/azakhary/status/2133222828396724334 (2026-12-16 15:28:50 UTC = 2026-12-17 00:28:50 KST · fxtwitter API 열람) · https://github.com/azakhary/humanoit (2026-12-17 11:5x KST shallow clone 8930d80 · README.md · LICENSES.md · LICENSE · docs/{editor,companion,packages,browser-and-mcp,usage}.md · mcp/SKILL.md · src/automation/protocol.js · src/extremities/controls.js · src/content/{accessories.js,silver-jewelry.json} · src/app/{motion.js,voice-panel.js} · package.json · GitHub API) · 손 춤 배경: 光明日报 2026-06-17 · okdata 抖音挑战榜 2026-12-17 10:10 · AI 손 붕괴: The Verge 2024-02-16 · AI Tools Guidebook 2026-06-18 · 유진 님 지시 2026-12-17 "아니 시발 이걸로 사업하자" · "틱톡 온라인" + 추가 지시 "막 손 춤 있자나 도우인" · "거기에 반지랑 손톱 갈아껴서" · "거기에 허깅페이스 달아서" · Interastra "이런 것도 결합하면 좋을듯"
promote_to: R-humanoit-3d-character-tiktok-20261217
module: reels
created: 2026-12-17
tags: [raw, humanoit, tiktok, douyin, 3d-character, hand-dance, rings, nails, huggingface, threejs, interastra, 20261217]
---

# 2026-12-17 — Humanoit «오픈소스 3D 캐릭터 에디터» × 틱톡 온라인 — «이걸로 사업하자» (유진 님 지시)

## 원문 취지 (정제 전 · 요약)

- 유진 님이 X 게시물 `@azakhary`(`https://x.com/azakhary/status/2133222828396724334`)을 공유하며 **"아니 시발 이걸로 사업하자"**, **"틱톡 온라인"** 이라고 지시했다.
- 같은 날 추가 지시: **"막 손 춤 있자나 도우인"**(도우인·틱톡 유행 손 춤·手势舞 포맷과 결합) · **"거기에 반지랑 손톱 갈아껴서"**(손 클로즈업에 반지·네일 액세서리 교체 퍼널) · **"거기에 허깅페이스 달아서"**(Hugging Face 연동) · **"이런 것도 결합하면 좋을듯"**(Three.js 기반 MIT 태양계 시뮬레이터 Interastra 공유).
- 게시물 원문 요지(영문): *"As promised, I'm open-sourcing Humanoit — Human anatomy editor / Cloth creation, fitting and simulation / Hair grooming / Voice to face animation / Dynamic muscle squishing / Teeth, Feet, Hands identity / Detailed Eye iris design / Agentic MCP Support … Fully open source (MIT) … Runs in your browser (texture download+companion gpu helper needed) … Hands demo …"*.

## 확인한 사실 (같은 날 · 저장소 직접 열람 · X는 fxtwitter 경유)

- **저장소:** `https://github.com/azakhary/humanoit` — 제작자 Avetis Zakharyan(`@azakhary`, 아르메니아 · "20+ Years in game dev"). 생성 **2026-12-15 16:09 UTC(= 2026-12-16 01:09 KST)** · 마지막 푸시 2026-12-16 22:46 UTC · ★715 · 포크 114 · 워처 6 · 오픈 이슈 5 · 크기 14,100 KB · 기여자 2명(azakhary 32커밋, raydeStar 3커밋) · 릴리스·태그 0건 `[확인·1차·GitHub API]`.
- **클론:** shallow clone 성공, 39 MB · 파일 1,755개 · HEAD `8930d80a2d5f20c6e757915ed3e28734bcfde19c` (2026-12-17 02:46:21 +0400 = 06:46 KST, "Merge pull request #4 …") `[확인·실행]`/`[확인·1차·저장소]`.
- **X 게시물 수치(스냅샷):** 2026-12-16 15:28:50 UTC 게시 · 조회 195,070 · 좋아요 4,115 · 북마크 5,776 · 재게시 354 · 답글 139 · 인용 58 · 첨부 동영상 76.323초 · 작성자 팔로워 3,940 `[확인·2차·fxtwitter API]`.
- **라이선스:** 코드·문서·`Soft Porcelain v1` 텍스처 3장만 **MIT**(© 2026 Avetis Zakharyan and Humanoit contributors). `LICENSES.md`는 *"Except for the three Soft Porcelain maps, the grant excludes models, data, artwork and media"* 라고 명시 → **캐릭터 모델·리그 데이터·텍스처는 Epic UE EULA + OpenRigLogic**, Momentum Human Rig는 Apache 2.0 + Meta notice, SAFE-Hair(사진→3D 모발)는 **내부 비상업 연구 전용**, Stocking detail은 배포 검토 중, After Hours textile detail은 재배포 허가 없음, MetaHuman Speech 모델은 별도 라이선스 계약, NeDO 천 시뮬레이션은 GPL-3.0-or-later / NeDO-Metal Apache 2.0 `[확인·1차·LICENSES.md]`.
- **실행 형태:** 데스크톱 **Chrome/Edge** 전용 · **Humanoit Companion 필수**(첫 캐릭터부터) · 소스 실행은 **Node.js 22.12+** · 첫 설정에서 편집기 파일 **최대 약 440 MB**(packages.md는 필수 파일 **최대 약 464 MB**) + 설치기·도구 별도 `[확인·1차·README·packages.md]`. Companion은 `127.0.0.1:5868`에 바인딩, 승인한 origin과 1회 페어링. 천 시뮬레이션은 Apple silicon Metal(NeDO) / Windows x64는 Warp CUDA 또는 CPU, 인텔 맥 패턴 의류 불가 — **보조 GPU 솔버는 선택** `[확인·1차·companion.md]`. 음성(MetaHuman Speech)은 로컬 CPU, 별도 라이선스 모델·Python 패키지 필요 `[확인·1차·companion.md]`.
- **캐릭터 팩:** Epic UE 5.9 리비전에 핀된 입력 **161개**(GitHub 직접 8 · Epic 의존 아카이브 91개) → 필수 파일 **112개** + 스튜디오 헤어스타일 2종. 웹 편집기도 *"the user's licensed Epic pack"* 이 필요하다고 문서가 적는다 `[확인·1차·packages.md]`.
- **MCP:** Companion에 번들된 **로컬 stdio MCP 서버** · 5분 짜리 페어링 코드 · 포트 5867(대체 15867/25867) · 기본 inspect-only, control은 선택 `[확인·1차·browser-and-mcp.md]`. 도구는 **5개뿐** — `humanoit_pair` · `humanoit_inspect` · `humanoit_open_panel`(Body|Hair|Clothing) · `humanoit_set_hair_color` · `humanoit_set_garment_color` `[확인·1차·src/automation/protocol.js]`. 일반 스크립트 실행·셀렉터·스크린샷·파일 도구·제공자 접근은 없고, *"Procedural grooming and garment construction through MCP remain future work."* `[확인·1차·browser-and-mcp.md]`. **로컬 프로세스가 없는 클라우드 전용 클라이언트는 브리지에 닿지 못한다** `[확인·1차·browser-and-mcp.md]`.
- **내보내기:** `.humanoit` 편집 프로젝트 · **GLB(현재 포즈 + 보이는 의상)** · **GLB 애니메이션 리그(선택 클립)** · **OBJ** 표면 · CSV 측정값 · PNG 뷰포트 이미지 — **동영상 파일(MP4) 직접 출력은 목록에 없다** `[확인·1차·README]`. 리그는 `Pose → Rigging → Build rig`("Portable · 4 weights" — 표준 Three.js 재생용), 살아있는 천 시뮬레이션은 편집기에만 남고 내보낸 메시는 구운 자세 `[확인·1차·docs/editor.md]`. 애니메이션 라이브러리에 **"Import GLB, FBX or bake"**(.glb,.fbx,.uhmotion)가 있다 `[확인·1차·src/app/motion.js]`.
- **손:** `Hands → Shape → Hand identity`(Tapered almond 등 · Include finger pose) · `Hands → Pose` 프리셋 **Open · Fist · Pinch · Point · Hold · Fan** + 관절 점 드래그·비틀기 링 · `Hands → Measure`(관절·축 폭 비율, 손톱 겹침 검사) · `Nails`(Raised fingernails·길이·폭 등) · `Hand surface`(Detailed skin) `[확인·1차·docs/editor.md·src/extremities/controls.js]`. 손가락 뼈는 `thumb_ / index_ / middle_ / ring_ / pinky_` 접두 규칙 `[확인·1차·src/rig/body-fit.js]`.
- **액세서리:** `Clothing → Library → New accessory` — 부위 선택에 **Ankle + 손가락 5개(thumb·index·middle·ring·pinky) + 발가락 5개**, Band/Path로 그리기, 두께·둥글기·선 두께·금속 색, 좌/우/양쪽, 스켈레톤을 따라가고 접촉 그림자 투영, `.accessories.json`(`humanoit-accessories-1`, 최대 32 디자인, 128 KiB)으로 로컬 패키지 저장·내보내기 `[확인·1차·docs/packages.md·src/content/accessories.js·src/clothing/accessory-editor.js]`. **번들 `Silver jewelry v1` 4종은 발목 2 + 발가락 2(엄지발가락 4밴드 스택, 둘째발가락 밴드)이고 손가락 반지는 번들에 없다** `[확인·1차·src/content/silver-jewelry.json]`. 액세서리는 리그 내보내기에서 함께 순회 `[확인·1차·src/studio/rig-export.js]`.
- **Voice-to-Face:** 음성 업로드 → **MetaHuman Animator**로 얼굴 애니메이션 베이크(최대 64 MiB · 0.02초~10분) → GLB+오디오 zip 내보내기. Companion 로컬 voice 서비스 + 별도 라이선스 음성 모델(`Humanoit/PrivateAssets/Speech`) 필요 `[확인·1차·src/app/voice-panel.js·docs/companion.md]`.
- **손 데모 `/hands`:** `https://velvet-centrifuge-production.up.railway.app/hands` — 제목 "Hands · Velvet Centrifuge", **"Realism lab"** 뷰어(Reference detail 슬라이더 · Full shot/Upper hand/Lower hand/Wrist/Upper thumb/Lower thumb · Material breakdown · 프레임 재생) `[확인·2차·열람]`. 손 춤 편집기가 아니라 **손 재질·형태 리얼리즘 데모**.
- **손 춤(手势舞) 배경:** 2018년 抖音 '연도 10대 댄스' 1위였고 지금도 숏폼 댄스의 앞줄 `[확인·2차·보도·광명일보 2026-06-17]`. 抖音 챌린지榜 2026-12-17 10:10(베이징)에 "新年将至手势舞" 2위(863.9万 热度) · "耶手势舞教程" 26위 · "圣诞节手势舞来了" 35위 `[확인·2차·집계·okdata]`(비공식 집계 · 인용 금지).
- **AI 영상의 손 약점:** Sora 공개 당시부터 "hands are … not always hands" `[확인·2차·보도·The Verge 2024-02-16]`; 2026-06-18 가이드는 *"hands during motion still break across every frontier model — Sora 2, Veo 3.1, Kling 3.0, Runway Gen-4.5, Hailuo, Pika, Seedance"* `[확인·2차·가이드]`.
- **Interastra:** `github.com/vincentvito/interastra` — MIT · TypeScript · 2026-12-14 생성 · 마지막 푸시 2026-12-16 · ★4 · 포크 2 · `interastra.online` · 설명 "A real-time space simulator, an open world format and tools to build your own planetary systems." `[확인·1차·GitHub API]`. 유진 님 전달의 «26MB WebGL2 30FPS · `interastra-creator` 구조» 세부는 이번에 원문 확인 못 함 `[미확인]`.

## 냉정 메모

- **«MIT»는 코드·문서·Soft Porcelain 텍스처 3장만이다.** 캐릭터 모델·리그·텍스처(UE EULA), Momentum(Apache 2.0), SAFE-Hair(비상업 연구 전용), Stocking·After Hours textile(미검토), MetaHuman Speech(별도 계약), NeDO(GPL)가 섞여 있고, *"any assets embedded in an export"* 까지 확인하라고 LICENSES.md가 적는다 → **상업 사용 전 에셋별 권리 확인이 필요** `[확인·1차·LICENSES.md]`.
- **순수 클라우드 SaaS가 아니다** — 데스크톱 Chrome/Edge + 로컬 Companion 필수 · 첫 캐릭터부터 Companion · 편집기 파일 약 440~464 MB + 설치기·도구 · Epic 라이선스 팩 → **휴대폰·HF Space 통째 배포 불가** `[확인·1차·README·packages.md]`.
- **3D 모델 자체로는 틱톡 조회수·전환 안 나온다** — 리깅된 캐릭터는 소재이지 콘텐츠가 아니다. 손 춤 모션·트렌딩 오디오·계정·게시 리듬·플랫폼 규칙(AI 라벨 등)이 붙어야 조회가 난다. **동영상(MP4) 직접 출력도 없다** → GLB를 Three.js·Blender 등으로 렌더하거나 뷰포트를 캡처해야 한다 `[설계]`.
- **손 춤의 병목은 «모션»** — Humanoit은 손 포즈 프리셋 6종·관절 조작·외부 클립(GLB/FBX/.uhmotion) 임포트까지는 있고, 손 춤 댄스 라이브러리·MediaPipe 핸드 트래킹→본 리타게팅은 문서에 없다 `[미확인]`.
- **반지·네일 «실물» 커머스는 별개 사업** — 3D 반지 교체는 굴러가지만(부위에 손가락 5개 있음 · 번들 예시엔 손가락 반지 없음 · 직접 만들면 됨), 실물 소싱·재고·틱톡샵·표시광고·협찬 조건은 전부 `[미확인]`.
- **하루 된 저장소** — 2026-12-16 01:09 KST 생성, 릴리스·태그 0, 기여자 2, 독립 평가 0건. **파일럿으로만** 만진다.

## 판정 메모 (2026-12-17 · 유진 님 지시로 같은 세션 승격)

- **판정: 승격** → [[R-humanoit-3d-character-tiktok-20261217]] 신설. **리서치 + 실행 후보 `[설계]`** · 새 모듈·가격·티어·게이트 0건 · 설치·계정·결제·게시 0건 · **0원**.
- **3조건:** ⑴ 실행 가치 — 「손 춤 × 3D 손 리깅 × 반지·네일」이 [[M-b2b-reels]]·[[M-opaline-editorial-commerce]]·[[M-3d-minitool]]·[[R-ai-model-apparel-import-20261204]]의 기존 자리와 바로 연결된다 ⑵ 근거 — 저장소 직접 열람(README·LICENSES·docs·MCP 프로토콜·손/액세서리/음성 코드) + X 게시물 ⑶ 중복 아님 — 기존 3D 노트([[R-3d-showroom-benchmarks-20261122]]·[[R-3d-configurator-architecture-20261123]])는 쇼룸·컨피규레이터이고, 이 노트는 3D 캐릭터·손 리깅·액세서리 제작 툴과 틱톡 온라인 실행안이다.
- **연결:** [[00-raw-inbox]] · [[R-humanoit-3d-character-tiktok-20261217]] · [[M-b2b-reels]] · [[M-opaline-editorial-commerce]] · [[M-3d-minitool]]
