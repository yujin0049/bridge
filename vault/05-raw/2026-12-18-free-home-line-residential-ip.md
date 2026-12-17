---
type: raw
status: promoted
promoted_to: R-residential-ip-gate-pattern-20261218
promoted_at: 2026-12-18
topic: residential-ip-infra
source: https://x.com/Jonnyhlkw/status/2133095273874571328 (2026-12-16 07:01:58Z = 16:01:58 KST · fxtwitter로 본문·아티클 2132824836065869825 28문단 열람) · https://github.com/Jonnyhlkw/free-home-line (2026-12-18 shallow clone `1f69c08` · README.md · SKILL.md · references/acceptance-checklist.md · relay-entry/{index.js,package.json} · scripts/{screen,screen_multicountry,rescreen2,health,make_auto_best_yaml,ippure_test}.py · GitHub API) · URnetwork 약관 https://ur.io/terms (2026-11-13 개정) · URnetwork 문서 https://ur.io/docs/free-vpn · https://ur.io/docs/about-your-data · 유진 님 지시 2026-12-18 07:24 KST "이거 사업." (직전 답변의 «해외 SNS 다계정·크롤링 차단 회피» 요약을 인용)
promote_to: R-residential-ip-gate-pattern-20261218
module: M-b2b-reels
created: 2026-12-18
tags: [raw, residential-ip, proxy, urnetwork, vless, sing-box, fail-closed, measurement, infra, 20261218]
---

# 2026-12-18 — free-home-line «무료 가정용 IP 인프라» — 유진 님 «이거 사업.»

## 원문 취지 (정제 전 · 요약)

- 유진 님이 X 게시물(`@Jonnyhlkw`, `https://x.com/Jonnyhlkw/status/2133095273874571328`)을 던지며 **"이거 사업."** 이라 지시했다. 직전 답변에서 이 레포를 **«해외 SNS 다계정·크롤링 차단 회피»** 용도로 요약했고, 그 요약을 인용한 지시다.
- 게시물 본문(2026-12-16 16:01:58 KST): *"Muse 帮我白嫖了十几个家宽 / 而且是十几个不同国家的家宽 / 我把这套打法开源了"* — **에이전트가 대신 세팅**했다는 점을 앞세운다.
- 롱폼 아티클 제목: 「全球家宽自由：日韩美加、泰港法菲、西班牙巴西墨西哥，十几个国家真家宽随便切，零成本跑了一个多月」.
- 아티클의 핵심 문장: *"我要的根本不是一台服务器，我要的是干净的家宽出口。入口和出口，本来就该分开"*.

## 확인한 사실 (같은 날 · 저장소 직접 열람 · 약관·공식 문서 대조)

