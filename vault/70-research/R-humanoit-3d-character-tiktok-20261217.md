---
type: research
status: active
module: reels
tags: [research, humanoit, tiktok, douyin, 3d-character, hand-dance, 手势舞, ring, nail, commerce, mcp, huggingface, threejs, interastra, licensing, 20261217]
source: GitHub https://github.com/azakhary/humanoit — README.md · LICENSES.md · LICENSE · docs/{editor,companion,packages,browser-and-mcp,usage}.md · mcp/SKILL.md · src/automation/protocol.js · src/extremities/controls.js · src/content/{accessories.js,silver-jewelry.json} · src/app/{motion.js,voice-panel.js} · src/studio/rig-export.js · package.json (2026-12-17 11:5x KST shallow clone 8930d80 · GitHub API repo metadata) · X @azakhary 2026-12-16 15:28:50 UTC (= 2026-12-17 00:28:50 KST) status 2133222828396724334 (fxtwitter API) · 光明日报 2026-06-17 · okdata 抖音挑战榜 2026-12-17 10:10 · The Verge 2024-02-16 · AI Tools Guidebook 2026-06-18 · GitHub API vincentvito/interastra · 유진 님 지시 2026-12-17
created: 2026-12-17
---

# R-humanoit-3d-character-tiktok-20261217 — Humanoit: 오픈소스 3D 캐릭터 에디터 — «손 춤(手势舞) × 반지·네일 × 틱톡 온라인», 안 되는 것부터

