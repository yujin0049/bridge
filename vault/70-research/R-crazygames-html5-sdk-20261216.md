---
type: research
status: active
module: 3d
tags: [research, crazygames, html5, web-game, sdk, ads, side-income, global, platform-terms, 20261216]
source: CrazyGames Developer Portal Terms and Conditions (Last updated 2026-04-14) https://files.crazygames.com/documents/developer_terms_20260414.pdf · CrazyGames Docs https://docs.crazygames.com/ (Introduction · Requirements intro · Technical · Advertisement · Game · Game covers · Payouts · Basic Launch metrics · FAQ) · 유진 님 공유 글(2026-12-16 14:55 KST)
created: 2026-12-16
---

# R-crazygames-html5-sdk-20261216 — CrazyGames HTML5 미니게임 SDK 부업: «등록비 0원»은 맞고 «3분 날먹»은 아니다

> **계기:** 유진 님이 **2026-12-16 14:55~14:56** 해외 웹게임 포털 CrazyGames HTML5 미니게임 SDK 부업 글을 보내고 **"사업에 추가"** 라고 지시했다. 원문은 [[2026-12-16-crazygames-html5-sdk]]에 그대로 남겼고, 이 노트는 공식 약관·문서로 팩트체크한 결과다.
> **성격:** **트랙 후보(모듈 신설 전)**. 계정·제출·게시 **0건** · 지출 **0원** · 유진 님 승인 전에는 계정도 만들지 않는다(H1). `[설계]`

## 1. 한 줄 판정

- **사실인 것** `[확인·1차·공식]`: 등록비 **0원**, 한국인 제한 조항 없음(대금은 Tipalti 경유 — 국가별로 Wire·ACH·eCheck·PayPal 중 가능한 방법), 최소 지급 **€100** 미달 시 이월, Full Launch 후 **2개월간 웹 독점 옵션 시 보상 +50%**(Terms 5.5조), 약관상 **NET 60**이나 문서상 실무 목표 **익월 10일경**.
- **사실이 아닌 것 / 빠진 것**: *"3분짜리 AI 게임 하나로 매달 유로 정산"* — CrazyGames는 **Basic Launch(수익화 꺼짐) → Full Launch(수익 배분 시작)** 2단계이고, Full Launch는 **수동 QA·기술 요건·독창성**을 통과해야 한다. **Basic Launch만 통과하면 수익은 0원** `[확인·1차·공식]`.
- **고정 %는 공개돼 있지 않다** `[확인·1차·공식]`: Terms 5.4조는 보상이 **월별로** 트래픽 수·게임 내 광고 성과·광고주 관심에 따라 계산된다고만 정한다. "수익 배분 X%"라는 숫자를 쓰지 않는다.

## 2. 공식 약관 — Developer Portal Terms and Conditions (Last updated 2026-04-14)

| 조항 | 내용 | 태그 |
|---|---|---|
| 5.3 Developer Compensation | 보상 지급 조건: **Full Launch**로 출시 + ⑴ 다른 브라우저 게임 플랫폼·포털 브랜딩 없음 ⑵ Maxflow SDK 통합(광고 활성) 및 최신 SDK 유지 ⑶ SDK 외 광고 없음 ⑷ 기존 게임과 구별되는 **독창성**(게임·전체 에셋). 하나라도 미충족이면 수락돼도 **보상 0** | `[확인·1차·공식]` |
| 5.4 Amount of Compensation | 월별 계산 — ⑴ 포털에서 게임을 찾은 유저 수(인기도) ⑵ 게임 내 광고 성과·광고주 관심. **비율(%)은 미공개** | `[확인·1차·공식]` |
| 5.5 Time-based exclusivity | **Full Launch 날짜부터 2개월** 동안 포털(브라우저 게임 웹사이트)에서만 독점 제공 + Maxflow 호스팅 → **Compensation +50%**(그 2개월만). **Steam·Apple App Store·Google Play는 브라우저 게임 웹사이트로 보지 않는다**. 위반 판단은 Maxflow 재량(이의 증거 제출 가능) | `[확인·1차·공식]` |
| 5.6 Payment Terms | 청구서(invoice) 날짜로부터 **30일** 지급 명시. 다만 광고주→Maxflow 지급은 **월말 후 30~90일**. 광고주 미지급 시 상계 가능. **€100 미만은 다음 달로 이월**. VAT 포함 | `[확인·1차·공식]` |
| Docs · Payouts | Tipalti 경유 월별 지급. Wire·Direct Deposit/ACH·eCheck·PayPal(국가·현지 규제에 따라 상이). 최소 **€100**. **"NET 60 약관이지만 더 빨리 — 보통 익월 10일경 처리 목표(NET 10 in practice)"**. 청구 임계값 €10 | `[확인·1차·공식]` |

