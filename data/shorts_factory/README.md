# 🏭 숏폼 공장 (Shorts Factory) — 중국 영상 수집 + 재가공 스택

- **발행:** Pickle (피클) · 2026-11-17 KST
- **대상:** PC Claude (Claude Code, Windows) · 유진 님 Mac (M1 Pro 16GB) · Grok Bot
- **지시:** 유진 님 — "중국 쪽 최신판 그거 갖고 오면 되잖아 / 우리 처음에 같이 넣으면 되잖아"
- **연결 사업:** 빈티지 수즈키(`data/vintage_suzuki/`) — 상품 홍보 숏폼 제작 + 중국 레트로 오피스/데스크테리어 키워드 수집
- **실행 태스크:** `tasks/inbox/TASK-20261117-001.md`

---

## 0. 한 줄 요약

무료·오픈소스 3종을 역할이 겹치지 않게 나눠 깐다. **수집은 `Douyin_TikTok_Download_API`(이하 DTK) + `MediaCrawler`, 재가공(번역·자막·세로 렌더)은 `OpenCreator`(구 KrillinAI)**. 유진 님 사업(빈티지 수즈키)은 이 스택의 **출력물 소비자**로 붙는다: 중국 데스크테리어 키워드 → 우리 상품 각도 → 본인 촬영본으로 숏폼 제작.

```
[1] 중국·글로벌 수집          [2] 데이터화                  [3] 재가공                  [4] 배포
DTK (URL/ID 단위, 아카이브) ─┐
MediaCrawler (키워드·댓글)  ─┼→ CSV/JSONL + 전사(轉寫) ─→ OpenCreator (번역·더빙·9:16) ─→ 릴스/숏츠/샤오홍슈
                              │                              ↑
                     빈티지 수즈키 322종 소싱 데이터 ─────────┘ (상품 각도·판매가·시대 표기)
```

---

## 1. 스택 3종 — 확인된 사실만

| | `Evil0ctal/Douyin_TikTok_Download_API` | `NanmiCoder/MediaCrawler` | `krillinai/KrillinAI` (= OpenCreator) |
|---|---|---|---|
| 한 줄 | 셀프호스팅 수집 API 서버 (REST + MCP + CLI + 웹콘솔) | 브라우저 자동화 멀티플랫폼 크롤러 | AI 창작 워크스페이스 (다운로드·번역·더빙·세로 렌더) |
| 라이선스 | **Apache-2.0** | **NON-COMMERCIAL LEARNING LICENSE 1.1** (상업 사용 금지 · 대규모 크롤링 금지) | **Apache-2.0** |
| 버전/상태 | v5.1.11 (2026-11-08 릴리스), 커밋 2026-11-14 | 릴리스 태그 없음, 커밋 2026-11-15 | 리포 이름 변경됨(KrillinAI → OpenCreator), 커밋 2026-11-16 |
| 스택 | Python 3.12 · FastAPI · PostgreSQL+TimescaleDB · Redis · React 콘솔 · Go 다운로더 · FunASR 전사 | Python · Playwright / CDP · Node ≥16 | TypeScript · Electron Desktop + Codex CLI 엔진 |
| 플랫폼 | 더우인 · 틱톡 · 빌리빌리 | 샤오홍슈 · 더우인 · 콰이쇼우 · B站 · 웨이보 · 톄바 · 즈후 | 다운로드 10종(유튜브·B站·X·틱톡·인스타·더우인·페이스북·샤오홍슈·핀터레스트·레딧) + 번역 123개 언어 |
| 강점 | **무워터마크**(플랫폼이 이미 공개한 클린 스트림 선택, 제거 작업 아님) · 파싱結果 전부 아카이브 · MCP로 클로드가 직접 호출 · 오프라인 중국어 전사 | 키워드 검색·크리에이터 홈·2차 댓글·**댓글 워드클라우드** | 한국어 자막/더빙 · 세로(9:16) 렌더 · 자막만 번역(SRT) · 숏폼 대본·샤오홍슈 포스트 생성 |
| 약점 | **더우인 키워드 검색 미지원**(게스트 거부, 로그인 답변 미측정) | 로그인 필수(QR/전화/쿠키), Chrome ≥144 CDP 필요, **라이선스가 상업 사용 금지** | 실제 모델 작업에 ChatGPT 로그인 또는 API 키 필요, Docker 미지원(Desktop 또는 소스) |
| 저장소 | https://github.com/Evil0ctal/Douyin_TikTok_Download_API | https://github.com/NanmiCoder/MediaCrawler | https://github.com/krillinai/KrillinAI (→ `/OpenCreator`) |

