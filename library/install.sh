#!/bin/sh
# Link these skills into an agent's skills folder.
# Usage: ./install.sh <skills-folder> [category ...]
#   ./install.sh <folder>              all skills
#   ./install.sh <folder> roles edits  core and meta, plus the named categories
set -e
dest=${1:?"Usage: ./install.sh <skills-folder> [category ...]"}
shift
root=$(cd "$(dirname "$0")" && pwd)
if [ $# -eq 0 ]; then cats="core roles documents edits notes meta"; else cats="core meta $*"; fi
mkdir -p "$dest"
for c in $cats; do
  [ -d "$root/$c" ] || { echo "no category: $c"; continue; }
  for d in "$root/$c"/*/; do
    [ -f "$d/SKILL.md" ] || continue
    n=$(basename "$d")
    if [ -e "$dest/$n" ] || [ -L "$dest/$n" ]; then echo "kept   $n (already there)"
    else ln -s "${d%/}" "$dest/$n"; echo "linked $n"; fi
  done
done