- **두 문서가 말이 다르다**: 약관 5.6은 "invoice 후 30일 · 광고주 정산 30~90일", 문서(Payouts)는 "NET 60 · 실무 목표 익월 10일경". **"매달 10일 입금"을 약속으로 쓰지 않는다** `[확인·1차·공식]`.
- **국내 계좌 송금**: Tipalti가 국가별로 제공 방법을 정하고 수수료·최소 금액이 붙을 수 있다. 한국 계좌로 Wire가 실제 되는지는 계정 온보딩 전에는 `[미확인]`. PayPal은 옵션 중 하나로 문서에 있다.

## 3. 2단계 런칭 — Basic Launch vs Full Launch

| 단계 | 기간·규모 | 요건 | 수익화 |
|---|---|---|---|
| **Basic Launch** | 제한된 청중에게 **7~21일** 테스트. **7일 이상 + 500 플레이** 도달 시 종료(500 미달이면 21일 후 자동 종료). **첫 7일 안에 1회 재시작** 가능 | **Basic Implementation** — CrazyGames 전용 통합 없이 기본 QA만. SDK 선택(쓰면 GameplayStart 이벤트 필요) | **광고 비활성 · 수익 배분 없음** `[확인·1차·공식]` |
| **Full Launch** | 전 세계 공개 | **Full Implementation** — SDK 통합·GameplayStart/Stop·음소거·AdBlock 대응·계정 저장 등 + **Full QA(수동 검토)** | 광고 활성·수익 배분 시작 `[확인·1차·공식]` |

- **Full Launch로 올라가는 문**: Basic 기간의 **4개 참여 지표**(평균 플레이 시간·리텐션·플레이 전환·CTR)를 플랫폼 내 다른 게임들과 비교. CTR은 **2026-11-23 이후 시작·재시작한 게임부터** 측정 `[확인·1차·공식]`.
- **구조가 "전부 아니면 새 게임"이다**: 다 통과 → Full Launch 초대 / 일부 통과 → 개선·재요청 / 대부분 미달 → Full Launch 불가, 다시 하려면 **개선판을 새 게임으로 제출** `[확인·1차·공식]`.
- 예외: 멀티플레이 등 큰 유저층이 필요한 게임, 이미 다른 곳에 게시된 게임을 팀이 직접 초대한 경우는 Basic을 건너뛸 수 있다 `[확인·1차·공식]`.

## 4. 기술·제작 요건 (Docs)

