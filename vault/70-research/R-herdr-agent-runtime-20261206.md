---
type: research
status: active
module: M-agent-loop-graph
tags: [research, herdr, agent-runtime, terminal-multiplexer, workspace, worktree, mobile, macos, operating-model, gate]
source: herdr.dev (2026-12-06) · herdrdev/herdr·herdr-app·herdr-core README·CHANGELOG·GitHub API(2026-12-06) · App Store id6828898364 · Y Combinator F26 프로필 · herdr.dev/blog (2026-08-06) · flaviocopes.com/herdr (2026-11-10 갱신) · 유진 님 공유 스레드 글 2026-12-06 10:56
created: 2026-12-06
---

# R-herdr-agent-runtime-20261206 — Herdr: 「무인 카지노」가 아니라 «터미널을 쥔 백그라운드 런타임»

## 한 줄

**Herdr는 실재하고, 우리가 가져올 것은 세 가지다 — Space 분리 · Worktree 격리 · 상태(working/blocked/done)만 보고 결재.** 단 ⑴ **앱과 TUI는 서로 다른 세상**이고(에이전트 공유 안 됨) ⑵ 앱 0.1.20·TUI 0.9.5로 **둘 다 1.0 미만**이며 ⑶ **재부팅·잠자기에서 프로세스는 살아남지 않는다**(레이아웃만 복원). 홍보 글의 **「스크립트 한 줄 → worktree 5~10개 자동」은 없다.** 24시간 무인은 소프트웨어 기능이 아니라 **상시 켜진 머신**의 문제다.

## 0. 계기 — 2026-12-06 10:56, 유진 님이 보낸 글

유진 님이 공유한 글은 **Herdr를 “24시간 무인 카지노”로 파는 마케팅 카피**였다. 4개 주장:

1. **사업장 분리(Workspace)** — 프로젝트마다 구역을 가르고, 구역 안에 Builder(코딩)·Reviewer(감시)·서버 담당을 Pane으로 앉힌다.
2. **Agent State** — 사이드바에서 working / blocked / done을 색으로 보고, 결재 필요한 놈만 처리한다.
3. **Persistence & Mobile** — 창을 닫아도 `herdr-core`가 목줄을 쥐고, 폰 앱으로 원격 결재.
4. **Worktree & Automation** — 스크립트 한 줄로 독립 작업장 5~10개를 쪼개 동시 투입, 에이전트끼리 하청·재하청.

유진 님 지시는 **`"적용시켜"`**(10:57) + **TOP 3 실전 세팅 추가**(11:0x) — ⑴ Space 4개·Pane 3역할 ⑵ Worktree 병렬·충돌 방지·Builder→Reviewer 교차 검수 ⑶ `herdr-core` 데몬·모바일 blocked 결재·상위 모델 게이트. 이 노트가 그 정본이다.

## 1. 실체 — 공식 저장소 3개 (2026-12-06 조회)

