---
type: raw
status: promoted
promoted_to: R-reel-replica-and-instagram-hooks-20261218
promoted_at: 2026-12-18
topic: reel-replica-hooks
source: https://github.com/JuneYaooo/rea-video (Apache-2.0 · GitHub API + raw 문서 16개 · shallow clone HTTP 413) · https://github.com/hiwise/qm-muse-skill (MIT · commit `3544c4f` · 8파일 열람) · https://x.com/lwssfxhj/status/2133625488367382956 (x read · 2026-12-18 03:08 KST) · https://www.instagram.com/reel/DhEOkgfzaYC/ (@reels.go.hard · Dreamina MCP·CLI 광고 릴스 · 2026-12-18 07:4x KST 브라우저 열람) · https://www.instagram.com/reel/DgwmaQXCat-/ (@eomneun.zip · «성수 사랑의 모텔 불륜 팝업 (2026.12.32~)» · 좋아요 4.9천) · 유진 님 «ㅇ» 2026-12-18 08:15 KST
promote_to: R-reel-replica-and-instagram-hooks-20261218
module: reels
created: 2026-12-18
tags: [raw, reels, rea-video, ai-video-replica, video-replica, instagram, hook-format, comment-dm, 20261218]
---

# 2026-12-18 — 참고 릴스 «분해 → 복제» 2단(rea-video · ai-video-replica) + 인스타 후킹 포맷 2종 — bridge 반영 요청 (유진 님 «ㅇ»)

## 원문 취지 (정제 전 · 요약)

- 유진 님이 **2026-12-18 03:08 KST** X 링크(`@lwssfxhj` 小洛~(努力赚钱) · `https://x.com/lwssfxhj/status/2133625488367382956` · 조회 3,606 · 좋아요 42 · 리포스트 5 · 답글 9)를 보냈다. 게시물은 **«Muse를 전자동 백만 대박 영상 복제기로 만드는 법»** 이라며 2개 오픈소스 스킬 조합을 제안한다 `[확인·2차·X API 스냅샷]`.
  - 01 **rea-video**(拆片): *\"自动拆解原视频，切分镜头、分离音轨、分析运镜和节奏，生成完整的分镜表和复刻方案\"* → `https://github.com/JuneYaooo/rea-video`
  - 02 **ai-video-replica**(出片): *\"锁定角色形象、生成分镜提示词、逐镜生成视频、自动拼接成片，最后抽帧检查成片质量\"* → `https://github.com/hiwise/qm-muse-skill`
  - 설치·실행 예시는 Muse에 «帮我安装并配置 … 里的 rea-video 和 ai-video-replica, 按照先拆解、后复刻的顺序, 串联成完整的自动化工作流» / «帮我复刻这条视频, 保留原视频的运镜、分镜和节奏, 将主角替换成我提供的角色, 重新生成视频并完成剪辑» 를 던지라고 적는다.
- 같은 날 오전 유진 님이 브라우저로 본 인스타 릴스 2편(메인 에이전트가 열람)이 함께 승인 대상이 됐다 — ① `@eomneun.zip`(«없는.zip») 가상 AI 팝업 릴스 ② `@reels.go.hard` Dreamina MCP·CLI 유료 광고 릴스(병맛 15초 → 제작기 → 댓글 키워드 DM) `[확인·열람·브라우저]`.

## 확인한 사실 (같은 날 · 직접 열람)

