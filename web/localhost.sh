#!/bin/sh
# Keep the local preview running in the background on macOS, on port 8000.
#   sh web/localhost.sh install     build, copy, and start it now and at every login
#   sh web/localhost.sh sync        build again and refresh the copy (run this after changes)
#   sh web/localhost.sh status      check that every page answers, and warn if the copy is stale
#   sh web/localhost.sh check       only the stale-copy warning
#   sh web/localhost.sh log         show what it printed
#   sh web/localhost.sh uninstall   stop it and remove it
# The background service serves a copy of site/ kept in ~/.blocks-preview, outside iCloud, because macOS
# stops background programs from reading iCloud folders. Building and copying run here in Terminal.
# It installs one user agent (no admin password) at ~/Library/LaunchAgents/com.blocks.preview.plist.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"   # the repository
LABEL=com.blocks.preview
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/blocks-preview.log"
HOMEDIR="$HOME/.blocks-preview"
PORT="${PORT:-8000}"
DOM="gui/$(id -u)"
# find a Python that runs on this Mac (a stray Intel-only copy in /usr/local/bin can be first on the PATH)
PY=
for p in /usr/bin/python3 /opt/homebrew/bin/python3 /usr/local/bin/python3 python3; do
  if "$p" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >/dev/null 2>&1; then PY=$p; break; fi
done
[ -n "$PY" ] || { echo "No working python3 found. Install the command line tools with: xcode-select --install"; exit 1; }

sync_copy() {
  "$PY" "$ROOT/web/build.py" || exit 1
  mkdir -p "$HOMEDIR/site"
  cp "$ROOT/web/serve.py" "$HOMEDIR/serve.py" || exit 1
  # replace the files in place, so the running server never sees an empty folder
  cp -R "$ROOT/site/." "$HOMEDIR/site/" || exit 1
  # drop pages that no longer exist
  (cd "$HOMEDIR/site" && find . -type f | while read -r f; do [ -e "$ROOT/site/$f" ] || rm -f "$f"; done)
}

# Warn when the served copy, or site/ itself, is older than the files it is built from.
stale_check() {
  stale=0
  newer() {   # newer <dir> <reference file>: is any real file under <dir> newer than the reference?
    [ -e "$2" ] || return 0
    [ -n "$(find "$1" -type f -newer "$2" ! -name .DS_Store ! -path '*/__pycache__/*' 2>/dev/null | head -n 1)" ]
  }
  if newer "$ROOT/docs" "$ROOT/site/index.html" || newer "$ROOT/web" "$ROOT/site/index.html" || newer "$ROOT/library" "$ROOT/site/index.html"; then
    echo "Warning: site/ is older than docs, web or library. Run: sh web/localhost.sh sync"; stale=1
  fi
  if [ -d "$HOMEDIR/site" ] && newer "$ROOT/site" "$HOMEDIR/site/index.html"; then
    echo "Warning: the served copy is older than site/. Run: sh web/localhost.sh sync"; stale=1
  fi
  return $stale
}

case "$1" in
  install)
    sync_copy
    mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
    cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>$LABEL</string>
<key>ProgramArguments</key><array><string>$(command -v "$PY" 2>/dev/null || echo "$PY")</string><string>$HOMEDIR/serve.py</string><string>$PORT</string></array>
<key>WorkingDirectory</key><string>$HOMEDIR</string>
<key>EnvironmentVariables</key><dict><key>BLOCKS_SITE</key><string>$HOMEDIR/site</string></dict>
<key>RunAtLoad</key><true/>
<key>KeepAlive</key><true/>
<key>ThrottleInterval</key><integer>5</integer>
<key>StandardOutPath</key><string>$LOG</string>
<key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
EOF
    launchctl bootout "$DOM/$LABEL" 2>/dev/null
    launchctl bootstrap "$DOM" "$PLIST" || exit 1
    echo "Installed. Open http://localhost:$PORT"
    sleep 3
    sh "$0" status
    ;;
  sync)
    sync_copy
    launchctl kickstart -k "$DOM/$LABEL" >/dev/null 2>&1   # restart, so a changed serve.py takes effect
    echo "Refreshed. Reload the page."
    ;;
  check)   # only the stale-copy warning, no network (used by the tests)
    stale_check
    exit $?
    ;;
  status)
    stale_check
    for u in / /start/ /principles/ /examples/ /style/ /reference/ /docs/ /docs/skills/; do
      printf "%-14s" "$u"; curl -s -m 3 -o /dev/null -w "%{http_code}\n" "http://localhost:$PORT$u"
    done
    ;;
  log)
    tail -n 40 "$LOG"
    ;;
  uninstall)
    launchctl bootout "$DOM/$LABEL" 2>/dev/null
    rm -f "$PLIST"
    rm -rf "$HOMEDIR"
    echo "Removed."
    ;;
  *)
    echo "Usage: sh web/localhost.sh install | sync | status | check | log | uninstall"
    ;;
esac
