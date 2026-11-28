#!/bin/sh
# Preview the site locally: builds it, serves it, and rebuilds whenever a source file changes.
# Run from anywhere:  sh web/dev.sh      Stop with Ctrl-C.   Open http://localhost:8000   (to keep it running in the background: sh web/localhost.sh install)
cd "$(dirname "$0")/.." || exit 1
# find a Python that runs on this Mac (a stray Intel-only copy in /usr/local/bin can be first on the PATH)
PY=
for p in /usr/bin/python3 /opt/homebrew/bin/python3 /usr/local/bin/python3 python3; do
  if "$p" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >/dev/null 2>&1; then PY=$p; break; fi
done
[ -n "$PY" ] || { echo "No working python3 found. Install the command line tools with: xcode-select --install"; exit 1; }
PORT="${PORT:-8000}"
$PY web/build.py || exit 1
old=$(lsof -ti tcp:"$PORT" 2>/dev/null)
[ -n "$old" ] && kill $old 2>/dev/null && sleep 1
$PY web/serve.py "$PORT" &
server=$!
trap 'kill $server 2>/dev/null; exit 0' INT TERM
sleep 1
for u in / /start/ /docs/; do printf "%s " "$u"; curl -s -o /dev/null -w "%{http_code}\n" "http://localhost:$PORT$u"; done
echo "Serving http://localhost:$PORT  (rebuilds on change, Ctrl-C to stop)"
while sleep 1; do
  if [ -n "$(find docs web library -newer site/index.html -type f 2>/dev/null | head -1)" ]; then
    $PY web/build.py
  fi
done