- **`JuneYaooo/rea-video`** `[확인·1차·GitHub API/저장소]`: **Apache-2.0**(NOTICE © 2026 JuneYaooo) · 생성 2026-10-29 16:15Z · 마지막 푸시 2026-12-17 15:21Z · **★19,868 · 포크 2,808 · 오픈 이슈 6 · 릴리스 v0.1.0(2026-11-11) · Python** · 홈페이지 `reavideo.ai` · main 트리 **파일 952개**(py 74 · md 65 · 미디어 791) ≈ **80.9 MB** · 최신 커밋 `f306951`(2026-12-17 15:21:31Z) · 이 컨테이너에서 `git clone --depth 1`은 **HTTP 413** 실패 → GitHub API 트리 + raw 문서 16개로 확인.
- **`rea-video`가 하는 일** `[확인·1차·README·SKILL.md]`: 영상 1편을 컷 단위로 뜯어 **11종 제작 방식**(실제 촬영·영화 클립·AI 영상·디지털 휴먼·3D 렌더·2D 애니메이션·스톱모션·코드 템플릿·화면 녹화·정지 팬줌·정지)으로 판정 · AI 가공(얼굴 교체·립싱크·스타일·의상·배경) · 오버레이(자막 SRT/ASS·타이포·스티커·PiP) · 실제素材 vs 참고 이미지 · 사운드(사람/TTS · BGM BPM·조성 · 효과음 시간) · 실사 촬영 계획(조명 12세트·장비) · 복제 계획. 산출: `report.html/md` + **`VIDEO.md`**(에이전트용 층별 패키지 · 카드 약 2k 토큰) + `breakdown.json` + `storyboard.jpg` + `shots/` + `stems/` + `packaging/` + `sfx/`.
- **의존성·명령** `[확인·1차·pyproject.toml/docs]`: Python ≥3.10 · ffmpeg · numpy · opencv-python-headless · Pillow · PyYAML · videomd>=1.2 · onnxruntime · 선택 `[ocr]`(rapidocr)·`[asr]`(sherpa-onnx SenseVoice 中英日韩粤) · 첫 실행 모델 다운로드(보컬/음악 약 67 MB · 효과음 약 149 MB · ASR 약 160 MB · 한국어 OCR PP-OCRv5 약 14 MB) · `memory` → `survey` → `decompose --lang en --ocr-lang ko` → `summary` → `review`/`apply-review` → `plan`/`models`/`remake-run`/`drive`/`code-remake` · VLM 선택(Gemini/Doubao · 없으면 에이전트가 프레임 3장씩 직접 검수) · 리포트 언어 `--lang zh|en` 뿐(한국어 리포트 없음) · 자동 생성은 별도 `capsule-cinema` + `--dry-run` 뒤 확인 후 유료.
- **정확도(저자 자체 평가셋)** `[확인·1차·eval/RESULTS.md]`: 도구만 98.3%(튜닝 15편) · 99.6%(holdout 9편·규칙 일부 조정 후라 완전 독립 아님) · 98.9%(holdout2 7편) · 위챗 재압축 10편 88.6% / +Gemini VLM 99.6% / +에이전트 그림 검수 100% · 처음 보는 抖音 带货 2편 46.4%→97.5% · 影视混剪 도구만 15.8% · **우리 영상 보장 아님**.
- **`hiwise/qm-muse-skill`** `[확인·1차·저장소]`: **MIT**(© 2026 hiwise) · 단, `skills/rea-video/SKILL.md`는 업스트림 `JuneYaooo/rea-video`(Apache-2.0) 스킬의 적응본 → 두 고지 유지 · 생성/푸시 2026-12-17 06:06Z/06:26Z · **커밋 1개 `3544c4f`**(Qiming) · ★10 · 포크 2 · size 20 KB · **파일 8개** · README 57줄 + `ai-video-replica` 115줄 + `rea-video` 132줄 + `volcengine-doubao` 50줄 + `scripts/doubao-audio` 125줄 = 479줄.
- **`ai-video-replica`** `[확인·1차·SKILL.md]`: **코드 0줄 · 절차 + 검수 규범 115줄.** 의존: *\"任意支持参考图/文生视频的模型或平台均可…不绑定具体厂商\"* + ffmpeg/ffprobe. 저장소 이름은 muse지만 **스킬 본문에 Muse 언급 0건**. 규칙: 규격(길이·화면비·fps·소리·워터마크) 먼저 잠금 · 定妆图(모도) 고정 · 절대 수치 카메라(예: 드론 20~30 m·45° 아래) · «더 빠르게»는 동작 빈도·지면 흐름으로 번역하고 속도선 금지 · 프롬프트 축자 아카이브(날짜·배치) · 연속성 표(소품 수·동작 시작/끝·광원) · 첫 컷은 세계를 먼저 · 컷마다 시작·중간·끝 3프레임 추출 검수 · 완료 상태 고정 · 유성은 문장 끝 0.10초 이내(에너지 포락선) · 압축 민감 효과는 플랫폼 비트레이트로 압축 시뮬레이션 · 무음 마스터(`-an`)와 업로드판(영상 복사+무음 AAC) 분리 · 파일명 규격 라벨 · *\"复刻的是同款新拍版，不是原片翻拷\"*.
- **`volcengine-doubao`** `[확인·1차·SKILL.md]`: 豆包语音 `seed-audio-1.0` · 1회 최대 **120초** · 프롬프트 ≤3,000자 · 자막 타임스탬프 · 참고 음성 복제 ≤30초·≤10MB · **음성 길이만큼 과금**(H4 밖) · `VOLCENGINE_API_KEY` 환경변수만 · 한국어 품질 `[미확인]`.
- **인스타 ① `@eomneun.zip`** `[확인·열람·브라우저]`: `https://www.instagram.com/reel/DgwmaQXCat-/` · «성수 사랑의 모텔 불륜 팝업 (2026.12.32~)» · **좋아요 4.9천** · 댓글 *\"진짠줄 알고 가볼 뻔\"* · *\"위치 알려주세요\"* · *\"진짜 있으면 재밌을듯\"* + 친구 태그 릴레이 — 실물 공간·재고 **0원** 상태에서 AI 가상 팝업 릴스로 가보고 싶다는 반응을 만든 사례.
- **인스타 ② `@reels.go.hard`** `[확인·열람·브라우저]`: `https://www.instagram.com/reel/DhEOkgfzaYC/` · 열람 시점 **약 30분 전** 올라온 **Dreamina MCP·CLI 유료 광고 릴스** · ① 앞단 **15초 병맛·막장 상황극**(«결혼식장에서 포도 장모한테 뺨 맞음» 식) → 댓글 *\"ㅈㄴ 이게뭐지\"* · *\"진짜 흥미롭다\"* ② 본문 **제작기**(«우리 에이전트(MCP·CLI)가 제품 3개(탕후루·립스틱·이어폰)로 한 번에 찍어낸 것») ③ 댓글 **키워드(`Dreamina` 등) → 자동 DM** → 대기명단·문의·결제 링크.

