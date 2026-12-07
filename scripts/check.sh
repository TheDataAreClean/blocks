#!/bin/sh
# Check that nothing private would be committed. Run before every commit.
# Flags any tracked or new file containing a word from scripts/private-words.txt,
# and any profile.md that git would include.
cd "$(dirname "$0")/.."
status=0
files=$(git ls-files -co --exclude-standard 2>/dev/null || find . -type f -not -path './.git*' -not -path './.obsidian/*')
if echo "$files" | grep -q 'profile\.md$'; then echo "STOP: a profile.md would be committed"; status=1; fi
if [ -f scripts/private-words.txt ]; then
  hits=$(echo "$files" | grep -v '^scripts/private-words.txt$' | tr '\n' '\0' | xargs -0 grep -IilF -f scripts/private-words.txt 2>/dev/null || true)
  if [ -n "$hits" ]; then echo "Private words found in:"; echo "$hits"; status=1; fi
fi
tools=$(echo "$files" | grep -v -e '^CHANGELOG.md$' -e '^FUTURE.md$' -e '^scripts/check.sh$' -e '^scripts/build-packs.py$' -e '^scripts/release.py$' -e '^scripts/test-packs.py$' -e '^scripts/test-repo.py$' -e '^scripts/check-docs.py$' -e '^scripts/preflight.sh$' -e '^mcp/' -e '^.github/workflows/check.yml$' -e '^plugin/' -e '^.claude-plugin/' -e 'profile.md$' -e '^site/' | tr '\n' '\0' | xargs -0 grep -IilwE 'chatgpt|claude|gemini|codex|copilot' 2>/dev/null || true)
if [ -n "$tools" ]; then echo "AI app names found (DESIGN.md: never name one):"; echo "$tools"; status=1; fi
[ $status -eq 0 ] && echo "Clean: nothing private, no app names."
exit $status
