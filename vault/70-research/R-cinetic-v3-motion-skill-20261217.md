---
type: research
status: active
module: reels
tags: [research, cinetic, motion-design, code-motion, remotion, python, ffmpeg, typography, sound, licensing, b2b-reels, 20261217]
source: GitHub https://github.com/Leonxlnx/cinetic — README.md · skills/cinetic-studio/SKILL.md · references/{launch,directing,effects,type-and-vfx,tools}.md · references/catalog.json · scripts/*.py · CHANGELOG.md · docs/{studio,setup,evaluation}.md · plugin.json · LICENSE (2026-12-17 08:15 KST 직접 열람 · shallow clone ba59853 = tag v3.0.0 · GitHub API repo/release metadata) · 유진 님 지시 2026-12-17 08:11 "Cinetic v3를 bridge B2B 릴스 파이프라인에 반영해 줘."
created: 2026-12-17
---

# R-cinetic-v3-motion-skill-20261217 — Cinetic v3: 코딩 에이전트용 모션 디자인 스킬 — 「코드 모션 칸」의 연출·검수층으로 붙인다 (렌더러 교체 아님)

> **계기:** 유진 님이 **2026-12-17 08:11 KST** «Cinetic v3를 bridge B2B 릴스 파이프라인에 반영해 줘» 라고 지시했다. 원문·요청 기록은 [[2026-12-17-cinetic-v3]], 모듈 반영은 [[M-b2b-reels]] 「Cinetic v3」 절.
> **성격:** **리서치 + 도입 위치 `[설계]`**. 새 모듈·가격·티어·게이트 **0건** · 설치·계정·결제·게시 **0건** · **0원**. 설치·실행은 승인 뒤(G1 — 회사컴 설치 금지, 맥/본인 장비).

## 1. 한 줄 판정

- **실체는 «스킬 + 로컬 Python 도구»다** `[확인·1차·저장소]`: **MIT 라이선스**(© 2026 Leonxlnx) «motion design skill for coding agents». Claude Code·Codex에 브리프를 주면 **대본 → 타이포그래피·합성 효과 → 음악 싱크 → 수출 점검**까지 지시하고, **수정 가능한 소스**와 **플레이 가능한 MP4**를 함께 내놓는다. **AI 영상 생성기가 아니다** — 실사·사람·질감은 만들지 못하고, "The direction guides work with your renderer"(방향 가이드는 어떤 렌더러와도 동작)라고 스스로 적는다.
- **브리프의 사전 사실 1줄을 정정한다** `[확인·1차·저장소]`: v3 Studio는 «Remotion 스킬»이 아니라 **렌더러 중립 스킬**이고, 번들 도구는 **Python 3.10+ + FFmpeg**(선택: NumPy·SciPy·skia-python·uharfbuzz·opencv-python-headless)다. **Remotion은 v2 «Cinetic 2» 키트**로 같은 플러그인에 동봉되어 **기존 프로젝트용**으로 남아 있다(새 필름은 Studio, 기존 프로젝트는 `cinetic`). 기본 출력은 **가로 1920×1080·60fps**(음악·사운드 포함), 세로·길이는 브리프에 적어야 바뀐다 `[확인·1차·README]`.
- **버전은 하루 전에 나왔다** `[확인·1차·GitHub API]`: **v3.0.0** 릴리스 **2026-12-16 15:27 UTC = 2026-12-17 00:27 KST**, 태그 `v3.0.0` = `ba598537…` (커밋 2026-12-16 10:24 +0100). 릴리스 시점 저장소 규모 **★2,228 · 포크 163 · 2026-09-28 생성 · 220,218 KB** `[확인·1차·GitHub API]` — 빠르게 큰 신생 저장소이고 **v3의 독립 평가는 0건**이다.
- **강점은 «연출 규칙의 문서화 + 측정 도구»다** `[확인·1차·저장소]`: ⑴ 첫 2초에 주제 고유의 시각 변화, 「한 번에 한 줄만 읽게」, 점수(음악) 먼저·그림 나중 같은 **연출 규칙** ⑵ **8가지 합성 효과**(`fx.py`) ⑶ **읽기 시간 리허설**(`review.py --plan`) · **약한 초 찾기**(`tempo.py`) · **수출 점검**(`review.py --web`: cadence·색 태그·음량·규격) · **참고 영상 분석**(`study.py`) ⑷ **타입 측정·합성**(`lettering.py`·`kinetic.py`·`motion.py`) ⑸ **음악 비교·리듬 분석**(`listen.py`·`sound.py`·`rhythm.py`).
- **우리에게 어디에 붙나:** 이미 있는 **코드 모션 칸**(Remotion 본체 / Pillow+FFmpeg 보험, `spec.json` 하나 — [[R-code-motion-pipeline-20261123]])을 **갈아치우지 않는다**. ⑴ **렌더러 무관한 연출·검수층**(우리가 이미 뽑은 MP4를 `review.py --web`·`tempo.py`·`study.py`로 점검) ⑵ **새 Python 백엔드 후보**(Skia+OpenCV 합성) ⑶ **저비용 AI 영상 파이프라인**의 「마감」 단계 **코드 레이어**(글자·숫자·로고 — [[R-lowcost-ai-video-pipeline-20261216]] §5)에 붙는다 `[설계]`.
- **냉정:** ⑴ **한글 지원이 없다** — 문서·스크립트 전체에 한글·CJK 언급 0, 번들 폰트 파일 0. 우리가 한글 TTF/OTF를 넣어야 한다 `[확인·1차·저장소]` ⑵ **음악 70선·효과음 57원천은 번들 녹음이 아니라 외부 링크** — 원본별 라이선스 확인·크레딧 필수 ⑶ **우리 환경 렌더 실측 0건** `[미측정]` ⑷ **v2 Remotion 키트**는 Node 22+·ffmpeg 6+·Remotion 자체 라이선스가 따로 붙는다 ⑸ 설치는 **G1**(승인 뒤).

