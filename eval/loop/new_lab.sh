#!/bin/bash
# usage: new_lab.sh  -> fresh lab from base (keeps lab build cache out of git)
set -e
B=/Users/flutter/Documents/GitHub/dua-bughunt-base; L=/Users/flutter/Documents/GitHub/dua-bughunt-lab
rsync -a --delete --exclude='/build' --exclude='/.dart_tool' --exclude='/.git' "$B/" "$L/"
cd "$L"; rm -rf .git; git init -q; git add -A; git -c user.name=lab -c user.email=lab@local commit -qm "Initial import"
echo "lab ready: $(git log -1 --format=%h)"