### 역할이 겹치지 않게 나눈 이유
- **더우인 키워드 검색은 DTK가 못 한다**(README 표: 더우인 키워드 검색 ❌). 그래서 키워드 발굴은 MediaCrawler 담당.
- 반대로 **URL 단위 수집·아카이브·전사·MCP는 MediaCrawler에 없는 기능**이다. 그래서 "링크 하나 정확히 긁기"는 DTK 담당.
- **재가공은 둘 다 못 한다.** 번역·더빙·9:16 렌더는 OpenCreator 담당. (DTK 전사는 **중국어만** 잘한다 — 중국어 음성 → 중국어 텍스트까지가 DTK, 그 텍스트를 한국어로 옮기는 게 OpenCreator. 이 조합이 실제로 가장 깔끔하다.)

---

## 2. 설치 가이드 (여기서 갈라짐)

| 문서 | 누가 | 무엇 |
|---|---|---|
| [`setup-windows.md`](./setup-windows.md) | **PC Claude (Windows)** | Docker Desktop+WSL2 · DTK 수동 compose 설치 · MCP 등록 · OpenCreator Desktop · MediaCrawler |
| [`setup-mac.md`](./setup-mac.md) | 유진 님 Mac (M1 Pro 16GB) | 16GB에서 뭘 켜고 뭘 끄는지 · arm64 이미지 · OpenCreator arm64 Desktop |
| [`pipeline-vintage-suzuki.md`](./pipeline-vintage-suzuki.md) | PC Claude + Grok Bot | 빈티지 수즈키 상품 홍보 숏폼 파이프라인 + 중국 키워드 수집 파이프라인 |
| [`scripts/check_env.sh`](./scripts/check_env.sh) · [`scripts/check_env.ps1`](./scripts/check_env.ps1) | 실행 담당 | git/docker/uv/node/ffmpeg/python/Chrome 버전 점검 (설치 전 진단) |
| [`scripts/make_dtk_env.sh`](./scripts/make_dtk_env.sh) | 실행 담당 | DTK `.env` 생성(비밀번호 난수) — 손으로 만들지 말 것 |
| [`keywords/vintage_suzuki_cn_keywords.csv`](./keywords/vintage_suzuki_cn_keywords.csv) | MediaCrawler / DTK | 수즈키 11개 시트에 대응하는 중국어 시드 키워드 (검증 전 초안) |

---

## 3. 어느 기계에서 무엇을 (권장 구성)

| | Windows PC | Mac M1 Pro 16GB |
|---|---|---|
| DTK (Docker) | ✅ **상시 구동 권장.** Docker Desktop + WSL2. 4 vCPU / 8 GiB 권장 + 디스크 15GB 여유 | ⚠️ 가능하지만 16GB에선 빠듯. 컨테이너 상한 합계 ~8 GiB + macOS + AE/PR 작업 → 동시 사용 비권장 |
| OpenCreator | ✅ Desktop(Windows x64) — 설치형이라 Node/pnpm 불필요 | ✅ Desktop(macOS Apple Silicon) — AE/PR 작업과 같은 기계, 이게 맥의 주 용도 |
| MediaCrawler | ⚠️ 계정/쿠키 확보 후에만. Windows는 Chrome CDP 모드 필수 | ⚠️ 동일 |
| 결론 | **수집 서버 + 무거운 번역/렌더 = PC** | **현장 촬영본 편집·디자인 마감 = 맥** |