## 2. 저장소 실체 — 2026-12-17 08:15 KST 확인

| 항목 | 확인값 | 태그 |
|---|---|---|
| 저장소 | `https://github.com/Leonxlnx/cinetic` (제작자 Leonxlnx) | `[확인·1차·GitHub API]` |
| 라이선스 | **MIT** (© 2026 Leonxlnx) — 스킬 폴더에도 같은 LICENSE.txt | `[확인·1차·저장소]` |
| 생성·푸시 | 생성 2026-09-28 · 마지막 푸시 2026-12-16 16:54 UTC | `[확인·1차·GitHub API]` |
| 규모 | ★2,228 · 포크 163 · 저장소 크기 220,218 KB | `[확인·1차·GitHub API]` |
| 최신 릴리스 | **v3.0.0** — 2026-12-16 15:27 UTC(= 2026-12-17 00:27 KST) · 이전 v2.0.0 2026-11-29 · v1.5.1 2026-11-04 | `[확인·1차·GitHub API]` |
| 태그 커밋 | `v3.0.0` = `ba59853731b5c1a8053fcdc979120f62921ce040` (2026-12-16 10:24 +0100 · "Show how Cinetic makes a film and ship the Codex plugin alongside Claude Code") | `[확인·1차·저장소]` |
| 클론 | `git clone --depth 1` 성공 · 전체 클론은 HTTP 413 실패(레포 용량) | `[확인·실행]` |

- README 첫 문장: *"Cinetic v3 is a motion design skill for coding agents. Give your agent a brief for a launch, a feature demo, a product update or an explainer... You get the film and the code to change it."* `[확인·1차·README]`
- `plugin.json` 버전 3.0.0 · 설명: Studio(모션 디자인·음악·효과·리뷰) + 기존 프로젝트용 Cinetic 2 Remotion 키트 포함 `[확인·1차·저장소]`.

## 3. 설치 경로 (확인만 — 설치 0건 · G1)

