---
type: raw
status: promoted
promoted_to: R-crazygames-html5-sdk-20261216
promoted_at: 2026-12-18
topic: roblox-claude-one-person
source: https://x.com/ashdev__/status/2133490900412035406 (X `@ashdev__` · 2026-12-17 09:14:03 UTC = 18:14 KST · 좋아요 338 · 리포스트 10 · 답글 10 · 조회 35,355 · 바이오 *\"I help you make your first $1000 from Roblox\"* 강의 링크) · 1차 대조: Roblox Creator Hub 공식 DevEx 문서·DevEx Terms · create.roblox.com/docs/studio/mcp (Studio MCP) · about.roblox.com 뉴스룸(2026-04-15 · 2026-11-13) · github.com/Roblox/roblox-studio-agent-plugin — 2026-12-18 09:0x~09:3x KST 열람 · 유진 님 2026-12-18 08:21 KST 수신
promote_to: R-crazygames-html5-sdk-20261216
module: 3d
created: 2026-12-18
tags: [raw, roblox, claude, mcp, game-pass, devex, one-person, side-income, blender, 20261218]
---

# 2026-12-18 — `Claude + Roblox Studio` «작은 게임 1개 + 업그레이드 1개 = $4,500» — bridge 반영 요청 (유진 님 수신 링크)

## 원문 (그대로)

- X `@ashdev__` · **2026-12-17 09:14:03 UTC = 18:14 KST**:
  > call me f*cking annoying but i will keep repeating this
  > Claude + Roblox is going to create a bunch of one-person businesses this year.
  > 1. open Roblox Studio
  > 2. connect Claude
  > 3. build ONE small game
  > 4. sell ONE upgrade
  > my game earned ~$4,500.
  > thank me later.
  - 지표: 좋아요 **338** · 리포스트 **10** · 답글 **10** · 조회 **35,355** `[확인·X API]`.
  - **작성자 바이오: *\"I help you make your first $1000 from Roblox\"* + 강의·커뮤니티 링크** → **강의 판매 계정의 홍보 글**이라는 점을 감안해야 한다 `[확인·X API]`.

## 확인한 사실 (공식 문서 · 같은 날)

- **«Claude 연결»은 실제로 있다** `[확인·1차·공식]`: Roblox Studio에 **MCP 서버가 내장**되어 있고, 공식 플러그인 `Roblox/roblox-studio-agent-plugin`(생성 2026-10-07)이 **Claude Code·Claude 데스크톱(Cowork)·ChatGPT 데스크톱·Codex CLI**를 연결한다. Quick connect 목록에 Cursor·Gemini CLI·VS Code·Antigravity도 있다.
- **연결되는 범위** `[확인·1차·공식]`: Studio가 열린 **로컬 세션**에서 데이터 모델 탐색·스크립트 작성·Luau 실행·플레이 테스트까지. **웹·모바일 Claude는 연결 불가**(MCP 서버가 내 PC에서 돈다).
- **Roblox가 직접 쓰는 수치** `[확인·1차·공식·자사 발표]`: 상위 1,000 크리에이터 중 **44%** 가 Roblox Assistant 또는 MCP 기반 외부 AI 도구를 사용(2026-03-06~04-07 집계) · **6월 30일 이후** 상위 크리에이터의 AI 도구 사용 시간 **3배** · MCP 서버 **일일 활성 사용자 약 5배**.
- **출금(DevEx)** `[확인·1차·공식]`: 최소 **30,000 Earned Robux** · 2026-12-18 기준 표준 환율 **$0.0038/Robux**(30,000 → **$114**, 2025-09-05 이전 적립분은 **$0.0035** → **$105**) · **미국 18세 이상 인증 결제 $0.0054**(2026-06-08 시행) · **달력 월 1회** 신청 · **게임은 공개 상태 유지**(비공개면 거절) · 만 13세 이상 · 인증 이메일 · **W-9/W-8** 세무서류.
- **수수료** `[확인·1차·공식]`: 게임패스·개발자 제품·프라이빗 서버·Robux 구독·유료 입장은 **크리에이터 70% / Roblox 30%**(«Marketplace Fee»). 아바타 아이템은 별도(마켓 30%·게임 내 30%+게임 소유자 40%).
- **$4,500의 역산** `[확인·계산]`: $4,500 ÷ $0.0038 ≈ **1,184,000 Earned Robux** → 70% 배분 전 **플레이어 지출 약 169만 Robux** → Robux 구매 단가(400 → $4.99 등)로 **약 $1.7만~2.1만** 규모. **«작은 게임» 하나로 나오는 숫자라면 상위권**이다.

## 냉정 메모

- **$4,500은 자기 신고·미검증** `[미확인]` — 스크린샷·게임명·기간이 없다. **강의 판매 계정**이라는 이해관계도 있다.
- **«아무 게임이나 올리면 팔린다»는 반대 근거가 공식 문서에 있다** `[확인·1차·공식]`: Roblox 수익화 문서는 *\"you are not guaranteed to be able to effectively monetize your game\"* 이라고 직접 적고, 유저가 싫어하는 과금 설계는 **다운보트**된다고 경고한다. 디스커버리(추천 노출)는 **체류·동시접속·업데이트 주기**로 결정되는 구조라 **첫 주에 아무도 안 들어오면 끝**이다 `[설계]`.
- **우리 강점·약점** `[설계]`: 강점 = Blender 3D 에셋·미술(썸네일·UI 톤) · 약점 = **게임 기획·리텐션·라이브옵스 경험 0** · Roblox는 **13세 이상 아동·청소년 중심**이라 톤·과금·개인정보 규칙이 다르다.
- **세무·계정** `[미확인]`: 해외 소득(미국 달러) 처리 · DevEx W-8 · Roblox 계정은 **1인 1계정 원칙**(다중 계정 어뷰징 금지) — 계정 생성은 H1.

## 판정 메모 (2026-12-18 09:2x · 유진 님 지시 · 같은 세션 반영)

- **판정: 승격(§ 추가)** → [[R-crazygames-html5-sdk-20261216]] **§9 «형제 트랙 — Roblox»**. **새 노트 신설 없음**(게임 부업 노트의 두 번째 출구). **새 모듈·가격·티어·게이트 0건** · 계정·게시·결제 **0건** · **0원** `[설계]`.
- **3조건:** ⑴ 실행 가치 — 우리 Blender 에셋이 **게임패스 1개**와 붙는 가장 짧은 경로 ⑵ 근거 — Roblox 공식 MCP·DevEx·수수료 문서 직접 열람 ⑶ 중복 아님 — [[R-crazygames-html5-sdk-20261216]]는 **웹게임 포털**, 이 건은 **3D 플랫폼 + 에이전트 제작**이다.
- **연결:** [[00-raw-inbox]] · [[R-crazygames-html5-sdk-20261216]] §9 · [[M-3d-minitool]] · [[M-b2b-reels]](트레일러)
