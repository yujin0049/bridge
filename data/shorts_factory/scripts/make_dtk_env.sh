#!/usr/bin/env bash
# DTK(Douyin_TikTok_Download_API) .env 생성기.
# 손으로 비밀번호를 만들지 말 것. 이 스크립트가 난수를 넣고 권한을 좁힌다.
#
# 사용:
#   bash make_dtk_env.sh            # 현재 디렉터리에 .env (DTK 레포 루트에서 실행)
#   bash make_dtk_env.sh --image    # + 공개 이미지 사용(첫 빌드 생략)
#   bash make_dtk_env.sh --force    # 기존 .env 덮어쓰기 (기본은 거부)
#   bash make_dtk_env.sh /path/to/dtk-repo --image

set -eu

TARGET="."
IMAGE=0
FORCE=0
for arg in "$@"; do
  case "$arg" in
    --image) IMAGE=1 ;;
    --force) FORCE=1 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) TARGET="$arg" ;;
  esac
done

ENV_FILE="$TARGET/.env"

if [ ! -f "$TARGET/docker/compose.yml" ]; then
  echo "오류: $TARGET 에 docker/compose.yml 이 없습니다. DTK 레포 루트인지 확인하세요." >&2
  exit 1
fi

if [ -f "$ENV_FILE" ] && [ "$FORCE" -ne 1 ]; then
  echo "오류: $ENV_FILE 이 이미 있습니다. 덮어쓰려면 --force." >&2
  echo "      (기존 값을 잃으면 실행 중 DB 비밀번호와 어긋나 접속이 끊깁니다)" >&2
  exit 1
fi

if ! command -v openssl >/dev/null 2>&1; then
  echo "오류: openssl 이 없습니다. Git Bash/WSL/macOS 기본 포함. Windows PowerShell이면 Git Bash에서 실행하세요." >&2
  exit 1
fi

SECRET="$(openssl rand -base64 48 | tr -d '\n')"
PG="$(openssl rand -hex 24)"
REDIS="$(openssl rand -hex 24)"

umask 077
{
  echo "DTK_SECRET_KEY=${SECRET}"
  echo "POSTGRES_PASSWORD=${PG}"
  echo "REDIS_PASSWORD=${REDIS}"
  echo "DTK_DATABASE_URL=postgresql+asyncpg://dtk:${PG}@postgres:5432/dtk"
  echo "DTK_REDIS_URL=redis://:${REDIS}@redis:6379/0"
  if [ "$IMAGE" -eq 1 ]; then
    echo "DTK_IMAGE=evil0ctal/douyin_tiktok_download_api"
    echo "DTK_IMAGE_TAG=latest"
  fi
} > "$ENV_FILE"
chmod 600 "$ENV_FILE" 2>/dev/null || true

echo "생성: $ENV_FILE (권한 600)"
echo
echo "다음:"
echo '  export COMPOSE_ENV_FILES="$PWD/.env"        # DTK 레포 루트에서'
if [ "$IMAGE" -eq 1 ]; then
  echo "  docker compose -p dtk -f docker/compose.yml pull"
fi
echo "  docker compose -p dtk -f docker/compose.yml --profile browser up -d"
echo "  docker compose -p dtk -f docker/compose.yml logs api | head -50   # setup token 확인"