| 대상 | 명령·방법 (README 원문) | 태그 |
|---|---|---|
| v3 Studio 단독 | `npx skills add Leonxlnx/cinetic --skill cinetic-studio` — 또는 `skills/cinetic-studio` 폴더를 에이전트 스킬 폴더에 복사 · v3 릴리스 ZIP/`.skill` (폴더 이름·내용물 유지) | `[확인·1차·README]` |
| Codex CLI | `codex plugin marketplace add Leonxlnx/cinetic` → `codex plugin add cinetic@cinetic` | `[확인·1차·README]` |
| Claude Code | `/plugin marketplace add Leonxlnx/cinetic` → `/plugin install cinetic@cinetic` | `[확인·1차·README]` |
| 플러그인 내용 | Studio + Cinetic 2 Remotion 키트 둘 다 포함. 새 필름은 Studio(`$cinetic-studio`), 기존 프로젝트는 `cinetic` | `[확인·1차·README]` |
| v2 키트(별도) | `npx skills add Leonxlnx/cinetic --skill cinetic` | `[확인·1차·docs/setup.md]` |

- **G1:** 설치·실행은 유진 님 승인 뒤 — **회사컴 설치 금지**, 맥/본인 장비에서만. 이번 작업에서 설치·다운로드 실행 **0건** `[설계]`.

## 4. v3 Studio 안에 든 것

- **폴더 규모:** `skills/cinetic-studio` **692 KB · 파일 25개** — `SKILL.md` · `references/` 6개(`launch`·`directing`·`effects`·`type-and-vfx`·`tools` + `catalog.json`) · `scripts/` **Python 12개** · `assets/` HTML 4개(`listen`·`pair`·`review`·`script`) · `LICENSE.txt` · `agents/openai.yaml` `[확인·1차·저장소]`. **번들 폰트·녹음·브랜드 자산 0개** `[확인·1차·저장소]`.
- **의존성:** Python **3.10+** 와 **FFmpeg(libx264·ffprobe)** 필수. 선택 패키지 `numpy scipy skia-python uharfbuzz opencv-python-headless`, 최소 Ubuntu는 `libgl1 libegl1 libfontconfig1` + Skia용 로컬 sans 폰트 `[확인·1차·README]`. "Python 3.10+·FFmpeg만으로 로컬 오디오 인덱스·격자·리뷰가 돈다. NumPy는 측정 타이밍·선택 렌더러·믹서에 필요" `[확인·1차·tools.md]`.

| 스크립트 | 하는 일 | 태그 |
|---|---|---|
| `stage.py` | 씬 함수 `scene(t, frame)` → RGB NumPy → `render`(청크·캐시·재시작 복구) · `Cue`(목적지 프레임 + 절대 ms) · `finish`(믹스·음량 2차 패스·AAC) · `music_cut` · `sync_cues` · `Pose` 카메라 | `[확인·1차·tools.md]` |
| `fx.py` | 합성 효과 8종 — 해상도 컷 · 전진 매트 · 틈 열기 · 이동 밴드 · 잉크 전이 · 초점 · 지나가는 이미지 · 접촉광 | `[확인·1차·effects.md]` |
| `fx_preview.py` | 8효과 96프레임 콘택트 시트·무음 모션 테스트 | `[확인·1차·effects.md]` |
| `tempo.py` | **약한 초 찾기** — 192px 프리뷰 100ms 간격·200ms 차 비교(채널 16 코드값) → JSON 약한 구간 | `[확인·1차·effects.md]` |
| `lettering.py` | Skia+HarfBuzz 활자 측정 — `font_report`(OS/2·PANOSE), `shape`, `caption`(한 줄·가로 여백 10%·세로 9%), 가변축, 잉크 바운드 | `[확인·1차·tools.md]` |
| `kinetic.py` | 키네틱 활자 — 분할·교환·선택적 초점·실루엣 간 잉크 이동·픽셀 패스 | `[확인·1차·docs/studio.md]` |
| `motion.py` | 위치·교환·윤곽 대응(`contour`)·각인(`imprint`)·행 간격(`row`)·충돌 간격(`quad_gap`)·`center_mark` | `[확인·1차·tools.md]` |
| `sound.py` | 카탈로그 검색(**70곡·18 작곡가/앙상블 · 57개 효과 원천**) · 로컬 오디오 인덱스·`grid`·`credits`(SHA-256 재검증) | `[확인·1차·tools.md]` |
| `rhythm.py` | 로컬 오디오의 BPM·어택 시각 분석 → `timing.csv`·`map.svg` | `[확인·1차·tools.md]` |
| `listen.py` | 같은 컷에 두 믹스를 **같은 음량**으로 비교하는 로컬 HTML · 모노 소형 스피커 시험 · 큐 반복 | `[확인·1차·tools.md]` |
| `review.py` | 대본 리허설(`--plan`, `--html`) · `--color-only` 색 태그 점검 · `--web` 납품 프리셋 점검 · 편집 맵·콘택트 시트 | `[확인·1차·tools.md]` |
| `study.py` | 참고 영상 공부 — 첫인상 16칸 · 2프레임 간격 · 두 순간 비교 · 모션 참조 | `[확인·1차·tools.md]` |

