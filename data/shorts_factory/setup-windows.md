# 🪟 Windows PC 세팅 (PC Claude 실행용)

대상: `C:\Users\User\bridge` 클론이 있는 Windows PC. **PowerShell 또는 Git Bash**에서 진행.
DTK(Docker) + OpenCreator Desktop + (선택) MediaCrawler 순서다.

> ⚠️ DTK 공식 `install.sh`는 **Git Bash에서 실행되지 않는다**(스크립트가 `Windows (Git Bash)`를 unsupported로 판정). Windows에서는 아래 **수동 compose 경로**를 쓴다.

---

## 0. 사전 점검

```powershell
cd C:\Users\User\bridge
powershell -ExecutionPolicy Bypass -File data\shorts_factory\scripts\check_env.ps1
```

필요 항목:

| 항목 | 요구 | 없으면 |
|---|---|---|
| Docker Desktop | 실행 중 + WSL2 백엔드 | https://www.docker.com/products/docker-desktop/ 설치 후 재부팅 |
| Git | 아무 버전 | https://git-scm.com/download/win |
| uv | 최신 | `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"` |
| Node.js | ≥ 16 (MediaCrawler) / ≥ 22 (OpenCreator 소스 빌드 시에만) | https://nodejs.org |
| Chrome | **≥ 144** (MediaCrawler CDP 모드) | https://www.google.com/chrome/ |
| ffmpeg | 선택 (B站 최고화질 DASH 합류·영상 점검) | `winget install Gyan.FFmpeg` |
| RAM / 디스크 | 브라우저 프로필 포함 **8 GiB / 15 GB 여유** | 브라우저 프로필을 빼고 쿠키 가져오기 모드로 |

`check_env.ps1`는 실패해도 설치는 계속할 수 있게 "missing"만 표시하고 끝난다.

---

## 1. DTK — 수집 서버 (핵심)

### 1-1. 클론 + 비밀값 생성

```bash
# Git Bash 기준. PowerShell이면 먼저 `bash` 입력해 Git Bash로 들어간 뒤 동일하게.
git clone https://github.com/Evil0ctal/Douyin_TikTok_Download_API.git D:/shorts/dtk
cd D:/shorts/dtk
bash /c/Users/User/bridge/data/shorts_factory/scripts/make_dtk_env.sh
```

`make_dtk_env.sh`가 만드는 `.env`(레포 루트):

```
DTK_SECRET_KEY=<openssl rand -base64 48>
POSTGRES_PASSWORD=<openssl rand -hex 24>
REDIS_PASSWORD=<openssl rand -hex 24>
DTK_DATABASE_URL=postgresql+asyncpg://dtk:<PG>@postgres:5432/dtk
DTK_REDIS_URL=redis://:<REDIS>@redis:6379/0
```

옵션(시간 절약, 권장): 공개 이미지를 쓰면 첫 `up`의 로컬 빌드(수 분)를 건너뛴다. 스크립트에 `--image` 인자로 붙는다.

```bash
bash /c/Users/User/bridge/data/shorts_factory/scripts/make_dtk_env.sh --image
```

### 1-2. 기동

```bash
export COMPOSE_ENV_FILES="$PWD/.env"     # 이 export 없으면 compose가 docker/.env를 읽고 기본값으로 조용히 뜬다

# --image 로 .env를 만들었다면 한 번만 pull (공개 이미지). 소스 빌드 모드면 이 줄 생략
docker compose -p dtk -f docker/compose.yml pull

docker compose -p dtk -f docker/compose.yml --profile browser up -d
docker compose -p dtk -f docker/compose.yml logs api | head -50
```

- `--profile browser` = 더우인·틱톡 **게스트 신원 자동 발급** 컨테이너. 이걸 빼면 쿠키를 직접 넣어야 한다(브라우저 컨테이너가 4 GiB를 실제로 먹으므로, 메모리가 빠듯하면 뺀다).
- 로그에 찍히는 **setup token**을 복사한다. 최초 관리자 계정 생성에 한 번만 쓰인다.
- 콘솔: <http://127.0.0.1:8000> (기본 바인딩 127.0.0.1 — 외부 노출 금지, `DTK_BIND_HOST` 건드리지 말 것)

