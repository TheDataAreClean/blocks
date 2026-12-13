#!/bin/sh
# Link these skills into an agent's skills folder.
# Usage: ./install.sh [--copy] <skills-folder> [category ...]
#   --copy                             copy the skills instead of linking them, for agents or sandboxes that don't follow links.
#                                      The folder gets a .gitignore so the copies are not committed.
#   ./install.sh <folder>              all skills
#   ./install.sh <folder> roles edits  core and meta, plus the named categories
set -e
copy=0
if [ "$1" = "--copy" ]; then copy=1; shift; fi
dest=${1:?"Usage: ./install.sh [--copy] <skills-folder> [category ...]"}
shift
root=$(cd "$(dirname "$0")" && pwd)
if [ $# -eq 0 ]; then cats="core roles documents edits notes meta"; else cats="core meta $*"; fi
mkdir -p "$dest"
[ $copy -eq 1 ] && [ ! -e "$dest/.gitignore" ] && printf "*\n" > "$dest/.gitignore"
for c in $cats; do
  [ -d "$root/$c" ] || { echo "no category: $c"; continue; }
  for d in "$root/$c"/*/; do
    [ -f "$d/SKILL.md" ] || continue
    n=$(basename "$d")
    if [ -e "$dest/$n" ] || [ -L "$dest/$n" ]; then echo "kept   $n (already there)"
    elif [ $copy -eq 1 ]; then cp -R "${d%/}" "$dest/$n"; echo "copied $n"
    else ln -s "${d%/}" "$dest/$n"; echo "linked $n"; fi
  done
done
