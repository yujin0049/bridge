---
type: raw
status: promoted
promoted_to: R-lowcost-ai-video-pipeline-20261216
promoted_at: 2026-12-16
topic: lowcost-ai-video-pipeline
source: https://x.com/asyours_/status/2133064504565236175 (카뮈 @asyours_ 2026-12-16 13:59 KST + 같은 글 답글 @DDDSS95 · @travelman777) · Higgsfield pricing.md (Last updated 2026-12-16) https://higgsfield.ai/pricing.md · Wan 3.0 API 단가 (Alibaba Cloud Model Studio International 2026-12-13~15 · OpenGen·GenSpend·cheapergen 2026-12-15~16) · HappyWan (Pollo API · LeafReel 2026-12-08) · 업스케일러 비교 (FramesField 2026-12-15 · SceneHut 2026-12-13 · eurokommerz 2026-11-02)
promote_to: R-lowcost-ai-video-pipeline-20261216
module: reels
created: 2026-12-16
tags: [raw, ai-video, wan, higgsfield, happiwan, blender, previz, mcp, upscaling, 20261216]
---

# 2026-12-16 — 저비용 AI 영상 파이프라인 «Blender 프리비즈 → Wan 480p → 업스케일·AE» (유진 님 공유 · «사업에 넣어»)

## 원문 취지 (정제 전 · 요약)

- 유진 님이 **2026-12-16 15:23 KST** X 게시물 `https://x.com/asyours_/status/2133064504565236175`을 보내고 **«사업에 넣어»** 라고 지시했다.
- **원 질문**(카뮈 `@asyours_`, 13:59 KST · 조회수 **1,634** 캡처 시점): *"AI영상 만드는 형님들 대부분 힉스필드 사용 하시나요? 30초 정도 되는 영상 만들려면 크레딧 꽤 소모되던데,, 갓성비 방법 있는지 궁금합니다"* `[확인·커뮤니티·X]`.
- **본인 후속 글**(같은 날 수집): *"고수 형님들 답 찾았습니다. 코덱스나 클로드로 MCP 연결 후 초안 뽑고 Wan으로 480p 뽑은 뒤에 업스케일링 후 보정 맞죠..? ㅋㅋㅋㅋㅋㅋ"* `[확인·커뮤니티·X]`.
- **답글:** 동동이 `@DDDSS95` — *"그 사이에 클로드+블렌더로 영상 구도잡고 초안 만들어보셔유"* · 장군파파 `@travelman777` — *"해피완은 걍 720p부터 뽑아도됩니다 워낙 싸서!"* · 오뎅sla `@3_TSLA` — *"저 방금햇는데 만족함"* `[확인·커뮤니티·X]`.

## 팩트체크 (같은 날 · 공식 가격표·문서 직접 열람)