### 1-3. 관리자 + API 키

1. 브라우저에서 `http://127.0.0.1:8000` → setup token 입력 → 관리자 계정 생성
2. **API keys** 페이지 → 키 생성. 스코프: `douyin:read`, `tiktok:read`, `bilibili:read`, `archive:read`, `media:read`, `media:write`, `transcription:read`, `transcription:write`
3. 키(`dtk_<12hex>_<random>`)는 **생성 응답에서 한 번만** 보인다. 즉시 로컬 비밀 관리(1Password/Bitwarden)에 넣고 **레포에 절대 커밋 금지**

### 1-4. 클로드에 MCP 연결

```bash
claude mcp add --transport http dtk http://127.0.0.1:8000/mcp/ \
  --header "Authorization: Bearer dtk_여기에_키"
```

- 끝의 **`/mcp/` 슬래시 유지**(`/mcp`는 307 리다이렉트).
- 노출 도구 10개: `parse_url`, `get_video`/`get_user`, `list_user_posts`/`list_comments`, `get_content_history`, `pool_status`, `download_media`, `transcribe_video`, `get_task_result`.

### 1-5. 전사(중국어) 켜기 — 선택이지만 강력 권장

```bash
docker compose -p dtk -f docker/compose.yml --profile browser --profile transcriber up -d
```

콘솔 **Transcriptions**에서 활성화 → FunASR 모델 ~500 MB 자동 다운로드(SHA-256 검증). 중국어 전용 수준의 품질, GPU 불필요(3분13초 클립이 2코어에서 3.7초).

### 1-6. 검증 (여기까지가 "설치 완료")

```bash
docker compose -p dtk -f docker/compose.yml exec api dtk diagnose
docker compose -p dtk -f docker/compose.yml exec api dtk fetch "https://www.douyin.com/video/<실제_ID>"
curl -sS -H "Authorization: Bearer $DTK_API_KEY" http://127.0.0.1:8000/api/v1/auth/me
```

- `dtk diagnose` 6단계가 모두 통과해야 한다. 실패 항목은 그대로 `runs/` 일지에 적는다.
- `dtk fetch`는 성공 외 결과에서 exit 1 (삭제된 영상도 실패로 처리). 링크는 반드시 실제 존재하는 것으로.
- API는 asnyc 기본: `POST /api/v1/parse` → `202 {task_id}` → `GET /api/v1/tasks/{task_id}` 폴링. `?wait=` 붙이면 동기.

---

## 2. OpenCreator (구 KrillinAI) — 재가공

1. <https://github.com/krillinai/OpenCreator/releases/latest> → **Windows x64** 설치 파일
2. 설치·실행. 첫 실행에서 로컬 Codex 설정을 스캔한다 → 사용 가능한 ChatGPT 로그인/API 키가 있으면 **"Use local Codex and continue"**, 없으면 공급자·모델·엔드포인트·키 입력
3. Docker 불필요. Node/pnpm도 불필요(Desktop 번들에 포함)
4. 첫 작업 검증: 한국어 자막이 필요한 30초 클립 1건 → Video Translation → 자막만 번역(SRT) → 9:16 Portrait 렌더 → mp4/srt 나오는지 확인

소스로 웹을 띄우는 경우(개발용, 선택):

```bash
# Node 22+, pnpm 9.15.0(corepack), codex CLI 필요
git clone https://github.com/krillinai/OpenCreator.git && cd OpenCreator
corepack enable && pnpm install && pnpm web:dev
# → http://127.0.0.1:19861/
```

---

## 3. MediaCrawler — 키워드 수집 (계정 확보 후)

**선행 조건: 샤오홍슈 또는 더우인 계정.** 없으면 이 단계는 건너뛰고 DTK의 B站 키워드 검색으로 대체한다(아래 3-4).

```bash
git clone https://github.com/NanmiCoder/MediaCrawler.git D:/shorts/mediacrawler
cd D:/shorts/mediacrawler
uv sync
uv run main.py --help
```

