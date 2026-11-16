# 🍎 Mac 세팅 (M1 Pro 16GB)

맥의 주 용도는 **제작**(OpenCreator Desktop · After Effects · Premiere · Blender)이다. DTK 수집 서버는 PC에 두는 걸 권장하고, 맥에서는 **필요할 때만** 띄운다. 이유는 16GB 예산 때문: DTK를 브라우저 프로필까지 켜면 컨테이너 상한 합계가 약 8 GiB이고, macOS + AE/PR이 남은 메모리를 쓰면 서로를 밀어낸다.

---

## 1. 설치 자체는 간단하다 (맥은 공식 스크립트 지원)

`install.sh`는 `Darwin`을 `macos`로 인식한다. 단 **Docker를 대신 설치해주지 않는다** — Docker Desktop 또는 OrbStack을 먼저 설치·실행한 뒤 스크립트를 다시 돌려야 한다(스크립트가 그렇게 안내하고 종료한다).

```bash
# 1) Docker Desktop 또는 OrbStack 설치·실행 (둘 중 하나)
brew install --cask docker          # 또는: brew install --cask orbstack

# 2) DTK 설치
curl -fsSL https://raw.githubusercontent.com/Evil0ctal/Douyin_TikTok_Download_API/main/install/install.sh -o install.sh
less install.sh                      # 먼저 읽는 습관 (약 2,900줄, 전부 주석)
bash install.sh
```

설치 위치: root가 아니면 `~/dtk`. 이후 운영은 `dtkctl`로 한다(프로젝트명·프로필·`COMPOSE_ENV_FILES`가 이미 맞춰져 있음):

```bash
cd ~/dtk
./dtkctl ps
./dtkctl logs -f --tail 100 api
./dtkctl diagnose            # 또는 ./dtkctl exec api dtk diagnose
./dtkctl upgrade            # 최신 릴리스로 (체크아웃 태그 이동 → 백업 → 마이그레이션 → 재시작, 실패 시 롤백)
```

> 맥 기본 bash는 3.2인데 스크립트가 그 경우를 처리해 둔다. `zsh`에서 `bash install.sh`로 실행하면 된다.

---

## 2. 16GB에서의 프로필 선택 (중요)

| 프로필 | 추가 비용 | M1 Pro 16GB 판단 |
|---|---|---|
| 코어만 | 2~4 GiB, 이미지 4.5 GB | ✅ **기본값.** 편집 중에도 켜둘 만함 |
| `--profile browser` | +4 GiB 상한 · 4 vCPU (이미지 6.3 GB, 로컬 빌드) | ⚠️ 브라우저 컨테이너는 공개 이미지가 없어 **로컬 빌드**(CloakBrowser 고정 커밋). 빌드 시간·메모리 부담. 필요할 때만 켜고 끈다 |
| `--profile transcriber` | +1 GiB · 2코어 (이미지 1.1 GB + 모델 500 MB) | ⚠️ 전사는 PC에서 돌리는 편이 낫다. 맥에서 돌릴 땐 편집과 겹치지 않게 |

- Docker Desktop 설정에서 **VM 메모리 상한을 10 GB 이하**로 잡고, 디스크 이미지 여유 15 GB를 확보한다(이미지 3~7 GB + 볼륨).
- 브라우저 프로필을 안 쓰면 더우인·틱톡 게스트 신원 자동 발급이 안 된다 → **로그인 쿠키를 직접 넣는 방식**으로 운영(자세한 절차는 DTK `documents/en/06-identities-and-proxies.md`).
- Apple Silicon은 코어 서비스 이미지가 `linux/arm64`로 네이티브 제공된다. 느린 에뮬레이션 아님.
- 편집 마감 중에는 `./dtkctl stop`으로 내려두면 AE/PR 렌더가 메모리를 다 쓸 수 있다. 데이터 볼륨은 그대로 남는다.

---

## 3. OpenCreator Desktop (맥의 핵심)

1. <https://github.com/krillinai/OpenCreator/releases/latest> → **macOS Apple Silicon**
2. 첫 실행 → 로컬 Codex 설정 스캔 → ChatGPT 로그인 또는 API 키 지정
3. 검증: 30초 클립 1건 → 자막만 번역 → 9:16 렌더 → mp4/srt 확인
4. Intel 맥은 별도 설치본(macOS Intel). Node/pnpm 불필요

소스 빌드(개발용): Node 22+, `pnpm 9.15.0`(corepack), `codex` CLI → `pnpm install && pnpm web:dev` → <http://127.0.0.1:19861/>

---

## 4. MediaCrawler (맥, 선택)

```bash
brew install uv node ffmpeg
git clone https://github.com/NanmiCoder/MediaCrawler.git ~/shorts/mediacrawler
cd ~/shorts/mediacrawler && uv sync
# CDP 모드: Chrome 에서 chrome://inspect/#remote-debugging → Allow remote debugging
# 또는 Playwright 모드: config/base_config.py 에서 ENABLE_CDP_MODE = False 후
uv run playwright install
uv run main.py --platform xhs --lt qrcode --type search
```

Chrome은 **144 이상** 필요(CDP 모드). 로그인은 샤오홍슈/더우인 앱 QR 스캔.

---

## 5. 맥에서 하지 말 것

- **미디어 원본을 bridge 레포에 커밋하지 않는다.** 영상 수십~수백 MB는 GitHub 제한·저작권·비밀값 문제를 동시에 만든다. 로컬 `~/shorts/`에만 둔다.
- Docker를 `0.0.0.0`에 바인딩하지 않는다(콘솔·API가 평문 HTTP). 기본 `127.0.0.1` 유지.
- 쿠키·API 키를 `.env` 외 파일(README, 노트, 채팅)에 적지 않는다.

---

## 6. 맥 한 줄 시작

```bash
curl -fsSL https://raw.githubusercontent.com/Evil0ctal/Douyin_TikTok_Download_API/main/install/install.sh -o install.sh && less install.sh && bash install.sh
```