| 항목 | 요건 | 태그 |
|---|---|---|
| 초기 다운로드 | **≤ 50MB** (모바일 홈페이지 노출은 **≤ 20MB**). SDK 통합 시 **로딩 시작~첫 `GameplayStart` 이벤트 사이**로 측정 | `[확인·1차·공식]` |
| 전체 파일 | **≤ 250MB** (SDK 미통합 시 전체 ≤ 50MB) · 파일 수 **≤ 1,500** | `[확인·1차·공식]` |
| 외부 호스팅/로드 | QA가 **플레이 진입 시간 ≤ 20초**로 평가 | `[확인·1차·공식]` |
| 진입 | Full: 신규 유저가 **바로 게임플레이로**(불가하면 **최대 1클릭**) | `[확인·1차·공식]` |
| SDK | Full: `GameplayStart`/`GameplayStop`(메뉴·일시정지·레벨 종료 시 stop, 재개 시 start) · 무음 설정 · 애드블록 대응 · HTML5/Unity SDK | `[확인·1차·공식]` |
| 계정 연동(해당 시) | CrazyGames 계정 진행 저장(`Data` 모듈) · username/avatar(`User` 모듈) · 자동 로그인 | `[확인·1차·공식]` |
| 멀티플레이(해당 시) | 룸 정보·초대 링크·즉시 시작·라운드 간 룸 유지·채팅 비활성화 설정 | `[확인·1차·공식]` |
| 인앱결제 | **초대 전용** — Xsolla 경유, Full Implementation 필요 | `[확인·1차·공식]` |
| 커버 이미지 | 3종 필수: 가로 **16:9 1920×1080** · 세로 **2:3 800×1200** · 정사각 **1:1 800×800**. 테두리·게임 제목 외 문구·스토어 로고·저작권 침해 비주얼 금지 | `[확인·1차·공식]` |
| 프리뷰 영상 | **15~20초**(초과분은 20초로 잘림) · **≤ 50MB** · 1080p 가로(16:9)·세로(2:3) **둘 다 필수** · 무음 · 첫 프레임은 커버 이미지 · "Play Now" 문구·커서·로고 전환 금지 | `[확인·1차·공식]` |
| 광고 규칙 | SDK 광고만 허용(비디오·미드게임·보상형·인게임 배너). **게임플레이 중단 금지·기만적 트리거 금지·연속 광고 금지**. 광고 요청 후 `adFinished`/`adError`까지 UI 차단. Basic에서 광고 SDK가 켜져 있으면 **광고 꺼진 상태에서 멈추지 않는지** 검수하고, **효과 없는 보상형 버튼이 있으면 반려** | `[확인·1차·공식]` |
| 품질 | 기본 시각·기능 QA · **PEGI 12** · 물리 일관성(144/165Hz 모니터에서도) · 원활한 성능 · **독창성**(게임 이름·에셋·전체 콘텐츠) · 비준수 반복 제출은 향후 제출 제한 가능 | `[확인·1차·공식]` |
| 제출물 | 게임 설명·조작법 메타데이터 + 게임 커버(이미지·영상) | `[확인·1차·공식]` |

- **Basic Launch 가이드의 상위권 기준** `[확인·1차·공식]`: 1분 이상 플레이 전환 **80%+** · 로딩 **10초 미만** · 빌드 **20MB 미만** — "상위권은 이런 값"이라는 안내이고 합격선 수치가 아니다.
- **게임 검토는 사람이 한다**: Docs 첫 화면 *"All game submissions are carefully reviewed by our QA team"* `[확인·1차·공식]`.

## 5. 냉정 리스크 — 왜 "AI 3분 날먹"은 안 되는가

1. **Basic은 수익 0** — 광고가 꺼진다. 돈은 Full Launch부터다(§3). "올리고 SDK만 붙이면 매달 정산"은 **Full Launch를 전제로 한 문장**이다.
2. **Basic 관문이 7일~21일 + 500 플레이** — 그리고 4개 지표 벤치마크를 통과해야 Full Launch 후보다. 대부분 미달이면 **새 게임으로 다시** 내야 한다.
3. **수동 QA + 독창성** — "기존 게임과 명확히 구분되는 독창성·그래픽·사운드 일관성·커버·트레일러"는 사람이 본다. AI로 뽑은 흔한 장르 클론은 여기서 막힌다.
4. **엔지니어링 요건이 만만치 않다** — 사이즈 예산(초기 50MB·모바일 홈 20MB·전체 250MB·1,500파일)·GameplayStart/Stop·무음·AdBlock·광고 UI 차단·프리뷰 영상 2종·커버 3종. `[확인·1차·공식]`
5. **수익이 예측 불가** — 비율(%) 비공개, 트래픽·광고 성과·광고주 수요에 달려 있다. **최소 €100 이월**, 약관상 NET 60(문서상 목표 익월 10일경). "매달 국내 계좌로 바로"는 과장이다.
6. **2개월 독점 +50%는 양날** — Full Launch 후 2개월간 **다른 브라우저 게임 웹사이트 게시 금지**(Steam·앱스토어는 제외). 2개월만 보너스. 다른 포털에도 동시에 올릴 계획이면 독점은 손실이 될 수 있다. `[확인·1차·공식]`