- **이 컨테이너에서 확인한 것** `[확인·실행]`: Python 3.12.16 · numpy 2.5.4 · cv2 5.0.0 · FFmpeg n9.0.2가 있고 **skia-python은 없다**. `review.py --plan examples/launch/edit.json --seconds 60 --fps 60`(표준 라이브러리만)은 **exit 0**으로 JSON 대본 리뷰를 냈다. 나머지 렌더·합성·폰트 도구는 **아직 실행 안 함** `[미확인]`.

## 5. v3 Studio ↔ v2 Remotion 키트 — 둘을 섞지 않는다

| | **Cinetic v3 — `cinetic-studio`** | **Cinetic 2 — `cinetic` (Remotion kit)** |
|---|---|---|
| 위치 | 새 «휴대용» 스킬 · **렌더러 중립** | 기존 React/Remotion 프로젝트용으로 유지 |
| 런타임 | Python 3.10+ · FFmpeg (선택 패키지 5종) | **Node 22+ · ffmpeg 6+** · 첫 렌더 때 Remotion이 headless Chromium 자동 다운로드 |
| 산출 | 에이전트가 고른 렌더러의 소스 + MP4 (번들 렌더러 = Python `stage.py`) | React/Remotion 프로젝트 + `frames.mjs`(스토리보드 36칸·스틸·하프·final·일부 렌더·오디오·먹스) |
| 자산 | 합성 8종·도구 12개·연출 레퍼런스 5편 `[확인·1차·저장소]` | 모션 라이브러리 **192조각·9범주**(타입 43·전환 23·효과 21·카메라 11·UI 35·호스트 7·오브젝트 26·바닥 12·디자인 프리셋 14) · 완성 필름 5편 · 로고 51종 `[확인·1차·CHANGELOG]` |
| 라이선스 | **MIT** | 스킬은 MIT · **Remotion 엔진은 개인·3인 이하 무료**, 그 이상은 회사 라이선스 |
| 언제 | **새 필름** | **기존 Remotion 프로젝트** |

- v2 키트는 `@fontsource-variable`의 **Inter·Geist·Geist Mono·Newsreader·Caveat만** 번들한다 — 한글 폰트 없음 `[확인·1차·저장소]`. 로고 파일은 MIT여도 **각 사 상표**(CREDITS.md: 제품을 지칭할 때만 변경 없이, 보증·제휴 아님) `[확인·1차·저장소]`.

## 6. v3가 시키는 방식 — SKILL.md의 규칙