> **계기:** 유진 님이 **2026-12-17** X 게시물(`@azakhary` — Humanoit 공개, https://x.com/azakhary/status/2133222828396724334)을 공유하며 **"아니 시발 이걸로 사업하자"**, **"틱톡 온라인"** 이라고 지시했다. 같은 날 추가 지시: **"막 손 춤 있자나 도우인"**(도우인 손 춤·手势舞 포맷과 결합) · **"거기에 반지랑 손톱 갈아껴서"**(손 클로즈업 반지·네일 교체 퍼널) · **"거기에 허깅페이스 달아서"**(Hugging Face 연동) · Interastra(`vincentvito/interastra`) "이런 것도 결합하면 좋을듯". 원문·요청 기록은 [[2026-12-17-humanoit-tiktok]].
> **성격:** **리서치 + 실행 후보 `[설계]`**. 새 모듈·가격·티어·게이트 **0건** · 설치·계정·결제·게시 **0건** · **0원**. 실제 로컬 구동은 하지 않았다(설치·실행은 승인 뒤 · 회사컴 설치 금지 G1).

## 1. 먼저 — 안 되는 이유 · 리스크

1. **«MIT»는 코드·문서·Soft Porcelain 텍스처 3장만이다** `[확인·1차·LICENSES.md]`. `LICENSES.md`는 *"Except for the three Soft Porcelain maps, the grant excludes models, data, artwork and media"* 라고 못 박는다. ⑴ **캐릭터 모델·리그 데이터·텍스처**는 Epic UE EULA + OpenRigLogic ⑵ Momentum Human Rig·포즈 데이터·스튜디오 맵은 Apache 2.0 + Meta notice ⑶ 사진→3D 모발(SAFE-Hair)은 **내부 비상업 연구 전용** ⑷ Stocking detail은 *"Distribution pending review"* ⑸ After Hours textile detail은 *"no redistribution clearance"* ⑹ MetaHuman Speech 모델은 *"Check the agreement supplied with the local speech package"* ⑺ NeDO 천 시뮬레이션은 GPL-3.0-or-later / NeDO-Metal Apache 2.0. 게다가 문서는 *"including any assets embedded in an export"* 까지 확인하라고 적는다. **→ MIT 한 줄로 상업 이용이 끝나지 않는다. 수출한 GLB에도 에셋이 들어 있다 — 에셋별 권리 확인 전에는 판매·영상 수익화를 확정할 수 없다.**
2. **순수 클라우드 SaaS가 아니다 — 로컬 Companion 의존** `[확인·1차·README·companion.md]`. 데스크톱 **Chrome/Edge만** · **첫 캐릭터부터 Humanoit Companion 필수** · 소스 실행은 **Node.js 22.12+** · 첫 설정에서 편집기 파일 **최대 약 440 MB**(packages.md는 필수 파일 **최대 약 464 MB**)에 설치기·도구 별도 · 캐릭터 팩은 **Epic UE 5.9 리비전에 핀된 입력 161개 → 필수 파일 112개**이고 *"the user's licensed Epic pack"* 이 필요하다. Companion은 `127.0.0.1:5868`에 바인딩하고, 승인한 origin만 붙는다. **→ 휴대폰에서 못 돌리고, HF Space 같은 정적 호스팅에 편집기를 통째로 못 올린다.** 보조 GPU 솔버(NeDO·Warp)는 **선택**이지 필수 조건이 아니다.
3. **3D 모델 자체로는 틱톡 조회수·전환이 안 나온다** `[설계]`. 리깅된 캐릭터는 **소재**이지 콘텐츠가 아니다. 틱톡·도우인은 첫 몇 초의 훅·포맷·오디오·계정·게시 리듬·플랫폼 규칙(AI 라벨 등)이 조회와 전환을 가른다. 그리고 **Humanoit은 동영상(MP4)으로 직접 내보내지 않는다** — 내보내기는 `.humanoit`·GLB·OBJ·CSV·PNG뿐이다 `[확인·1차·README]`. → **GLB를 Three.js·Blender 등으로 렌더하거나 뷰포트를 캡처해야** 숏폼이 된다. «3D로 손이 안 깨진다»는 **제작 이점**이지 **수요 보장**이 아니다 — 조회·전환을 약속하는 문구는 쓰지 않는다.
4. **움직임이 병목이다** `[확인·1차·저장소]`. Humanoit은 손 프리셋 **6종**(Open·Fist·Pinch·Point·Hold·Fan)과 관절 드래그, 외부 클립 **Import GLB, FBX or bake**까지는 있다. 그러나 **손 춤 댄스 라이브러리는 없다**. 빠른 손가락 안무를 어디서 가져와 이 리그에 리타게팅할지(수작업 키프레임 · 모션캡처 · MediaPipe 핸드 랜드마크→본 회전)는 문서에 없다 `[미확인]`.
5. **반지·네일 «실물» 커머스는 별개 사업** `[설계]`. 3D에서 반지 교체는 굴러간다(액세서리 부위에 손가락 5개 · 스켈레톤 추종 · `.accessories.json`). 그러나 ⑴ 손가락 반지는 번들 `Silver jewelry v1`에 없다(발목·발가락만) — 직접 만들어야 한다 ⑵ 프레스온 네일팁·참은 편집기에 슬롯이 없다 — 별도 메시를 손가락 끝 뼈에 붙여야 한다 ⑶ 실물 반지·네일 소싱·재고·틱톡샵·표시광고·협찬 조건은 전부 `[미확인]`.
6. **하루 된 저장소다** `[확인·1차·GitHub API]`. 생성 **2026-12-15 16:09 UTC(= 2026-12-16 01:09 KST)** · 릴리스·태그 **0건** · 기여자 2명 · ★715·포크 114(2026-12-17 ~11:50 KST 스냅샷) · 오픈 이슈 5. 독립 평가 0건, 공개 데모 영상은 자기 제작(76.323초). **파일럿으로만** 만진다.

## 2. 저장소 실체 — 2026-12-17 확인

| 항목 | 확인값 | 태그 |
|---|---|---|
| 저장소 | `https://github.com/azakhary/humanoit` · 제작자 Avetis Zakharyan(`@azakhary`, 아르메니아 · "20+ Years in game dev") | `[확인·1차·GitHub API]` |
| 라이선스 | 코드·문서·Soft Porcelain v1 텍스처 3장 = **MIT**(© 2026 Avetis Zakharyan and Humanoit contributors) — **에셋은 제외** | `[확인·1차·LICENSE·LICENSES.md]` |
| 생성·푸시 | 생성 2026-12-15 16:09 UTC(= 12-16 01:09 KST) · 마지막 푸시 2026-12-16 22:46 UTC | `[확인·1차·GitHub API]` |
| 규모 | ★715 · 포크 114 · 워처 6 · 오픈 이슈 5 · 저장소 14,100 KB · 파일 1,755개 · 클론 39 MB | `[확인·1차·GitHub API]` / `[확인·실행]` |
| 클론 HEAD | `8930d80a2d5f20c6e757915ed3e28734bcfde19c` — 2026-12-17 02:46:21 +0400(= 06:46 KST) · "Merge pull request #4 from raydeStar/codex/preview-watch-inputs" | `[확인·1차·저장소]` |
| 릴리스·태그 | **0건** | `[확인·1차·GitHub API]` |
| 기여자 | azakhary 32커밋 · raydeStar 3커밋 | `[확인·1차·GitHub API]` |
| 스택 | Three.js 0.181.2 · React 19.2.7 · Vite 7.3.8 · `@mediapipe/tasks-vision` 0.10.35 · zod 4.6.7 · Node.js 22.12+ · 데스크톱 Chrome/Edge | `[확인·1차·package.json·README]` |

- **X 게시물:** 2026-12-16 15:28:50 UTC(= 2026-12-17 00:28:50 KST) · 조회 **195,070** · 좋아요 **4,115** · 북마크 **5,776** · 재게시 **354** · 답글 **139** · 인용 **58** · 첨부 동영상 **76.323초** · 작성자 팔로워 **3,940** `[확인·2차·fxtwitter API]` — 수치는 그 시점 스냅샷.
- 게시물이 내세운 기능: *Human anatomy editor · Cloth creation, fitting and simulation · Hair grooming · Voice to face animation · Dynamic muscle squishing · Teeth, Feet, Hands identity · Detailed Eye iris design · Agentic MCP Support* `[확인·2차·X 게시물]`. *"Made with GPT 6.3 Astra #threejs … Nvidia NeDO simulations on apple silicon"*.
- **손 데모 `/hands`**: `https://velvet-centrifuge-production.up.railway.app/hands` — "Hands · Velvet Centrifuge" / **"Realism lab"** 뷰어(Reference detail 슬라이더 · Full shot·Upper hand·Lower hand·Wrist·Upper thumb·Lower thumb · Material breakdown · 프레임 재생). 손 춤 편집기가 아니라 **손 재질·형태 리얼리즘 데모** `[확인·2차·열람]`.

## 3. 라이선스 — «Fully open source (MIT)»의 실제 범위 `[확인·1차·LICENSES.md]`

| 구성요소 | 라이선스·조항 | 상업 사용 메모 |
|---|---|---|
| Humanoit 자체 코드·문서(에디터·Companion) | **MIT** | 사용·수정·배포 가능 — 고지 유지 |
| `Soft Porcelain v1` 텍스처 3장(`color.png`·`gray.png`·`normal.png`) | **MIT** | 상업 포함 사용·수정·재배포 가능(참조 사진·캐릭터 모델은 제외) |
| 캐릭터 모델·리그 데이터·텍스처 | **Epic UE EULA**(`public/licenses/Unreal-Engine.txt`) + OpenRigLogic | EULA 원문상 비상업 무료 · 상업은 연 매출 $10M 또는 Product 귀속 $1M 이상일 때 지급 의무(조문 해석 — **법률 검토 필요**) |
| Momentum Human Rig·포즈 데이터·스튜디오 맵 | Apache 2.0 + Meta notice | 고지 유지 |
| MediaPipe Tasks Vision·WASM 의존성 | MediaPipe + native 의존성 고지 | 고지 유지 |
| AnyHair solver(`public/hair-solver/`) | Apache 2.0 + DSH Studio notice | 고지 유지 |
| NixieFX 컨트롤(`src/app/nixie/`) | MIT | — |
| 사진→3D 모발(SAFE-Hair) | **내부 비상업 연구 전용** — HF `WANGAndyYucheng/SAFE-Hair`·face-parser는 별도 조항 | 상업 사용 불가(현 입력 기준) |
| Stocking detail(`Addons/stockings`) | *"Third-party material. Distribution pending review."* | 배포 전 검토 필요 |
| After Hours textile detail(`Addons/textiles`) | 사설 Nano Banana 산출물 — *"no redistribution clearance"* | 재배포 불가 |
| MetaHuman Speech 모델·얼굴 매핑 | *"Check the agreement supplied with the local speech package"* + Epic publisher terms | 별도 계약 확인 |
| 천 시뮬레이션 NeDO | Blender 통합 GPL-3.0-or-later · NeDO-Metal Apache 2.0 | GPL 주의 |
| 로컬 입력(Humanoit Starter v3 · Silver jewelry v1 · Sora 05 · Shadow Blonde) | Humanoit 프리셋 코드·절차적 레시피·에디터 프리뷰 — 참조 사진·캐릭터 데이터 제외 | 각 패키지 조항 확인 |

- 문서의 자기 고백: *"Publication is still pending the review described in LICENSES.md"* `[확인·1차·browser-and-mcp.md]`. → **«MIT 오픈소스니까 마음대로 판다»가 아니라 «코드만 MIT, 캐릭터·머리·옷·음성은 따로»다.**

## 4. 실행 구조 — Companion · 로컬 · MCP · 내보내기

### 4-1. Companion (필수)

- 데스크톱 **Chrome/Edge** 전용 · **첫 캐릭터부터 Companion 필수** · 소스는 `npm ci` → `npm run dev` → `localhost:5848/editor` `[확인·1차·README]`.
- 첫 설정 다운로드: 편집기 파일 **최대 약 440 MB**(packages.md: 필수 파일 **최대 약 464 MB**) + 설치기 + 빠진 도구 `[확인·1차·README]` / `[확인·1차·packages.md]`.
- 캐릭터 팩: Epic UE 5.9 리비전에 핀된 입력 **161개**(GitHub 직접 8 · Epic 의존 아카이브 91개) → **필수 파일 112개** + 스튜디오 헤어스타일 2종 `[확인·1차·packages.md]`.
- Companion: `127.0.0.1:5868` 바인딩 · origin 승인 · 1회성 챌린지 · *Remember this connection*을 켜야 재연결 `[확인·1차·companion.md]`.
- 선택 기능 `[확인·1차·companion.md]`: **천 시뮬레이션**(Apple silicon Metal NeDO + CPU 접촉 · Windows x64는 Warp CUDA 또는 CPU · 인텔 맥은 패턴 의류 불가) · **음성**(로컬 CPU · 별도 MetaHuman Speech 모델·Python 패키지) · **사진→3D 모발**(SAFE-Hair · 비상업 연구 전용) · **Nano Banana·Tripo**(온라인 · 유료 제공자 계정).
- 무엇이 어디서 도나: 편집·프로젝트 I/O·렌더·캐시 프리뷰는 브라우저, 천·머리·음성은 Companion `[확인·1차·companion.md]`.

### 4-2. MCP (에이전트 연동)

- Companion에 번들된 **로컬 stdio MCP 서버** · 탭이 만든 **5분짜리 페어링 코드** · 포트 **5867**(바쁘면 15867/25867) · 새 세션마다 **inspect-only**로 시작, control은 선택 `[확인·1차·browser-and-mcp.md]`.
- 도구 **5개뿐** `[확인·1차·src/automation/protocol.js]`: `humanoit_pair` · `humanoit_inspect` · `humanoit_open_panel`(Body|Hair|Clothing) · `humanoit_set_hair_color` · `humanoit_set_garment_color`.
- **없는 것**: 일반 스크립트 실행 · 셀렉터 · 스크린샷 · 파일 도구 · 제공자 접근. *"Procedural grooming and garment construction through MCP remain future work."* `[확인·1차·browser-and-mcp.md]`.
- **로컬 프로세스가 없는 클라우드 전용 클라이언트는 이 브리지에 닿지 못한다** `[확인·1차·browser-and-mcp.md]`.
- → 우리가 원하는 «손 포즈·액세서리 자동 교체»는 **현재 MCP 스키마 밖**이다 — 확장 필요 `[설계]`.

### 4-3. 내보내기·가져오기 — 우리가 쓸 수 있는 것

| 기능 | 확인값 | 태그 |
|---|---|---|
| 내보내기 6종 | `.humanoit` 편집 프로젝트 · **GLB(현재 포즈 + 보이는 의상)** · **GLB 애니메이션 리그(선택 클립)** · **OBJ** 표면 · CSV 측정값 · PNG 뷰포트 이미지 | `[확인·1차·README]` |
| **동영상(MP4) 내보내기** | **없음** — 별도 렌더러(Three.js·Blender) 또는 뷰포트 캡처 필요 | `[확인·1차·README]` |
| 리그 | `Pose → Rigging → Build rig` · **Portable · 4 weights**(표준 Three.js 재생용) · GLB motion 클립 선택·범위 · `Remove rig` | `[확인·1차·docs/editor.md]` |
| 천 시뮬레이션 | 살아있는 시뮬레이션은 편집기에만 남고, 내보낸 메시는 **구운 자세** | `[확인·1차·docs/editor.md]` |
| 애니메이션 가져오기 | Animation → Library **"Import GLB, FBX or bake"**(.glb,.fbx,.uhmotion) | `[확인·1차·src/app/motion.js]` |
| Voice-to-Face | 음성 업로드 → **MetaHuman Animator** 베이크(최대 64 MiB · 0.02초~10분) → GLB+오디오 zip 내보내기 · Companion 로컬 voice 서비스 + 별도 라이선스 음성 모델 필요 | `[확인·1차·src/app/voice-panel.js·docs/companion.md]` |
| 손 | `Hands → Shape → Hand identity`(Tapered almond 등 · Include finger pose) · `Hands → Pose` 프리셋 **Open·Fist·Pinch·Point·Hold·Fan** + 관절 점·비틀기 링 · `Hands → Measure`(비율·손톱 겹침 검사) · `Nails`(Raised fingernails·길이·폭·곡률) · `Hand surface`(Detailed skin) | `[확인·1차·docs/editor.md·src/extremities/controls.js]` |
| 손가락 뼈 | `thumb_ / index_ / middle_ / ring_ / pinky_` 접두 관절 | `[확인·1차·src/rig/body-fit.js]` |
| 액세서리 | `Clothing → Library → New accessory` — 부위 **Ankle + 손가락 5 + 발가락 5** · Band/Path · 두께·둥글기·선 두께·금속 색 · 좌/우/양쪽 · 스켈레톤 추종 · 접촉 그림자 · `.accessories.json`(`humanoit-accessories-1`, 최대 32 디자인, 128 KiB) | `[확인·1차·docs/packages.md·src/content/accessories.js·src/clothing/accessory-editor.js]` |
| 번들 액세서리 | `Silver jewelry v1` 4종 = **발목 2 + 발가락 2**(엄지발가락 4밴드 스택 · 둘째발가락 밴드) — **손가락 반지는 번들에 없음** | `[확인·1차·src/content/silver-jewelry.json]` |
| 액세서리 내보내기 | 리그 내보내기에서 액세서리를 함께 순회 → GLB에 포함됨(코드) | `[확인·1차·src/studio/rig-export.js]` |

## 5. 손 춤(手势舞) × Humanoit — 차별점은 «손가락이 깨지지 않는다»

- **포맷:** 手势舞는 2018년 抖音 '연도 10대 댄스' 1위였고 지금도 숏폼 댄스의 앞줄이다 — 상반신·손 중심의 짧은 동작을 세로 화면에 맞춘다 `[확인·2차·보도·광명일보 2026-06-17]`. 抖音 챌린지榜 2026-12-17 10:10(베이징)에 "新年将至手势舞" **2위**(863.9万 热度) · "耶手势舞教程" **26위** · "圣诞节手势舞来了" **35위** `[확인·2차·집계·okdata]`(비공식 집계 — 우리 성과 문구에 인용 금지).
- **일반 AI 영상의 약점:** Sora 공개 때부터 *"hands are … not always hands"* `[확인·2차·보도·The Verge 2024-02-16]`. 2026-06-18 가이드는 **움직이는 손이 모든 최전선 모델에서 깨진다**고 적는다 — *"hands during motion still break across every frontier model — Sora 2, Veo 3.1, Kling 3.0, Runway Gen-4.5, Hailuo, Pika, Seedance"*; 증상은 손가락 6개·융합·사라짐 `[확인·2차·가이드]`.
- **Humanoit의 자리 `[설계]`:** 손가락이 확산 모델의 픽셀이 아니라 **3D 리그 기하**다. `Hands identity`로 손 비율·손톱·피부를 고정하고, `Hands → Pose` 프리셋과 관절로 손가락을 직접 구동하고, 외부 클립을 리그에 얹는다 → **손가락이 6개로 늘거나 뭉개지는 실패가 원리적으로 안 난다**. 바뀌는 병목이 «손 모양»에서 **«손 춤 모션 데이터»**로 옮겨간다.
- **단, «손가락 안 깨짐»은 리깅·렌더 얘기다** — 어떤 손 춤을 추고, 어떤 비트에 맞추고, 무엇을 입히고, 어느 계정에 언제 올리느냐는 여전히 우리 몫이다 `[설계]`.

## 6. 실행안 A — 고정 3D 가상모델 × 비트 맞춤 손 춤 → 틱톡/도우인 숏폼 → 라이브 유입 `[설계]`

| 단계 | 무엇을 | 확인한 도구·조건 | 태그 |
|---|---|---|---|
| 1. 고정 캐릭터 | Petite/Neutral 프로젝트 → Face·Hair·Hands identity·Skin을 한 번 고정 → `.humanoit` 저장. «AI 가상모델 인형핏 의류»의 **고정 모델 1명** 원칙과 같은 자리 | Humanoit 에디터 · 프로젝트 저장 | `[확인·1차·docs/editor.md]` |
| 2. 손 춤 모션 | ⑴ `Hands → Pose` 프리셋 6종 + 관절 드래그로 수작업 ⑵ Blender에서 키프레임 → **FBX/GLB로 Import** ⑶ 모션캡처·MediaPipe 핸드 랜드마크→본 회전(외부 스크립트) — ⑶은 미확인 | Animation → Library "Import GLB, FBX or bake" | `[확인·1차]` / `[미확인]` |
| 3. 표정·립싱크 | 음성 파일 업로드 → **MetaHuman Animator** Voice-to-Face 베이크 → 얼굴 애니메이션 GLB+오디오 zip | Companion 로컬 voice 서비스 · 별도 라이선스 음성 모델 · 최대 64 MiB·0.02초~10분 | `[확인·1차·src/app/voice-panel.js]` |
| 4. 렌더 | **없는 것: MP4 출력** → Export GLB(리그·애니메이션·액세서리 포함) → Three.js(Portable · 4 weights) 또는 Blender 렌더 → 세로 9:16 1080×1920·30fps 합성([[R-code-motion-pipeline-20261123]] 규격) + 트렌딩 오디오 | Humanoit 내보내기 6종 · Three.js | `[확인·1차·README]` / `[설계]` |
| 5. 게시·라이브 | 틱톡·도우인 업로드 → 프로필·라이브 유입. **틱톡 라이브 자격·틱톡샵·도우인 계정 조건은 확인 안 함** | 플랫폼 정책 | `[미확인]` |

- **모션 소스 3갈래 `[설계]`:** ⑴ **수작업 키프레임** — 15초 안의 손 춤 한 곡을 손가락 관절로 찍는다(가장 확실, 가장 느림) ⑵ **Blender 키프레임/리깅 → FBX·GLB 임포트** — 리타게팅 품질 `[미확인]` ⑶ **핸드 트래킹→본 데이터** — MediaPipe Tasks Vision은 이미 의존성(`0.10.35`)이지만 문서가 말하는 랜드마크는 얼굴·포즈용이고, 손 랜드마크→Humanoit 손가락 본 리타게팅 경로는 없다 `[확인·1차·packages.md]` / `[미확인]`.
- **«비트 맞춤»:** 오디오는 별도로 고른다(틱톡·도우인 트렌딩 사운드 라이선스 확인). 영상 길이·컷은 세로 15초 기준(우리 코드 모션 규격), Humanoit 기본 출력이 16:9이므로 **카메라 구도는 손 클로즈업으로 고정**해야 한다 `[설계]`.
- **라이브 유입:** 숏폼 1편당 «손»을 크게 보여주고 프로필·라이브·링크로 보낸다. 틱톡 라이브 조건(팔로워·연령·지역)과 커머스 자격은 `[미확인]` — **계정 생성·게시·라이브는 H1(유진 님 승인 뒤)**.

## 7. 실행안 B — 손 클로즈업 × 반지·네일 교체 퍼널 (커머스) `[설계]`

- **왜 손인가:** 손 춤은 화면 정면에 **손이 크게 클로즈업**되는 포맷이다 — 얼굴·의상보다 손가락 액세서리 노출이 크다 `[확인·2차·보도·광명일보]`.
- **반지 교체:** `Clothing → Library → New accessory` → Placement **손가락 5개 중 선택**(thumb·index·middle·ring·pinky) · Side · Band/Path로 밴드·모티프 · 금속 색·굵기·둥글기 → `Save to library`/`.accessories.json` → 착용 → GLB 내보내기에 포함. 컬렉션은 **최대 32 디자인·128 KiB** — 드랍 하나를 한 팩으로 `[확인·1차·docs/packages.md·src/content/accessories.js]`. **번들 `Silver jewelry v1`에는 손가락 반지가 없다** — 우리가 만든다 `[확인·1차·src/content/silver-jewelry.json]`.
- **네일:** Humanoit의 손톱은 **내장 지오메트리 파라미터**(Raised fingernails · 길이·폭·곡률·광택·색 등)와 폴리시(손 단위) `[확인·1차·controls.js·parts.js]`. **«프레스온 네일팁·참» 같은 별도 메시 부품 슬롯은 없다** → Blender/Three.js에서 손가락 끝 뼈에 소켓으로 붙이는 경로 `[미확인]`. 고딕·오지·글래스 네일 무드는 **손톱 길이·곡률·광택·컬러 파라미터**로 먼저 재현하고, 별도 파츠는 다음 단계 `[설계]`.
- **상품 연결:** [[M-opaline-editorial-commerce]]의 **바이럴 미끼 3만~4.9만**(선전 수베이 925 실버 랩루비·큐빅 링 등) · 중국 지르코니아 반지 소싱과 「손 춤 1곡 = 반지 1종」 교체 영상으로 연결 `[설계]`. 국내 **틱톡샵·링크 전환·협찬** 조건, 반지 소재·도금 표시(알레르기·니켈 등), 네일팁 위생·표시 규정, 3D 반지와 실물 SKU 사이즈 대응은 전부 `[미확인]`.
- **정직한 한계:** 3D 반지는 «보여주는» 목적이지 실착 핏·사이즈 검증이 아니다. 실제 판매는 **실물 샘플·검품**이 먼저다([[R-ai-model-apparel-import-20261204]] §4의 검품 원칙과 같다).

## 8. 실행안 C — 의류 패턴 3D 피팅 B2B 제작 툴 `[설계]`

- **Humanoit 기능 `[확인·1차·README·docs/editor.md]`:** 2D 패턴 → 패널 봉제 → 천 드레이프 시뮬레이션, 체형 비율을 바꾸고 같은 화면에서 핏 재확인, 의류 프리셋 32종 + After Hours 룩 6종. 천 시뮬레이션은 선택 설치(NeDO · Apple silicon Metal / Windows CUDA·CPU).
- **우리 자리:** [[R-ai-model-apparel-import-20261204]]의 AI 착장 전 **샘플링 전 3D 핏 검증** · [[R-3d-showroom-benchmarks-20261122]]·[[R-3d-configurator-architecture-20261123]]의 3D 쇼룸·컨피규레이터에 «패턴 피팅 클립·패턴 시트» 납품 후보. 1호 B2B 릴스에 «만드는 과정» 5종([[M-b2b-reels]] 인바운드 소셜 영업)으로도 쓸 수 있다 `[설계]`.
- **막는 것:** 캐릭터 팩이 Epic 라이선스 · 천 솔버 GPL/Apache · **MP4 출력 없음** · 우리 환경 실측 0건 → B2B 납품용으로 쓰려면 **권리 검토·렌더 파이프라인·실측**이 먼저다 `[확인·1차·LICENSES.md]` / `[미확인]`.

## 9. Hugging Face 연동 — 두 갈래로만 현실적 `[설계]`

| 갈래 | 무엇을 HF에 | 현실성 | 태그 |
|---|---|---|---|
| **제작·자동화 파이프라인** | HF 모델을 **로컬**로 받아 붙인다 — 음성 TTS(대사·나레이션) · 핸드 트래킹/모션 추출 · 리라이팅/업스케일 · 배경 제거 | 가능성 있음 — 모델별 라이선스·상업 이용 확인 필요 | `[설계]` / `[미확인]` |
| **온라인 배포 — 편집기 통째로(HF Space)** | Humanoit 에디터 + Companion | **비현실적** — Companion(로컬 `127.0.0.1:5868`) · 데스크톱 Chrome/Edge · Epic 라이선스 팩 440 MB+ · 네이티브 솔버 필요 → 정적 호스팅에 못 올림 | `[확인·1차·README·companion.md]` |
| **온라인 배포 — 경량 뷰어** | **GLB 기반 Three.js 반지·네일 피팅 뷰어**만 HF Space·웹 쇼룸에 | 현실적 — GLB 내보내기 + Three.js 재생(Portable · 4 weights) 가능 | `[설계]` |

- **우리 구현 순서 `[설계]`:** ⑴ Humanoit에서 반지·네일 교체 GLB 세트를 뽑는다 ⑵ Three.js(Template 참고: [[R-3d-configurator-architecture-20261123]]·three r187 핀)로 «반지·네일 피팅 뷰어» 한 장을 만든다 ⑶ 그 정적 빌드를 HF Space 또는 우리 쇼룸에 띄운다 — **편집기는 로컬, 보여주는 것은 웹** 분리.
- **HF 관련 확인된 사실:** 저장소 문서는 SAFE-Hair 가중치를 `huggingface.co/WANGAndyYucheng/SAFE-Hair`, 얼굴 파서를 `huggingface.co/jonathandinu/face-parsing`으로 링크하며 **추가 조항**이 있다고 적는다 `[확인·1차·companion.md]`. → SAFE-Hair는 **비상업 연구 전용**이라 상업 파이프라인에 쓰지 않는다.
- **`[미확인]`:** HF 무료 Space 하드웨어·저장소·정적 빌드 크기 제한 · 손 트래킹/모션 추출에 쓸 모델 선정과 라이선스 · TTS 음성 라이선스(상업 허용 여부) · 국내·중국에서 HF 접근성.

## 10. Three.js 배경 · 경량 WebGL2 최적화 레퍼런스 — Interastra (결합 후보)

- 유진 님이 공유한 **`github.com/vincentvito/interastra`** — MIT · TypeScript · 2026-12-14 생성 · 마지막 푸시 2026-12-16 · ★4 · 포크 2 · 홈페이지 `interastra.online` · *"A real-time space simulator, an open world format and tools to build your own planetary systems."* `[확인·1차·GitHub API]`. 유진 님 전달의 «26MB WebGL2 30FPS · `interastra-creator` 구조» 는 이번에 원문·배포 페이지(`interastra.online/play/` — 열람 실패) 확인 못 함 `[미확인]`.
- **결합 후보:** Humanoit 반지·네일 피팅 뷰어(GLB)와 3D 웹 쇼룸의 **Three.js 배경·경량 WebGL2 최적화 레퍼런스**로만 걸어 둔다(구현·채택 0건) `[설계]`.

## 11. 미확인 · 다음 확인

- **실제 로컬 구동** — 우리 장비에서 `npm ci`·`npm run dev`·Companion 설치·Epic 라이선스 팩 다운로드가 되는지, 다운로드 시간·디스크 `[미확인]`(설치·실행은 G1 · 회사컴 금지).
- **MediaPipe 핸드 트래킹 → Humanoit 손가락 본 리타게팅** 가능성·지연·정확도 `[미확인]`.
- **FBX/GLB 손 춤 클립 import·리타게팅 품질** — 손가락 빠른 동작에서 관절 한계·클리핑 `[미확인]`.
- **손가락 본 구조**(본 수·회전 한계)와 **반지·네일 파츠 메시 소켓 부착** 난이도 `[미확인]`.
- **렌더 경로** — GLB → Three.js headless/Blender 렌더의 해상도·프레임·시간·비용 `[미확인]`.
- **Voice-to-Face** — MetaHuman Speech 모델 라이선스 확보 경로·립싱크 품질 `[미확인]`.
- **틱톡·도우인 라이브 자격 / 틱톡샵(한국) / AI 라벨·수익화 조건** `[미확인]`.
- **라이선스 조합** — Epic 팩·Momentum·SAFE-Hair·Stocking·After Hours textile·NeDO(GPL)을 상업 영상·B2B 납품에 쓰는 범위(법률 검토 필요) `[미확인]`.
- **HF Space 사양·모델 라이선스·상업 이용** `[미확인]`.
- **Interastra** «26MB·WebGL2·30FPS·`interastra-creator`» 세부 `[미확인]`.
- **MCP 확장** — 액세서리·손 포즈 자동화는 현재 5개 도구 밖 `[확인·1차·protocol.js]` / `[미확인]`.

## 12. 연결

- **모듈:** [[M-b2b-reels]] · [[M-opaline-editorial-commerce]] · [[M-3d-minitool]] · [[M-agent-loop-graph]](G1·H1)
- **기존 트랙:** [[R-3d-showroom-benchmarks-20261122]] · [[R-3d-configurator-architecture-20261123]] · [[R-ai-model-apparel-import-20261204]] · [[R-opaline-sourcing-20261206]] · [[R-ugc-geo-arbitrage-20261210]] · [[R-lowcost-ai-video-pipeline-20261216]] · [[R-cinetic-v3-motion-skill-20261217]] · [[R-code-motion-pipeline-20261123]]
- **원문:** [[2026-12-17-humanoit-tiktok]] (`promoted`)
- **공식·1차 출처:** `https://github.com/azakhary/humanoit` — README.md · LICENSES.md · LICENSE · docs/{editor,companion,packages,browser-and-mcp,usage}.md · mcp/SKILL.md · src/automation/protocol.js · src/extremities/controls.js · src/content/{accessories.js,silver-jewelry.json} · src/app/{motion.js,voice-panel.js} · src/studio/rig-export.js · package.json (2026-12-17 11:5x KST 확인) · X 게시물 2133222828396724334 · GitHub API `vincentvito/interastra`