| 저장소 | 정체 | 언어 | ★ | 라이선스 | 생성 | 최신 |
|---|---|---:|---:|---|---|---|
| [`herdrdev/herdr`](https://github.com/herdrdev/herdr) | **Herdr TUI**(원조, 터미널 앱) | Rust | **54,352** | Apache-2.0 | 2026-03-27 | **v0.9.5** (2026-10-14) |
| [`herdrdev/herdr-app`](https://github.com/herdrdev/herdr-app) | **Herdr 데스크톱 앱**(GPUI) | Rust | 3,926 | Apache-2.0 | 2026-10-16 | **0.1.20** (2026-12-03) |
| [`herdrdev/herdr-core`](https://github.com/herdrdev/herdr-core) | **백그라운드 런타임 `hc`** | C·Rust·Shell | 1,094 | Apache-2.0 | 2026-10-16 | 앱에 포함 / 단독 설치 |

- **제작자:** **Can Celik**(Ankara, 튀르키예) — Herdr, Inc. 창업자·CEO, **YC Fall 2026**, 팀 규모 1(2026-12 YC 프로필). 이전 Mirantis AI 엔지니어. 2026-04 창업, 2026-08-06 블로그에서 **AGPL → Apache-2.0 전환**과 YC 합류를 공지.
- **성장 곡선:** 2026-08 블로그 시점 **4개월 25,000★·340,000 다운로드·플러그인 500개** → 2026-12-06 **54,352★**. 커뮤니티 플러그인 생태계가 별도로 크다(`herdr-reviewr` 1,049★ · `shepherdr` 1,200★ · `herdr-board`·`herdr-nvim`·`herdr-browser` 등).
- **제품 이력:** TUI(2026-03) → **데스크톱 앱 + herdr-core 발표 2026-10-29** → **모바일 앱 2026-11-09**(iPhone/iPad/Android, 무료).
- **가격:** 앱·코어·TUI 전부 **무료·오픈소스**. 계정 없음, 텔레메트리 없음(모바일 앱 스토어 표기: *Data Not Collected*).
- **주의:** TUI와 앱은 **에이전트를 공유하지 않는다.** TUI는 자체 서버, 앱은 herdr-core. “Herdr를 깔았다”가 어느 쪽인지에 따라 폰·워크트리·설정 경로가 전부 달라진다.

## 2. 설치 — 맥북에서 무엇을 쓰나

| 목적 | 설치 대상 | 명령·경로 |
|---|---|---|
| **앱 + 코어 + 폰** (권장) | Herdr 데스크톱 앱 | `curl -fsSL https://releases.herdr.dev/app/install.sh \| sh` (또는 `.dmg` 드래그) — **macOS Apple silicon 전용** |
| **원격 머신에 코어만** | `herdr-core` | `curl -fsSL https://releases.herdr.dev/core/install.sh \| sh` — Linux/macOS x86_64·arm64, Win x86_64 |
| **터미널만 (TUI)** | Herdr TUI | `brew install herdr` (homebrew-core v0.9.5) 또는 `curl -fsSL https://herdr.dev/install.sh \| sh` — **macOS x86_64 바이너리도 있음** |
| **폰** | Herdr 앱 | App Store `id6828898364` / Google Play — **무료**, **iOS 26.0+**, iPad 지원, **영어만** |

- **칩 확인 먼저:** `uname -m` → `arm64`면 앱 가능, `x86_64`(인텔)면 **앱은 소스 빌드**이고 실용 경로는 TUI다.
- **폰 연결:** 폰이 **자기 SSH 키를 만들고** 머신에 1회 등록(또는 Tailscale SSH). Herdr 계정·중계 서버 없음 — 터미널이 우리 서버를 통과하지 않는다.
- **설정 경로:** 앱 `~/.config/herdr-app/`(`AGENTS.md`·`settings.json`·`keys.json`·`layouts/`·`mods/`·`themes/`) · TUI `~/.config/herdr/` · 코어 `~/.config/herdr-core/config.toml`.
- **에이전트용 설명서:** 앱 `herdr-app --skill` · 코어 `hc --skill` · TUI `herdr.dev/agent-guide.md`.
- **설치 0건(G1).** 이 노트는 문서만이다 — 설치·실행은 유진 님 승인 뒤 §6 체크리스트로.

## 3. 홍보 글 vs 실제 — 8줄 판정

| 홍보 글 주장 | 실제 | 판정 |
|---|---|---|
| **사업장 분리(Workspace)** — 구역마다 Pane 분리 | space(저장소) > tab(작업) > pane(터미널). 앱은 **worktree를 저장소 space 아래에 중첩**해 보여준다. 클릭·드래그·분할 모두 지원 | **사실** |
| **상태 3색 working/blocked/done** | **코어**는 OSC 7501 보고값 `working/done/blocked/error` · **앱 인박스**는 `needs you / done / working / idle` 4분류 · **TUI**는 `idle/working/blocked` 3값(화면 인식 + 통합 보고) | **부분** — 3색은 앱 기준. `done`은 **프로그램이 보고해야** 생긴다 |
| **창 닫아도 계속** (`herdr-core`) | 앱을 끄거나 업데이트해도 터미널 유지. **단 재부팅·코어 정지 시 프로세스는 종료**되고 레이아웃만 복원. 에이전트 대화 재개는 **integration 최소 버전**(Claude Code 6·Codex 5 등) 조건 | **사실(조건부)** |
| **폰에서 원격 접속·결재** | 2026-11-09 출시, 무료, iOS 26+, 인박스에서 필요한 에이전트만 열어 **실제 터미널에 입력** | **사실** — 단 **herdr-core 전용, TUI 불가** |
| **스크립트 한 줄 → worktree 5~10개 자동** | `herdr worktree create`·앱 “New worktree”는 **1건씩** 만든다. 자동 팬아웃은 **에이전트가 CLI를 반복 호출**하거나 플러그인(`worktender` 등)의 일 | **과장** |
| **하청에 재하청** (에이전트가 에이전트 고용) | `hc run --bg codex "… Done: hc send $HC_TERMINAL_ID"` → `hc wait`·`hc send`로 조종·보고 회수. 헬퍼는 부모 밑에 붙고 부모 종료 시 같이 끝남 | **사실** |
| **24시간 무인 카지노** | 로컬 맥이 잠들면 그동안 진행 없음. **상시 켜진 원격 머신**의 에이전트만 노트북이 잠자는 동안 계속 돈다 | **조건부** |
| **서버 돌리는 놈 Pane** | 어떤 프로그램이든 pane에서 돈다(dev server·wrangler·테스트) | **사실** |

**핵심 구분 3개 `[확인·1차·공식]`**

1. **“done”은 검증이 아니다.** 상태는 프로그램이 스스로 보고한 값이거나 화면 인식 결과다. **파일·테스트·해시를 확인한 것과 다른 층**이다 → 우리 V0~V5는 그대로 필요하다.
2. **blocked 오판이 가능하다.** TUI는 화면 하단 버퍼가 알려진 승인 UI와 일치할 때만 blocked로 잡고, 규칙이 없으면 **idle로 떨어진다**(`default_known_agent_idle_fallback`). 공식 문서도 *“idle 상태는 승인 권한이 아니다”*라고 못박는다.
3. **상시성은 장비 문제다.** 재부팅 뒤 pane은 “같은 폴더의 새 셸”로 돌아온다. 프로세스·진행 중 작업은 돌아오지 않는다.

## 4. 우리 세팅 TOP 3 (2026-12-06 유진 님 지시)

### 4-1. Space 4개 · Pane 3역할 고정

| Space(사업장) | 대상 | 무엇을 하는 곳 | pane |
|---|---|---|---|
| **`bridge`** | `yujin0049/bridge` | 볼트·문서·크롤링·릴리스 노트 | B·R·P |
| **`local-ai`** | 로컬 모델·하네스 실험 | 모델 벤치·스크립트·설정 | B·P |
| **`OPALINE/Forma`** | 글라스·3D 쇼룸·상세페이지 트랙 | 사이트·씬·카피·견적 | B·R·P |
| **`hj-attend`** | 비공개 레포(Cloudflare Worker + D1) | 출석 앱 운영·수정 | B·R·P |

**Pane 역할 고정(탭 1개 = 작업 1건):**

- **`B` Builder** — 쓰기 권한. **자기 worktree 하나만** 만진다.
- **`R` Reviewer** — **읽기 전용**. 파일을 고치지 않고 **`hc send`로 지적만** 보낸다. 필요하면 별도 worktree에서 읽는다.
- **`P` Preview** — 서버·빌드·테스트 전용. 포트 고정(예: 정적 4173 · Worker 8787) `[설계]` → 같은 포트를 두 탭이 잡는 충돌을 없앤다.

**앱에서의 모양:** 저장소 space 아래에 **worktree space가 중첩**된다(공식 worktree 모듈). 즉 **“repo space = 사업장, worktree space = 작업장, tab = 작업”** 으로 읽으면 된다.

### 4-2. Worktree 병렬 규칙 · 충돌 방지 · Builder→Reviewer 교차 검수

**핵심 등식:** **1 작업 = 1 브랜치 = 1 worktree = 1 Builder pane.**

- **만들기:** TUI `herdr worktree create --branch feat/<task>-<slug>` (기존 브랜치면 체크아웃, 없으면 `--base`/HEAD에서 생성, 기본 경로 `~/.herdr/worktrees/<repo>/<branch>`) · 앱은 space 우클릭 → **New worktree**(경로는 `settings.json`의 `worktrees.directory`).
- **금지 3개:** ⑴ 같은 worktree에 **쓰는 에이전트 2개** ⑵ **같은 파일 동시 수정** ⑶ **Reviewer가 파일 수정**.
- **직렬 구간(공유 파일):** `package.json`·lockfile·`wrangler.toml`·`migrations/`·`schema.sql`·CI 워크플로. **앞 작업 merge 후에만** 다음 작업이 손댄다.
- **교차 검수:** `hc send <reviewer> "review <worktree> diff. Read-only. Done: hc send $HC_TERMINAL_ID"` → `hc wait <reviewer>` → 결과는 기존 4값 **`pass` / `warn` / `block` / `not_checked`** 로 받는다(새 어휘 만들지 않음).
- **hj-attend 특칙:** Worker/D1 변경은 **⑴ `npm test` ⑵ 마이그레이션·롤백 짝 확인 ⑶ R 검수 통과** 세 개를 지나야 `done`. D1 스키마·권한·데이터 삭제는 §4-3 상위 모델 게이트로 올린다.
- **정리:** `herdr worktree remove` — **브랜치는 남는다**(공식: `git worktree remove`만 실행). **머지 뒤에만** 제거하고, dirty 체크아웃은 `--force` 없이는 거부된다.
- **커밋 단위:** worktree마다 커밋 1건 이상, PR 본문에 **검수 결과 4값**을 남긴다(기존 `APPROVAL` 규칙 유지).

### 4-3. `herdr-core` 데몬 · 모바일 blocked 결재 · 상위 모델 게이트

**데몬 운영**

- 앱 설치 시 코어가 함께 깔린다. 원격 머신은 코어 단독. 확인은 `hc ls`(살아 있는 터미널), 시작은 `hc run --bg --name <n> <cmd>`, 개입은 `hc attach <n>`(나올 때 `Ctrl+\`).
- TUI를 원격에서 쓸 때: `herdr --remote user@host`(공식 블로그).
- **상시성 3안:** ⑴ 상시 켜진 머신에 코어만 + 맥북은 클라이언트 **(권장)** ⑵ 맥북에서 `caffeinate -dimsu` 병행(잠자기 방지, 전원 연결 필수) ⑶ 원격 SSH 머신. **맥북 1대로 24시간은 불가** — 잠들면 멈춘다.
- **재부팅 후 규칙:** 먼저 `hc ls`로 **실제 살아 있는 것**을 본다. 화면(레이아웃)이 돌아왔다고 작업이 돌아온 것이 아니다. 재시작은 사람이 한다(코어는 작업을 재실행하지 않는다).

**모바일 blocked 결재 규칙 `[설계]`**

- 폰 인박스에서 **`needs you`만** 연다. 열면 **⑴ 무엇을 바꾸는지 ⑵ 어느 머신/레포인지 ⑶ 되돌리는 방법** 3줄을 확인한 뒤 답한다.
- **폰에서 승인해도 되는 것:** 코드 diff 승인, 테스트 재실행, 읽기·조회, 중단(Esc).
- **폰에서 승인하지 않는 것:** **H1(외부 발송·결제·계정 생성·배포)** — 데스크의 결재 카드에서만. 폰은 “결재 카드가 왔다”를 확인하는 창구다.
- **자동 입력 금지:** `idle`로 보이는 화면에 승인 문자를 자동으로 넣지 않는다(오판 시 승인 다이얼로그에 입력된다).

**상위 모델(Claude Opus 등) 판단 게이트 — 7조건 `[설계]`**

| # | 조건 | 이유 |
|---|---|---|
| 1 | **스키마·마이그레이션·삭제·권한 변경** | 되돌리기 비싼 변경 |
| 2 | **인증·비밀·토큰·결제 경로** | 사고 시 외부로 나감 |
| 3 | **5파일 초과 또는 2개 모듈 교차** | 컨텍스트가 길어져 저가 모델이 놓친다 |
| 4 | **같은 실패 2회 / blocked 2연속** | 반복은 모델 등급 문제인 경우가 많다 |
| 5 | **명세 충돌**(요구사항이 서로 어긋남) | 판단이 필요 |
| 6 | **H1 직전 최종 검토**(발송물·견적·공문) | 되돌릴 수 없음 |
| 7 | **외부 납품물 최종 리뷰** | 우리 이름으로 나감 |

- 그 외(리팩터·초안·크롤링·테스트 작성)는 **기본 모델**. 상위 모델 호출도 **H4(한도)** 를 통과해야 한다 — 등급을 올리는 것이 지출 규칙을 면제하지 않는다.

## 5. 운영 규칙 R1~R12 (AGENTS.md에 축약 반영)

1. **R1** 저장소 1개 = space 1개, 작업 1건 = tab 1개, 작업 1건 = worktree 1개.
2. **R2** 한 worktree에 **쓰는 에이전트는 1명**. 두 번째는 새 worktree로.
3. **R3** Reviewer는 **읽기 전용**. 지적은 `hc send`, 수정은 Builder가.
4. **R4** 공유 파일(`package.json`·lockfile·`wrangler.toml`·migration·CI)은 **직렬**.
5. **R5** `done`은 **검사 명령 exit 0 + Reviewer pass** 뒤에만 붙인다. 상태 색은 증거가 아니다.
6. **R6** `blocked`는 **사람 결정 요청**이다. `idle` 오판 가능 → **승인 다이얼로그 자동 입력 금지**.
7. **R7** **H1(돈·발송·계정·배포)** 은 데스크 결재 카드에서만. 폰에서는 승인하지 않는다.
8. **R8** 상시 작업은 **상시 켜진 머신**에서. 맥북은 클라이언트.
9. **R9** 재부팅 뒤에는 `hc ls`로 실물 확인 후 재시작(코어는 재실행하지 않는다).
10. **R10** 화면 기록(`pane_history`)은 **기본 off 유지** — 터미널 출력에 토큰·개인정보가 섞인다.
11. **R11** 앱·TUI·코어 중 **무엇을 쓰는지 기록**한다(설정 경로·폰 연결 여부가 전부 다르다).
12. **R12** 0.x 버전이다 — **업데이트 뒤에는 §6 체크리스트 3줄(코어 살아 있음·worktree 목록·폰 연결)만 다시** 본다.

## 6. 맥북 30분 체크리스트 (설치 승인 뒤)

```bash
# 0) 칩 확인
uname -m                      # arm64 → 앱 / x86_64 → TUI

# 1) 앱+코어 (arm64)
curl -fsSL https://releases.herdr.dev/app/install.sh | sh

# 1-b) TUI만 (인텔·터미널 취향)
brew install herdr

# 2) 코어 확인
hc ls                         # 비어 있으면 정상(아직 터미널 없음)
hc run --bg --name probe 'echo ok; sleep 30'
hc read probe --lines 5       # ok 가 보이면 코어 정상

# 3) 첫 space + worktree (bridge)
herdr worktree create --cwd ~/bridge --branch chore/herdr-probe --no-focus
herdr worktree list --cwd ~/bridge

# 4) 상태 보고 한 줄(에이전트 아닌 스크립트도 상태를 가질 수 있다)
printf '\033]7501;state=working:app=probe\033\\'

# 5) 폰
#   App Store "Herdr" 설치 → Try the demo → Connect machine → SSH 키를 맥에 1회 등록
#   (외부에서는 Tailscale SSH)
```

**성공 기준 4개:** ⑴ `hc ls`에 probe가 보인다 ⑵ worktree가 `~/.herdr/worktrees/bridge/` 아래 생긴다 ⑶ 앱 사이드바에 worktree가 저장소 아래 중첩된다 ⑷ 폰 인박스에 probe가 뜬다.
**실패 시 먼저 볼 것:** 앱↔TUI 혼동(에이전트가 서로 안 보임) · `~/.config/herdr-app/AGENTS.md` 존재 여부 · SSH 키 미등록.

## 7. 확인 한계

- **설치·실행 0회(G1).** UI·한글 입력·성능·폰 연결을 **직접 켜 보지 않았다.** 이 노트의 판정은 공식 사이트·3개 저장소 README/CHANGELOG·App Store 메타데이터·YC 프로필·GitHub API 값에 근거한다.
- ★·버전은 **2026-12-06 조회값**이다(빠르게 변한다).
- **유진 님 맥의 칩을 모른다** → 설치 분기는 `uname -m`으로 한다.
- **TUI의 `blocked` 판정은 화면 인식**이라 에이전트 버전·화면 모양에 민감하다. 앱은 OSC 7501 보고가 우선.
- 2026-11-20 대화에서 언급된 `herdr-voice-mcp`는 **별도 커뮤니티 프로젝트**로, 이 제품(herdr.dev)과 같은 것이 아니다.
- `hj-attend`는 **비공개 레포** — 이 노트에는 역할과 검수 절차만 적고 내부 스키마·명령은 적지 않았다.
- 유진 님이 보낸 **홍보 글의 수치·비유는 검증 대상이 아니다**(카피). 사실 판정은 §3 표만 따른다.

## 8. 다음 액션

1. **G1 승인** → §6 체크리스트로 맥북 설치(30분). 인텔이면 TUI만.
2. space 4개를 만들고 **`bridge`에서 1주 시범** — worktree 1작업 1개·R 분리·`hc send` 검수.
3. 첫 주 측정 3개: **blocked 응답 시간 · worktree 충돌 0 · Reviewer 누락 0.** 셋 다 통과하면 `OPALINE/Forma`·`hj-attend`로 확장.
4. 상시 작업이 필요해지면 **원격 머신 1대**를 정한다(그 전에는 맥북이 잠들면 멈추는 것을 전제로 계획).

> 관련: [[M-agent-loop-graph]] (그래프·게이트 정본) · [[R-local-ai-stack]] (로컬 모델·하네스) · [[R-agent-skills-workflow-20261123]] (계약 3줄·검수 3종)