- **트리트먼트 선택:** 브리프의 청중·톤·길이·형식·채널·소리·제한을 존중. 열린 브리프면 **1920×1080·60fps + 음악·사운드**. **세로는 요청 시 처음부터 세로로 구성**. "모든 타이밍 결정은 실제 프레임레이트로" `[확인·1차·SKILL.md]`.
- **길이:** 열린 브리프의 기본 — 단일 기능 **16~22초** · 업데이트 20~28초 · 런치 22~32초 · 비주얼 아티클 25~38초. 명시 길이는 보존 `[확인·1차·SKILL.md]`.
- **문장:** 시청자 언어로 **한 문장**, 이미지가 끝내는 지점에서 끊는다. 소리 없이(음소거) 요점이 보여야 한다. "한 번에 한 곳에서 읽게" — 기본은 **광학 중심의 한 줄**, 보통 **1~5 단어**, 와이드 런치에서 중심 줄의 실제 잉크 높이는 화면 높이의 **약 5~8%**. **산세리프 통일** `[확인·1차·SKILL.md]`.
- **그림:** 새 필름은 **효과 툴박스부터**. **첫 2초에 주제 고유의 보이는 변화**. 하나의 시각 규칙을 여러 방식으로 전개, 중간에 실제로 흥미로운 전환 프레임, 빠른 구간 뒤 짧은 보상, 3초 화면에 커서·느린 리빌·카메라 드리프트만 있으면 다른 컷·다른 결과·짧은 체류 `[확인·1차·SKILL.md]`.
- **음악:** **그림을 잠그기 전에 점수** — 허용된 출처의 트랙 여러 개 시청, *녹음·편집·동기화·유통* 조건 확인, **아티스트·라이선스·URL·필요 크레딧·편집 결정 기록**. 시리즈마다 다른 음악 `[확인·1차·SKILL.md]`.
- **수출:** 웹용은 인코딩 뒤 **−15~−14 LUFS 통합 · −1 dBTP 미만**에서 시작. 수출 뒤 디코드된 파일로 cadence·색·길이·프레임 수·재생·탐색·오디오 확인, **폰 너비로 음소거 시청** `[확인·1차·SKILL.md]`.
- **납품:** "영화를 먼저, 편집 가능한 소스·재빌드 경로·간결한 크레딧·소재 한계를 함께. 픽션·연출 UI·실제 캡처를 정확히 표기. **사용자가 허용한 것만 공개**. 제3자 원본은 재배포 패키지와 분리" `[확인·1차·SKILL.md]`.

## 7. 우리 파이프라인에 붙는 자리 `[설계]`

| 우리 단계 | 지금 있는 것 | Cinetic v3가 주는 것 | 채택안 |
|---|---|---|---|
| 1. 대본·컷 설계 (15초 구조 `[확인]`) | `spec.json` 5컷 매핑(`type`·`badge`·`compare`·`grid`·`cta`) | `launch.md` 「샷 리스트보다 영화를 먼저」 · `review.py --plan/--html` **읽기 시간 리허설** | **파일럿 후보** — 대본 단계에 체크로만; `spec.json`이 정본 유지 |
| 2. 코드 컷 제작 (타이포·뱃지·비교표) | **Remotion 본체 / Pillow+FFmpeg 보험** · 15초 렌더 8.9~11.3초 `[확인]` | `fx.py` 8효과 · `kinetic.py`·`lettering.py`·`motion.py` · `stage.py` 렌더러 | **후보** — 한글 폰트 주입·실측 전에는 본체 교체 금지 |
| 3. 마감·검수 | `--lint`·V0~V5 · 렌더 전 문구·숫자 차단 | **`review.py --web`** (progressive H.264·yuv420p·limited Rec.709·정사각 픽셀·일정 cadence·48kHz 스테레오 AAC·시작 일치) · **`tempo.py`** · `study.py` | **가장 바로 쓸 자리** — 렌더러 무관, 우리 MP4를 점검 `[설계]` |
| 4. AI 영상 마감 ([[R-lowcost-ai-video-pipeline-20261216]]) | 업스케일 → AE·Premiere 색보정 + 코드 모션 레이어 | 같은 3번의 코드 레이어·효과 | 업스케일 뒤 **글자·숫자·로고** 레이어 후보 |
| 5. 다른 트랙 | CrazyGames 트레일러 15~20초 16:9 · OPALINE·클리닉 릴스 9:16 `[확인·1차·문서]` | 기본 16:9·60fps가 트레일러에 맞고, 세로는 브리프에 명시 | **16:9** 우선 후보 · 9:16은 30fps 명시 필요 |

- **규격 차이 주의 `[확인·1차·SKILL.md]`:** Cinetic 기본은 **1920×1080·60fps**, 우리 릴스 납품은 **9:16 1080×1920·30fps**(= [[R-code-motion-pipeline-20261123]]). 두 값을 브리프에 못 박지 않으면 납품 규격과 어긋난다.
- **권장 채택 3단 `[설계]`:** ⑴ **지금은 문서·검수 도구만** — 렌더된 MP4를 `review.py --web`·`tempo.py`·`study.py`로 읽는 파일럿(비용 0, 렌더러 변경 0) ⑵ **승인 뒤 15초 9:16 한글 1편 대조** — 별도 워크스페이스, 한글 폰트 주입, 현행 Pillow 경로(8.9~11.3초)와 시간·화질 비교 ⑶ **실측 전에는 본체 교체 금지**, `spec.json`·V0~V5·B 티어 단가 불변.
- **연결 방식 `[설계]`:** Cinetic Studio는 스키마를 읽는 렌더러가 아니라 **에이전트가 씬 코드를 쓰게 하는 스킬**이다. 우리 `spec.json` 자동 파이프라인에 넣으려면 **spec → Cinetic 브리프/씬 래퍼**를 따로 만들어야 한다(지금은 없음).