## 냉정 메모

- X 게시물의 *\"百万爆款\"* · *\"자동\"* · *\"Muse\"* 는 **게시자의 활용 제안**이고 저장소 실물과 다르다 — `ai-video-replica`는 **코드 0줄의 절차 문서** · **Muse 전용 코드 없음** · 자동 생성은 별도 저장소·유료.
- `qm-muse-skill`은 **하루 된 저장소**(커밋 1 · ★10) → 파일럿 후보. `rea-video` 정확도는 **저자 자체 평가셋**(중국어권 플랫폼 영상 중심 · holdout 일부 독립 아님) → **한국어 숏폼 미측정**.
- **허위 장소 오인 유도 금지** — 가상 팝업은 «가상 컨셉 / AI 시안» 명시. **타인 저작물·초상·상표·워터마크 도용 금지** — 구조·리듬만. **댓글 키워드 자동 DM = 외부 발송(H1) · 약관 `[미확인]`**.

## 판정 메모 (2026-12-18 · 유진 님 «ㅇ» 승인 세션)

- **판정: 승격** → [[R-reel-replica-and-instagram-hooks-20261218]] 신설. **리서치 + 도입 위치 `[설계]`** · 새 모듈·가격·티어·게이트 0건 · 설치·계정·결제·게시·외부 발송 0건 · **0원**.
- **3조건:** ⑴ 실행 가치 — [[M-b2b-reels]] 「참고 릴스 분해·복제 2단」 + 「인스타 후킹 포맷 2종」 절이 **바로 붙는다**([[R-muse-ugc-7step-pipeline-20261218]] 옆자리) ⑵ 근거 — `rea-video` GitHub API·raw 문서 16개 + `qm-muse-skill` 8파일 전부 + X `x read` + 인스타 2편 브라우저 열람 ⑶ 중복 아님 — 기존 볼트에 `rea-video`·`ai-video-replica`·두 계정 언급 0건 `[확인·1차·저장소]`.
- **연결:** [[00-raw-inbox]] · [[M-b2b-reels]] · [[R-reel-replica-and-instagram-hooks-20261218]] · [[R-muse-ugc-7step-pipeline-20261218]] · [[R-lowcost-ai-video-pipeline-20261216]] · [[R-code-motion-pipeline-20261123]] · [[R-ugc-geo-arbitrage-20261210]]
