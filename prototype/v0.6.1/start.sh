#!/bin/bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
PORT="${LIFE_ARCHITECTURE_PORT:-4173}"
LOG_FILE="${TMPDIR:-/tmp}/life-architecture-preview.log"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Не найден Python 3. Установите Python 3 и повторите запуск."
  exit 1
fi

if command -v lsof >/dev/null 2>&1 && lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
  echo "Порт $PORT уже занят. Попробуйте: LIFE_ARCHITECTURE_PORT=4174 ./start.sh"
  exit 1
fi

cd "$PROJECT_DIR"
python3 -m http.server "$PORT" --bind 127.0.0.1 >"$LOG_FILE" 2>&1 &
SERVER_PID=$!

cleanup() {
  kill "$SERVER_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

sleep 1
URL="http://127.0.0.1:$PORT"
echo "Предпросмотр «Архитектура человеческой жизни» запущен: $URL"
echo "Чтобы остановить сервер, нажмите Ctrl+C в этом окне терминала."

if command -v open >/dev/null 2>&1; then
  open "$URL" || true
fi

wait "$SERVER_PID"