## 8. 제약·주의점

### 8-1. 한글·한국어 — **지원 없음, 우리가 채워야 한다** `[확인·1차·저장소]`

- `skills/cinetic-studio` 전체에서 한글·Hangul·CJK·Noto·Pretendard 언급 **0건**, 번들 폰트 파일 **0개**. 예제의 잉크 아웃라인은 Hanken Grotesk를 그린 것.
- `lettering.py`는 "**한 번에 한 수평 스크립트·한 방향**"을 전제로 `uharfbuzz`로 한 줄을 형태화한다. "다중 스크립트·양방향 문단·폴백·컬러 폰트는 풀 레이아웃 엔진을 쓰라"고 tools.md가 적는다 → **한글은 우리가 로컬 한글 TTF/OTF를 넣어야 한다**(OFL: Noto Sans CJK KR·Pretendard — [[R-code-motion-pipeline-20261123]] §7).
- `lettering.py`의 폰트 분류는 **OS/2 sFamilyClass·PANOSE(Latin Text 의미)** 기반이다. 이름·메타데이터에 따라 한글 폰트가 `inspect`로 떨어질 수 있다 → `lettering.py --specimen type.png`으로 **실제 글리프·가중치·가변축을 눈으로 확인** `[확인·1차·lettering.py]`.
- `caption`은 **한 줄**이고 줄바꿈이 없다 — 가로 10%·세로 9% 여백을 넘으면 "Shorten text that fails to fit". 한글 문장은 **줄바꿈·자간을 우리가 직접** 넣는다 `[확인·1차·tools.md]`.
- `review.py --plan`의 읽기 시간 판단은 **공백으로 나눈 단어 수** 기반이다(예: "Cinetic v3" = 2단어 `[확인·실행]`). 도구 문서도 *"어떤 언어의 읽기 난이도도 판정하지 못한다"* 고 말한다 → **한글 읽기 창은 수출 프레임을 사람이 확인**해야 한다.
- v2 키트 폰트도 Inter·Geist·Geist Mono·Newsreader·Caveat뿐 — 한글 폴백 없음.

### 8-2. 소리 — 번들 음원이 아니다

- `catalog.json`은 **링크 디렉터리**다 — 음악 **70곡·18 작곡가/앙상블**, 효과 **57원천**. 녹음 파일은 저장소에 없다 `[확인·1차·tools.md]`/`[확인·1차·저장소]`.
- 권리는 원본별로 다르다 `[확인·1차·catalog.json]`: **CC BY 4.0**(Scott Buckley·Kevin MacLeod), **CC0**(Kenney·Loyalty Freak Music·BigSoundBank), 소스 페이지의 퍼블릭 도메인 등. *Scott Buckley·Kevin MacLeod는 정해진 크레딧 문구와 라이선스 링크·변경 서술이 필요*, CC BY는 제목·아티스트·원 링크·라이선스 링크·편집 서술. 일부(Freesound 등)는 계정이 필요할 수 있다.
- **비공개 비교용 사본(비교 믹스·참고 프레임)은 공개 패키지에 넣지 않는다** — 스킬 문서가 반복해서 경고한다 `[확인·1차·SKILL.md]`.

### 8-3. 라이선스·비용 `[확인·1차·저장소]`

- 스킬 자체는 **MIT — 상업 사용·수정·배포 가능**. 1인 사용 시 **소프트웨어 비용 0원**. 단 **음원·폰트·브랜드 로고·Remotion 엔진**은 별개다 `[확인·1차·저장소]`.
- v2 Remotion 키트를 쓰면 Remotion 라이선스: **개인·3인 이하 무료**, 4인 이상 또는 고객이 프로젝트를 운영하면 인원 합산 의무([[R-code-motion-pipeline-20261123]] §5).
- 평가·실비: `docs/evaluation.md`는 **0.1~1.0(구버전) 라운드** 결과이고 *"cinetic 실행은 기준선의 약 3배 시간·토큰"* 이라고 적는다 — **v3의 값이 아니다, 인용 금지** `[확인·2차·과거평가]`.

