---
type: raw
status: promoted
promoted_to: R-local-ai-stack
promoted_at: 2026-12-18
topic: raycast-agents
source: https://x.com/raycast/status/2133579155639849332 (X `@raycast` · 2026-12-17 15:04:45 UTC = 2026-12-18 00:04 KST · 좋아요 1,869 · 리포스트 107 · 답글 183 · 조회 352,889 · 124초 영상) · https://raycast.com/agents (FAQ·기능·플랜 · 2026-12-18 09:0x KST 열람) · 유진 님 2026-12-18 07:17 KST «오 우리orca 사용중인데»
promote_to: R-local-ai-stack
module: local-ai
created: 2026-12-18
tags: [raw, raycast, agent-app, mac, byos, claude-code, codex, ios, testflight, mcp, 20261218]
---

# 2026-12-18 — `Raycast Agents` «Claude Code + Codex를 한 앱에» — bridge 반영 요청 (유진 님 «오 우리orca 사용중인데»)

## 원문 (그대로)

- X `@raycast` · **2026-12-17 15:04:45 UTC = 12-18 00:04 KST**:
  > Introducing Raycast Agents
  > A new app, for a new era.
  > Download today for free 👉 https://t.co/cqzjwNDgkl
  - 지표: 좋아요 **1,869** · 리포스트 **107** · 답글 **183** · 조회 **352,889** · 124초 영상 `[확인·X API]`.
- 유진 님은 링크를 보내며 **«오 우리orca 사용중인데»** 라고 했다 — 우리가 이미 쓰는 Orca([[M-agent-loop-graph]] 계열 하네스)와의 비교가 요청의 핵심이다.

## 확인한 사실 (공식 페이지 · 같은 날)

- **정체:** Raycast의 **맥 앱**(Launcher와 별개) — 개인 작업·팀 협업용 에이전트 앱. *\"It runs on your Claude or ChatGPT subscription\"* `[확인·1차·공식]`.
- **무료/유료:** **혼자 쓰면 무료** · 팀 기능은 **early access이며 나중에 유료 플랜** · 클라우드 환경 등 일부 기능 **추가 과금 예정** · 기존 Raycast Pro 사용자는 Launcher AI 기능 유지 + **Agents 무료 추가** `[확인·1차·공식·FAQ]`.
- **모델:** **Claude·ChatGPT만** — 구독 또는 **API 키**(회사 게이트웨이 URL 지정 가능). **Gemini·Cursor 미지원**(\"Not yet\") `[확인·1차·공식]`.
- **기능:** worktree 병렬 실행 · 변경 검토·머지 · **Auto-Fix**(실패 체크·리뷰 코멘트) · 코드 리뷰 에이전트 · 터미널 · **브라우저·컴퓨터 유즈** · **자동화**(반복 작업) · **오케스트레이션**(한 에이전트가 나눠 지휘) · **MCP 커넥터** · 공유 프로젝트(early access) `[확인·1차·공식]`.
- **폰·OS:** **iOS는 TestFlight 베타**(진행 확인·답장) · **Windows는 내부 개발 중·곧 출시** · **Linux 없음** · 클라우드는 **«coming soon»** `[확인·1차·공식]`.
- **데이터:** 스레드는 **맥에 저장**, 프롬프트는 **프로바이더·게이트웨이로 직행**(그쪽 약관이 학습·보존 적용, zero data retention 가능). **Auto 모드·공유 프로젝트는 Raycast 서버 사용** `[확인·1차·공식]`.
- **도입:** 첫 실행 때 Raycast AI·Claude Code·Codex의 **최근 대화·프로젝트·스레드 이관** 지원 · 대기업용 **SAML SSO·SCIM** `[확인·1차·공식]`.

## 냉정 메모

- **«Mac 전용»은 지금 사실이지만 영구가 아니다** — Windows 앱이 내부 개발 중이라고 페이지가 적는다. 앞선 답변의 «윈도우 업무 PC에선 안 돈다»는 **현재 시점 한정**으로 읽어야 한다.
- **무료의 경계** — 팀·클라우드는 유료 예정. **BYOS라 Claude/ChatGPT 구독이 없으면 못 쓴다**(API 키면 과금 = 우리 H4).
- **«브라우저·컴퓨터 유즈»는 우리 H1과 충돌할 수 있다** — 게시·발송·결제를 자동화에 맡기지 않는다는 우리 규칙([[M-agent-loop-graph]] H1)을 **도구가 우회하지 않게** 설정에서 막아야 한다.
- **플랜 카드의 Free $0·Pro $10·Teams $12** 는 페이지 목업에 보이는 값이다 — FAQ의 확정 문구는 **«혼자 쓰면 무료, 팀은 유료 예정»** 이다. **가격으로 인용하지 않는다** `[확인·1차·페이지]`/`[해석]`.

## 판정 메모 (2026-12-18 09:2x · 유진 님 지시 «오늘 링크들 사업에 적용해» · 같은 세션 반영)

- **판정: 승격(§ 추가)** → [[R-local-ai-stack]] **§52**. **새 노트 신설 없음**(스택 노트의 하네스 § 계열). **새 모듈·가격·티어·게이트 0건** · 설치·계정·결제 **0건** · **0원** `[설계]`.
- **3조건:** ⑴ 실행 가치 — 우리 **Orca 대체가 아니라 «맥 서브 작업대 + 폰 확인»** 자리 ⑵ 근거 — 공식 페이지 FAQ 직접 열람 ⑶ 중복 아님 — [[R-local-ai-stack]]은 **모델·엔진 릴리스**, 이 건은 **에이전트 앱(하네스) 계층**이다.
- **연결:** [[00-raw-inbox]] · [[R-local-ai-stack]] §52 · [[M-agent-loop-graph]] · [[R-herdr-agent-runtime-20261206]]