- **Wan 3.0 공식 단가(Alibaba Cloud Model Studio International, 2026-12-13~15 확인):** **480p $0.05/s · 720p $0.10/s · 1080p $0.20/s** → 30초 1패스 **$1.50 / $3.00 / $6.00** `[확인·1차·공식]`. 리셀러 480p는 **$0.0295~$0.05/s**(CheaperGen $0.0295 · Pika $0.0325 · Higgsfield API $0.0375 · Atlas $0.04 · WaveSpeed·Sume $0.045) `[확인·2차·집계]`.
- **Higgsfield 크레딧(공식 pricing.md 2026-12-16):** Starter 270크레딧/$19월 · Plus 1,200크레딧/$47 첫 달 후 $59월(연간 $30월) · Ultra 3,000/$79 후 $129월(연간 $45월). 이월 없음 `[확인·1차·공식]`. 30초 1패스 — Wan 3.0 약 **45크레딧**($1.76 Plus 연간) · Kling 3.0 720p **42크레딧**($1.65) · MAGI-2 1080p **75크레딧**($1.88) · Seedance 2.5 **210크레딧**($8.22) · Veo 3.1 **300크레딧**($11.75) `[확인·2차·집계]`. → **«크레딧 과다»는 6컷×재시도 3패스 + 비싼 모델에서 발생**(모델 선택이 해상도보다 5~7배 크다) `[확인·2차·집계]`. MCP·CLI 등 자동화 경로는 무료·무제한에서 제외되고 **항상 크레딧 차감** `[확인·2차·공식안내]`.
- **업스케일:** FlashVSR(Apache-2.0) fal **$0.0005/MP** · SeedVR2(Apache-2.0) **$0.001/MP** · 로컬 ComfyUI 소프트웨어 $0 → 30초 1080p@30fps(1,866MP) **$0.93 / $1.87 / $0** `[확인·2차·비교]`. SeedVR2 제조사 경고: 720p AIGC 과도 생성·480p 과샤프닝 `[확인·2차·공식문서]`. Topaz Personal **$299/년**·Pro **$699/년**, 데스크톱 Personal은 제한적 상업용(연매출 $1M 미만) `[확인·2차·비교]`. 업스케일은 **24fps에서 먼저**, 프레임 보간은 마지막 `[확인·2차·비교]`.
- **«해피완 720p 직행»:** HappyWan(해피완)은 알리바바가 HappyHorse+Wan을 통합한 모델(4~45초 · 480p/720p/1080p · 네이티브 오디오) `[확인·2차·집계]`. Pollo API 720p **$0.108/s**(30초 $3.24) ↔ 제3자 크레딧 사이트 LeafReel 720p 5초 **234크레딧 ≈ $2.01**(초당 약 $0.40) `[확인·2차·집계]` → **엔드포인트별 초당 달러로 비교해야** 사실 여부가 갈린다 `[설계]`.
- **Blender MCP:** `GTKottman/Blender-Cam`(Claude Code 등 MCP 클라이언트 → Blender 애드온 · 카메라 구도·무브·경로·셰이크·프리뷰 렌더 · Blender 4.2 LTS~5.x) `[확인·2차·저장소]` · 공식 Blender MCP(`execute_blender_code`) 프리비즈 사례 2건(8카메라 30초 타임라인 등) `[확인·2차·사례]`.
- **냉정 판정:** 3단 파이프라인은 **단가·구조상 성립**(30초 3패스 기준 파이프라인 **$3.59~$5.43** vs Higgsfield Seedance 2.5 **$24.66~$44.34**·Veo 3.1 **$35.25~$63.33**) `[설계]`/`[확인·2차·집계]`. 단 **업스케일은 없는 디테일을 재생성**하므로 제품 라벨·로고·한글 자막·얼굴 검수 필수 — 글자·숫자·로고는 **AE·코드 모션 레이어**로 `[설계]`. 480p Wan 3.0 품질·프레임레이트는 **우리 실측 0건** `[미측정]`.

## 판정 메모 (2026-12-16 · 유진 님 «사업에 넣어»로 같은 세션 승격)

- **판정: 승격** → [[R-lowcost-ai-video-pipeline-20261216]] 신설. **제작 워크플로 표준(`[설계]`)** · 새 모듈·가격·티어·게이트 0건 · 설치·결제·계정·게시 0건 · **0원**.
- **3조건:** ⑴ 실행 가치 — [[M-b2b-reels]] 「저비용 AI 영상 파이프라인」 절 · 1호 릴스 대행·OPALINE 릴스 퍼널·CrazyGames 트레일러·강남 클리닉 릴스에 붙는다 ⑵ 근거 — 공식 가격표·문서 1차 확인 + 반론(Higgsfield 크레딧 구조·HappyWan 엔드포인트 편차·SeedVR2 과샤프닝 경고) ⑶ 중복 아님 — 기존 노트는 영상 모델 단가·큐([[R-code-motion-pipeline-20261123]] §12)만 있고 «프리비즈→저해상도→업스케일» 3단 워크플로는 없다.
- **연결:** [[00-raw-inbox]] · [[M-b2b-reels]] · [[R-lowcost-ai-video-pipeline-20261216]]
