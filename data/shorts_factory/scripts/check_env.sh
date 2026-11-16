#!/usr/bin/env bash
# 숏폼 공장 사전 점검 (macOS · Linux · WSL · Git Bash 공용)
# 사용: bash scripts/check_env.sh
# 실패해도 exit 0 — "무엇이 없는지"만 알려준다.

set -u

ok()   { printf '  \033[32mOK\033[0m    %-14s %s\n' "$1" "$2"; }
miss() { printf '  \033[31mMISS\033[0m  %-14s %s\n' "$1" "$2"; }
warn() { printf '  \033[33mWARN\033[0m  %-14s %s\n' "$1" "$2"; }
have() { command -v "$1" >/dev/null 2>&1; }

echo "== 숏폼 공장 환경 점검 =="
echo "  host: $(uname -s) $(uname -m)  |  $(date '+%Y-%m-%d %H:%M')"
echo

echo "[필수]"
if have git; then ok git "$(git --version)"; else miss git "https://git-scm.com/downloads"; fi

if have docker; then
  ok docker "$(docker --version 2>&1)"
  if docker info >/dev/null 2>&1; then
    ok "docker daemon" "running"
  else
    warn "docker daemon" "설치됐지만 데몬이 꺼져 있음 (Docker Desktop/OrbStack 실행)"
  fi
  if docker compose version >/dev/null 2>&1; then
    ok "compose" "$(docker compose version --short 2>/dev/null)"
  else
    miss "compose" "docker compose 플러그인 없음"
  fi
else
  miss docker "Docker Desktop 또는 OrbStack 설치"
fi

if have openssl; then ok openssl "$(openssl version)"; else miss openssl "DTK .env 생성에 필요 (Git Bash에는 포함)"; fi

echo
echo "[수집 확장 — MediaCrawler]"
if have uv; then ok uv "$(uv --version)"; else miss uv "powershell -c \"irm https://astral.sh/uv/install.ps1 | iex\" / brew install uv"; fi
if have node; then
  nv="$(node --version | sed 's/^v//')"
  major="${nv%%.*}"
  if [ "${major:-0}" -ge 16 ] 2>/dev/null; then ok node "v$nv"; else warn node "v$nv (≥16 필요)"; fi
else
  miss node "https://nodejs.org"
fi
if have ffmpeg; then ok ffmpeg "$(ffmpeg -version 2>/dev/null | head -1 | cut -d' ' -f1-3)"; else warn ffmpeg "선택 (B站 DASH 합류·영상 점검)"; fi

echo
echo "[재가공 — OpenCreator]"
case "$(uname -s)" in
  Darwin)
    if [ -d "/Applications/OpenCreator.app" ]; then ok "OpenCreator.app" "설치됨"; else warn "OpenCreator.app" "releases/latest → macOS Apple Silicon"; fi
    ;;
  MINGW*|MSYS*|CYGWIN*)
    if [ -d "/c/Program Files/OpenCreator" ] || [ -d "$LOCALAPPDATA/Programs/OpenCreator" ]; then
      ok "OpenCreator" "설치됨"
    else
      warn "OpenCreator" "releases/latest → Windows x64"
    fi
    ;;
  *)
    warn "OpenCreator" "Linux 미지원(Desktop) — 소스 빌드 또는 PC/맥에서"
    ;;
esac
if have codex; then ok codex "$(codex --version 2>&1 | head -1)"; else warn codex "OpenCreator Desktop은 번들 포함 — 소스 빌드 시에만 필요"; fi

echo
echo "[자원]"
if [ "$(uname -s)" = "Darwin" ]; then
  mem_gb=$(( $(sysctl -n hw.memsize 2>/dev/null || echo 0) / 1073741824 ))
  [ "$mem_gb" -gt 0 ] && echo "  RAM ${mem_gb} GB  (DTK 브라우저 프로필 포함 시 8 GB 필요)"
elif have free; then
  echo "  메모리: $(free -h 2>/dev/null | sed -n 2p)"
fi
echo "  디스크: $(df -h . 2>/dev/null | sed -n 2p)  (DTK 이미지+볼륨 15 GB 여유 권장)"

echo
echo "점검이 끝났습니다. MISS/WARN 항목은 data/shorts_factory/setup-*.md 해당 절을 보세요."
exit 0