### 3-1. 로그인 방식 (택 1)
- **CDP 모드(기본, 권장)**: Chrome 실행 → `chrome://inspect/#remote-debugging` → *Allow remote debugging for this browser instance* 체크 → `Server running at: 127.0.0.1:9222` 확인. 이후 크롤러 실행 시 Chrome 확인 대화상자가 뜨면 **60초 안에 수락**.
- **Playwright 모드**: `config/base_config.py`에서 `ENABLE_CDP_MODE = False` 후 `uv run playwright install`

### 3-2. 키워드 설정
`config/base_config.py`:

```python
PLATFORM = "xhs"                                   # xhs | dy | ks | bili | wb | tieba | zhihu
KEYWORDS = "复古收纳,桌面布置,老式电话,中古好物"      # 영어 쉼표 구분
LOGIN_TYPE = "qrcode"                              # qrcode | phone | cookie
SAVE_DATA_OPTION = "jsonl"                         # csv | json | jsonl | sqlite | excel | postgres
SAVE_DATA_PATH = ""                                # 비우면 ./data/
CRAWLER_MAX_NOTES_COUNT = 15                       # 올리지 말 것
ENABLE_GET_COMMENTS = True
CRAWLER_MAX_COMMENTS_COUNT_SINGLENOTES = 10
ENABLE_GET_WORDCLOUD = True                        # 댓글 워드클라우드 = 키워드 발굴에 유용
CRAWLER_MAX_SLEEP_SEC = 2                          # 낮추지 말 것
```

시드 키워드는 `data/shorts_factory/keywords/vintage_suzuki_cn_keywords.csv` 2번째 열(중국어)을 그대로 붙여 넣으면 된다.

### 3-3. 실행
```bash
uv run main.py --platform xhs --lt qrcode --type search     # 키워드 검색
uv run main.py --platform dy  --lt qrcode --type search
uv run main.py --platform xhs --type detail --specified_id <노트 URL> --get_media true
```

### 3-4. 계정이 없을 때의 대체 경로 (DTK만으로)
DTK는 **B站 키워드 검색·인기보드가 게스트로 가능**하다(더우인은 키워드 검색 자체가 미지원, 틱톡은 게시물 검색이 게스트 거부). 그래서 계정 없이도:

```bash
curl -sS -X POST http://127.0.0.1:8000/api/v1/parse \
  -H "Authorization: Bearer $DTK_API_KEY" -H 'Content-Type: application/json' \
  -d '{"url":"https://www.bilibili.com/video/BV..."}'
```
- B站 키워드 검색·인기보드·랭킹은 `bilibili:read` 스코프로 게스트 동작
- 더우인은 **URL/ID 단위만** 수집(공유 링크 붙여넣기 가능). 키워드 발굴이 필요하면 MediaCrawler가 유일한 길.

---

## 4. 자주 막히는 곳

| 증상 | 원인 | 조치 |
|---|---|---|
| `docker compose up` 후 `.env` 무시 | `COMPOSE_ENV_FILES` 미설정 → `docker/.env`를 읽음 | 셸마다 `export COMPOSE_ENV_FILES="$PWD/.env"` |
| 포트 8000 이미 사용 | 다른 서비스 | `docker compose ... down` 또는 `.env`의 포트 변경 |
| 브라우저 컨테이너가 안 뜸 / 죽음 | 메모리·CPU 초과(4 GiB/4 vCPU 요구) | `--profile browser` 제거, 쿠키 가져오기 모드로 |
| `range of CPUs is from 0.01 to 2.00` | 호스트 코어 부족 | `compose.host.yml` 오버라이드로 상한 낮춤(공식 `documents/en/02-installation.md`) |
| 더우인 요청 400 | 게스트 신원 없음/만료 | `--profile browser`로 게스트 발급 또는 로그인 쿠키 가져오기 |
| MediaCrawler 로그인 창이 안 뜸 | Chrome < 144 또는 CDP 미허용 | Chrome 업데이트 + `chrome://inspect/#remote-debugging` 허용 |
| `uv sync` 실패 | uv 미설치/구버전 | `uv --version` 확인 후 재설치 |

---

## 5. PC에서 바로 시작하는 한 줄

```powershell
cd C:\Users\User\bridge; git pull; claude "tasks/inbox/TASK-20261117-001.md 를 읽고 순서대로 실행해"
```