## 9. 냉정 리스크 — 5개

1. **하루 된 릴리스다** — v3.0.0은 2026-12-17 00:27 KST에 공개됐고, 저장소도 3개월 된 신생·1인 관리자다. v3 독립 평가 0건, 공개 60초 런치 필름도 자기 제작이다. **본체 교체가 아니라 파일럿**으로만 들어간다 `[확인·1차·GitHub API]`.
2. **한글이 기본에서 빠져 있다** — 폰트 0·다중 스크립트 미지원·읽기 시간 휴리스틱은 공백 단어 기반. 한글 자막 요건이 있는 우리 B2B 릴스에선 **폰트 주입·줄바꿈·검수 비용**이 새로 붙는다. 이걸 빼고 "그냥 된다"로 보면 안 된다 `[확인·1차·저장소]`.
3. **AI 영상이 아니다** — 제품 질감·사람·공간을 못 만든다. 「코드 칸」 도구다. "AE 대체"·"영상 제작 완전 자동화"로 쓰면 안 된다 `[확인·1차·SKILL.md]`.
4. **소리 라이선스는 밖에 있다** — 70곡·57원천은 손이 닿는 링크일 뿐, 권리는 원본별. CC BY 크레딧 누락·비공개 비교 사본 유출은 바로 클레임이 된다 `[확인·1차·catalog.json]`.
5. **우리 환경 실측 0건** — skia-python 등 선택 패키지·Skia 렌더 시간·한글 결과·우리 30fps 9:16 납품본 통과 여부 모두 `[미측정]`. 설치·실행은 G1. 첫 단계는 15초 9:16 한글 시연 1편이다 `[설계]`.

## 10. 미확인 · 다음 확인

- **우리 환경 렌더 시간·화질** `[미확인]` — 15초 9:16·한글 폰트 포함 1편 → 현행 Pillow 경로(8.9~11.3초)와 비교 `[미측정]`.
- **한글 폰트 `lettering.py --specimen` 결과** — `inspect` 판정 여부·자모 조합·자간·줄바꿈 `[미확인]`.
- **`review.py --web`이 우리 납품본을 통과하는지** (30fps 9:16·progressive H.264·yuv420p·Rec.709·48 kHz AAC) `[미확인]`.
- **`spec.json`과의 자동 연결** — Cinetic은 에이전트 저작 스킬이라 스키마 읽기 경로가 없다; 래퍼 필요 여부 `[미확인]`.
- **`npx skills add` 설치 위치·버전 고정**(`v3.0.0` 태그) 방식 `[미확인]`.
- **v2 README의 Node 22+ ↔ 우리 노트의 Remotion 요구(Node 16+·macOS 15+) 차이** — 설치 시 재확인 `[미확인]`.
- `docs/evaluation.md` 구버전 라운드 점수는 v3에 적용 불가 `[확인·2차]`.

## 11. 연결

- **모듈:** [[M-b2b-reels]] 「Cinetic v3 — 코딩 에이전트용 모션 디자인 스킬」 절 · [[R-code-motion-pipeline-20261123]](코드 모션 칸 · 도구 4종) · [[R-lowcost-ai-video-pipeline-20261216]](업스케일 뒤 코드 레이어) · [[M-agent-loop-graph]](G1·H1)
- **원문:** [[2026-12-17-cinetic-v3]] (`promoted`)
- **공식·1차 출처:** `https://github.com/Leonxlnx/cinetic` — README.md · `skills/cinetic-studio/SKILL.md` · `references/{launch,directing,effects,type-and-vfx,tools}.md` · `references/catalog.json` · `CHANGELOG.md` (v3.0.0·v2.0.0) · `docs/{studio,setup,evaluation}.md` · `plugin.json` · `LICENSE` · GitHub API(repo·releases·tags) 2026-12-17 08:15 KST 확인.