- **저장소:** `https://github.com/Jonnyhlkw/free-home-line` — MIT · 생성 2026-12-09 04:17Z · 마지막 푸시 2026-12-16 07:41Z · HEAD `1f69c08`(*"docs: fail-closed REJECT guard for account groups"*) · ★206 · 포크 43 · 오픈 이슈 0 · 릴리스·태그 0 · 커밋 24 · 기여자 1(Jonnyhlkw) · 파일 22개(추적) · 작업본 312 KB · 클론 592 KB · 주제 태그 `residential-proxy`·`urnetwork`·`vless`·`sing-box`·`agent-skill` `[확인·1차·GitHub API·저장소]`.
- **X 게시물 수치(스냅샷):** 조회 292,865 · 좋아요 1,093 · 북마크 2,093 · 답글 83 · 재게시 89 · 인용 10 · 작성자 팔로워 13,247 `[확인·2차·fxtwitter]`.
- **아티클 자기보고 수치:** 10여 개국 · 한 달 이상 · 일본선 IPPure 0점 · 한국선 6~8점 · 캐나다선 12 Mbps 이상 · *"以前一个月几十刀买静态 IP"* — **전부 작성자 자기보고** `[확인·2차·자기보고]`.
- **3층 구조(README):** 클라이언트(FlClash/sing-box) → **중계 진입층**(무료 PaaS의 VLESS-over-WS) → **가정용 출구층**(URnetwork 무료 · 1계정 1출구) + 데이터센터 예비층(속도 경쟁용, *"绝不登账号"*) `[확인·1차·README]`.
- **4중 판정 — 문서마다 구성이 다르다:** ⑴ 아티클·README 표는 **IPPure·Scamalytics·IP2Location·Cloudflare 계수**(+«真人比例») `[확인·2차·원문]`/`[확인·1차·README]` ⑵ SKILL·acceptance-checklist의 «4문»은 **ip-api·IP2Location·Scamalytics·IPPure** `[확인·1차·SKILL.md]`.
- **4단 티어 — 기준도 세 벌:** 아티클·README **珍藏 IPPure ≤10 · 合格 ≤20 · 扩容 ≤35 · 超低端 ≤50** `[확인·1차·README]` ↔ SKILL 이름 규칙 **珍藏 = IPPure ≤2** `[확인·1차·SKILL.md]` ↔ 코드(`make_auto_best_yaml.py`·`rescreen2.py`) **≤3이면 珍藏 아니면 合格(2단)** `[확인·1차·코드]`.
- **구독 3그룹:** 速度优先(자동 측정 선택) · 账号优选(合格 이상만 + **fallback `REJECT`**) · 全部家宽(수동 선택) `[확인·1차·README]`. **구독 생성 검증문:** 계정 그룹에 DIRECT·데이터센터 구성원이 섞이면 **그 배포를 거부하고 이전 판 유지** `[확인·1차·README]`.
- **측정 규율(README):** 측정 전 **경로 헬스체크** · 전 경로 불통이면 **판정 중단** · **판정 타임아웃 6초**(3초는 가정용 링크 오살) · **속도 판정 25MB**(5MB는 2~4 Mbps로 과소평가, 25MB에서 13~18 Mbps) · **죽음 판정은 직접+Tor 두 경로** · **서버 측 지연은 폰의 3~4배** → 최종 판정은 실기기 · **IPPure 0점 오살 버그**(`fraud_score or 99` → `.get(..., 99)`) `[확인·1차·README·SKILL.md]`.
- **순찰 주기:** 출구 30분 · 진입 10분(루트 경로만) · 바인딩 1시간 · `CONFIG_URL` 갱신 5분 `[확인·1차·README·relay-entry/index.js]`.
- **relay-entry 실제 사고 기록(주석):** ⑴ «루트는 200인데 WS는 전부 타임아웃»으로 쐐기 → 재배포만이 복구 ⑵ «5~6초 다이얼이 1/3만 성공»이 **50분** 지속 — 매 성공이 연속 실패 카운터를 0으로 되돌려 감시가 못 봄 → **슬라이딩 창** 추가(**8분 창·10회 이상·성공률 ≤10%** severe, **20분 창·15회 이상·성공률 ≤30% + 느린/실패 ≥75%** degraded) ⑶ **거절(refusal)은 «업스트림 생존» 증거라 카운터를 올리지 않는다** ⑷ 헤지 다이얼·웜 풀·최소 가동 시간 게이트 `[확인·1차·relay-entry/index.js]`.
- **URnetwork 무료 티어(공식 문서):** **30 GiB/일**(00:00 UTC 리셋, 이월 없음) · **동시 2기기** · **Hosted HTTPS proxy 1 active**(Pro는 20) · Pro **$5/월 또는 $40/년** `[확인·1차·공식 문서]`.
- **URnetwork 약관(2026-11-13):** §1.a *"download, install, and use the Application for your **personal use**"* · §2.e *"rent, lease, lend, sell, sublicense, assign, distribute, publish, transfer, or otherwise make available the Application, or **any features or functionality** of the Application, to any third party for any reason, **including by making the Application available on a network where it is capable of being accessed by more than one device at any time**"* · §9 Lawful Use(제3자 네트워크는 권한 있는 것만) · §20 위반 시 종료 `[확인·1차·약관]`.
- **원문 내부 충돌:** *"不伪造身份…不用随机信息填注册表单"* ↔ *"域名能无数邮箱一直注册，我弄了十多个域名邮箱十多个槽位"* — 같은 글에서 **신원 실명 원칙**과 **도메인 이메일 다계정**을 함께 쓴다 `[확인·2차·원문]`.

## 냉정 메모

- **«사업»으로 만들 수 있는 것과 없는 것이 갈린다.** 프록시·구독 재판매는 **약관 §2.e가 직접 금지**하고, 무료 티어는 **1계정 1출구**다. «무료 IP로 프록시 장사»는 우리 사업안에서 제외 — 위험이 아니라 **조항**이다 `[확인·1차·약관]`.
- **가져올 값은 IP가 아니라 «게이트 문법»이다:** 등급마다 용도 · **fail-closed** · **측정 실패는 중단(후보를 죽이지 않음)** · **성공률 창으로 재시작** · **이전 정상판 유지**.
- **«4중 검증»을 그대로 인용하면 안 된다** — 같은 레포에서 구성이 두 벌, 등급 기준이 세 벌이다. **우리 기준은 한 곳에 적고 코드가 그 한 곳을 읽게** 해야 한다.
- **차단 회피 도구는 코드에 들어오면 재사용된다** — `rescreen2.py`가 Scamalytics·Ping0를 `solve_cloudflare=True`로 여는 부분은 우리 코드에 넣지 않는다 `[확인·1차·코드]`.
- **«0원»의 조건:** 무료 PaaS는 상시 744시간에 못 미치는 **450시간/월** 급이 흔하고 **5GB/월** 상한이 있다. 원문도 **진입 5개를 같은 플랫폼**에 올렸다가 **같은 날 무료 대역폭 소진으로 5개가 함께 멈춘** 사고를 적는다 `[확인·2차·원문]`. → **현금 0 · 시간·주의력 > 0**.
- **우리 실행 0건** — 레포 코드 복사·실행·계정·설치·결제·배포·외부 발송 **0** `[미측정]`.

## 판정 메모 (2026-12-18 · 유진 님 지시로 같은 세션 승격)

- **판정: 승격** → [[R-residential-ip-gate-pattern-20261218]] 신설. **리서치 + 인프라 패턴 판정 `[설계]`** · 새 모듈·가격·티어·게이트 0건 · **0원**.
- **3조건:** ⑴ 실행 가치 — «fail-closed·측정 분리·창 기반 재시작»이 [[M-b2b-reels]] 해외 테스트 채널·[[M-agent-loop-graph]] V3 «미측정» 규칙과 바로 연결된다 ⑵ 근거 — 저장소 직접 열람 + 약관·공식 문서 대조 + 아티클 28문단 ⑶ 중복 아님 — 기존 IP·프록시 노트 없음(볼트 최초).
- **연결:** [[00-raw-inbox]] · [[R-residential-ip-gate-pattern-20261218]] · [[M-b2b-reels]] · [[M-agent-loop-graph]]