DTK 실측 요구량(공식 문서 기준, 추정 아님):
- 코어 스택만: 2 GiB(안전 4 GiB) · 이미지 ~4.5 GB · 유휴 메모리 ~295 MiB
- `--profile browser`(더우인/틱톡 게스트 신원 자동 발급): 총 ~8 GiB · 4 vCPU · 이미지 ~6.3 GB (브라우저 컨테이너 자체가 4 GiB 상한을 실제로 씀)
- `--profile transcriber`(중국어 전사): +1 GiB · 2 코어 · 이미지 +1.1 GB · 모델 ~500 MB
- 디스크: ~15 GB 여유 권장

---

## 4. 표준 파이프라인 (Stage)

| Stage | 하는 일 | 도구 | 산출물 | 저장 위치 |
|---|---|---|---|---|
| 0 | 후보 링크·키워드 큐 적재 | 사람 / Grok Bot | `queue.csv`(url, 메모, 목적) | bridge `data/shorts_factory/runs/`(텍스트만) |
| 1 | 링크 파싱·아카이브 | DTK `/api/v1/parse` · `dtk fetch` | JSON 메타(작성자·해시태그·댓글수·카운터 이력) | Postgres(로컬) |
| 2 | 미디어 내려받기 | DTK 다운로더 | 무워터마크 mp4/jpg | **로컬 디스크만** (`D:\shorts\raw\`, 맥 `~/shorts/raw/`) |
| 3 | 중국어 전사 | DTK `transcriber`(FunASR) | 대본 텍스트(.txt) | 로컬 |
| 4 | 한국어화·재가공 | OpenCreator: 자막만 번역 → 더빙 → 세로 렌더 | 9:16 mp4 + srt | 로컬 |
| 5 | 배포 | 수동 업로드 (자동 업로드 금지) | — | — |

원칙: **미디어 원본은 절대 이 레포에 올리지 않는다.** 레포는 지시서·대본·CSV·스크립트·실행일지만 담는다(용량·비밀·저작권 3중 이유).

---

## 5. 빈티지 수즈키 연결 (유진 님 사업)

전체 내용은 [`pipeline-vintage-suzuki.md`](./pipeline-vintage-suzuki.md). 요점 3개:

1. **키워드 수집** — MediaCrawler로 샤오홍슈·더우인에서 `复古收纳 / 桌面布置 / 老式电话 / 复古键盘 / 中古好物` 등을 검색해 **조회수·댓글수 상위 포맷**을 뽑는다. 산출물은 `runs/YYYY-MM-DD_keywords.csv`(키워드, 플랫폼, 노출 상위 제목, 평균 좋아요, 우리 시트 매핑).
2. **상품 각도 변환** — 상위 포맷을 우리 322종 소싱 시트(`베이지_몰디드플라스틱_가구_소품_100선`, `IBM_파일케이스_27선`, `근과거_문서도구_25선`, `일본_유럽_사무용품_50선` 등 11개 시트)에 매핑해 홍보 각도 10개를 만든다.
3. **제작** — **유진 님이 직접 찍은 상품 사진·영상**만 소스로 쓴다. OpenCreator `Short Video Script`(플랫폼·길이·톤 지정) → 세로 렌더 + 한국어 자막 → 수동 업로드.

> 남의 영상을 다운로드해 우리 계정에 올리는 것은 저작권 침해다. DTK·MediaCrawler 산출물은 **참고·분석용**으로만 쓰고, 게시물 소스는 본인 촬영본으로 한정한다. 이 선은 협상 대상이 아니다.

---

## 6. 리스크·약관 (읽고 시작할 것)

| 리스크 | 사실 | 대응 |
|---|---|---|
| **MediaCrawler 라이선스** | NON-COMMERCIAL LEARNING LICENSE 1.1 — "학습·연구 목적 한정, 저작권자 서면 동의 없이 상업적 사용 금지, 대규모 크롤링 금지" | 사업 홍보 기획의 **데이터 근거**로 쓰려면 리스크 판단 필요. 상업 파이프라인 본체는 Apache-2.0인 **DTK**로 구성하고, MediaCrawler는 조사·학습 범위로 좁힌다 |
| 플랫폼 약관 | 더우인·샤오홍슈·틱톡 모두 자동 수집을 약관에서 제한 | 계정당 요청 최소화(MediaCrawler 기본 `CRAWLER_MAX_SLEEP_SEC=2`, `MAX_CONCURRENCY_NUM=1`, `CRAWLER_MAX_NOTES_COUNT=15`를 **올리지 않는다**) |
| 계정 정지 | DTK 문서: "데이터를 읽는 것만으로 밴되는 일은 드물지만 배제할 수 없다" | 수집 전용 계정 사용. 유진 님 개인 계정 쿠키는 가급적 넣지 않는다 |
| 저작권 | 다운로드 ≠ 사용 허락 | 참고·분석만. 게시물은 본인 촬영본 |
| 워터마크 | DTK는 "제거"가 아니라 **플랫폼이 이미 공개한 클린 스트림 선택** | 이 표현 그대로 이해할 것. 크랙·리패키징 아님 |
| 개인정보 | 댓글 수집 시 작성자 닉네임·ID·프로필이 저장됨 | 저장 최소화, 외부 재배포·DB 공유 금지 |
| 광고 표기 | 상품 홍보물의 연도·제조사·소재 표기는 사실이어야 함(표시광고법) | 수즈키 시트의 `시대/제조사/모델명` 원문만 사용. 수치·희소성 지어내지 않는다 |
| 자동 업로드 | 플랫폼 스팸 정책 — 고빈도 자동 업로드는 계정 정지 | 업로드는 수동. 간격·개수는 사람이 정한다 |
| 비밀값 | 쿠키·API 키·DB 비밀번호 | 레포 커밋 금지(AGENTS.md 규칙 4). `.env`는 로컬, `.gitignore` 확인 |

---

## 7. 검증 체크리스트 (설치 끝났다고 말하기 전에)

- [ ] `docker compose -p dtk -f docker/compose.yml ps` — api/worker/postgres/redis 모두 healthy
- [ ] `docker compose -p dtk -f docker/compose.yml exec api dtk diagnose` — 6단계 통과
- [ ] 콘솔 `http://127.0.0.1:8000` 로그인 + API 키 발급(`dtk_...`는 **한 번만** 표시됨)
- [ ] `dtk fetch "<더우인 또는 B站 링크 1개>"` 로 실제 1건 파싱
- [ ] MCP 등록 후 클로드에서 `parse_url` 1회 호출 성공
- [ ] (선택) 전사: 3분 내외 더우인 영상 1건 → 중국어 텍스트 추출
- [ ] OpenCreator Desktop 실행 → Codex 로그인 → 30초 클립 1건 한국어 자막 + 9:16 렌더 성공
- [ ] MediaCrawler: `uv run main.py --help` 동작 (실제 크롤링은 계정 확보 후)

---

## 8. 다음 할 일

1. **PC Claude:** `tasks/inbox/TASK-20261117-001.md` 실행 → 결과를 `data/shorts_factory/runs/2026-11-17.md`에 기록하고 `tasks/done/`으로 이동.
2. **유진 님 결정 필요:** ① 샤오홍슈/더우인 계정 확보 여부(없으면 MediaCrawler 단계 보류, DTK+B站 키워드로 대체) ② 상품 촬영본 위치(폴더 경로) ③ 첫 숏폼 3편에 쓸 상품 3종.
3. **Grok Bot:** 수집된 중국 상위 포맷 → 한국어 카피·스레드/X 배포 문안.
