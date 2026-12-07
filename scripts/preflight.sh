#!/bin/sh
# Run every check before a commit, push or pull request. Changes nothing except the generated packs and site/.
# Usage: sh scripts/preflight.sh      (set up once as a push hook: git config core.hooksPath .githooks)
cd "$(dirname "$0")/.." || exit 1
fail=0
step() {
  name=$1; shift
  printf '\n== %s\n' "$name"
  if "$@"; then echo "ok: $name"; else echo "FAILED: $name"; fail=1; fi
}
step "packs: rebuild plugin and server data from library/" python3 scripts/build-packs.py
if command -v node >/dev/null 2>&1; then step "share images: redraw any whose title or text changed" node web/og/render.js --stale; else echo "skipped: node is not installed (CI checks the share images)"; fi
step "site: build (links, contrast)" python3 web/build.py
step "private words and app names" sh scripts/check.sh
step "docs agree (counts, versions, URLs, roadmap, order, share images)" python3 scripts/check-docs.py
if command -v node >/dev/null 2>&1; then step "tests: MCP server" node --test mcp/test.mjs; else echo "skipped: node is not installed (CI runs the MCP tests)"; fi
if command -v node >/dev/null 2>&1; then step "mobile: no page wider than a phone screen" node scripts/check-mobile.js; fi
step "tests: packs and docs navigation" python3 scripts/test-packs.py
step "tests: whole repo" python3 scripts/test-repo.py
if [ -n "$(git status --porcelain -- plugin .claude-plugin mcp/src/data.json 2>/dev/null)" ]; then
  echo; echo "Note: the packs changed. Stage and commit plugin/, .claude-plugin/ and mcp/src/data.json too (CI fails if they are stale)."
fi
if [ -n "$(git status --porcelain -- site 2>/dev/null)" ]; then
  echo; echo "Note: the committed files in site/ changed. Commit them too (the whole-repo test fails until you do)."
fi
echo
if [ $fail -eq 0 ]; then echo "PREFLIGHT PASSED: safe to commit and push."; else echo "PREFLIGHT FAILED: fix the lines above before you push."; fi
exit $fail