## 6. 우리 환경(유진 님) 조립 안 `[설계]`

- **전제:** "3분 양산형"이 아니라 **퀄리티 1종**. 이미 가진 도구 — **Blender 로우폴리 에셋 · AE/Premiere 트레일러 · Three.js/HTML5 · Claude Code/Grok** — 로 **단일 웹게임 1종**을 제작해 SDK 연동 후 Full Launch 도전. **개발비 0원**(현재 도구만 사용), 글로벌 트래픽 테스트 겸 패시브 유로 수익 시도. `[설계]`
- **단계** `[설계]`:
  1. 기획·프로토타입 — 웹에서 즉시 플레이되는 코어 루프 1개(20초 안에 첫 플레이, 20MB 미만 목표). 장르는 후보를 좁혀 **유진 님이 결정**한다. `[설계]`
  2. 에셋·사운드 — Blender 로우폴리 + 자체 제작 사운드(라이선스 확인). **타사 에셋·저작권 비주얼 금지**.
  3. SDK 연동 — `GameplayStart/Stop`, 음소거, 광고 이벤트(`adFinished`/`adError` UI 차단), AdBlock 대응.
  4. 커버·트레일러 — 3종 커버 + 16:9·2:3 1080p 프리뷰 영상 15~20초(AE/Premiere). `[설계]`
  5. **제출·게시 = H1** — 계정 생성·게시는 유진 님 승인 뒤. 제출 전 QA 툴로 요건 자가 점검.
  6. Basic 7~21일 지표 확인 → Full Launch 초대 시 Full Implementation 제출.
- **하지 않는 것**: AI 3분 양산·다중 계정·어뷰징(자동 플레이·광고 클릭 유도) · 기존 게임 에셋 복제 · 외부 광고 · 수익을 약속하는 문구.
- **이 트랙이 붙는 자리**: [[M-3d-minitool]](웹 미니툴·게임 제작 역량 → 트래픽·리드) · [[M-b2b-reels]](트레일러·릴스 제작) · [[M-agent-loop-graph]](제작·검수의 V0~V5).

## 7. 미확인 · 다음 확인

- **보상 비율(%)** — 공개 안 됨 `[미확인]`. **우리 게임 성과 0건** `[미측정]`.
- **한국에서 Tipalti 지급 수단**(Wire/ACH/PayPal 중 실제 가용·수수료) — 계정 온보딩 전 `[미확인]`.
- **해외 소득 세무 처리**(부가세·종합소득) — 세무사 확인 전 단정 금지 `[미확인]`.
- **장르·아이디어·제작 기간** — 미정 `[설계]`. 첫 행동은 유진 님 승인(제작·계정·게시).
- **2026-12-16 기준 Terms·Docs 직접 열람 확인**. 이후 약관 변경은 재확인.

## 8. 연결

- **모듈:** [[M-3d-minitool]] · [[M-b2b-reels]] · [[M-agent-loop-graph]]
- **원문:** [[2026-12-16-crazygames-html5-sdk]] (promoted)
- **가격·계약:** [[O-pricing-2026Q4]] · [[O-contract-clauses]]
- **공식 출처:** CrazyGames Developer Portal Terms and Conditions (Last updated 2026-04-14) `files.crazygames.com/documents/developer_terms_20260414.pdf` · CrazyGames Docs `docs.crazygames.com` (Introduction, Requirements intro, Technical, Advertisement, Game, Game covers, Payouts, Basic Launch metrics, FAQ)
- **관련 리서치:** [[R-ugc-geo-arbitrage-20261210]](출구 다중화) · [[R-20261121-master-synthesis]]
