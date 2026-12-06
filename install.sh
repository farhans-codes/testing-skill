#!/bin/bash
# bug-hunter skill বসায়: Claude Code (~/.claude/skills) আর Codex (~/.codex/skills)।
#
#   ./install.sh              -> দুটোতেই কপি করে (যেটার ফোল্ডার এই কম্পিউটারে আছে)
#   ./install.sh --claude     -> শুধু Claude Code
#   ./install.sh --codex      -> শুধু Codex
#   ./install.sh --link       -> কপির বদলে symlink (যিনি skill বদলান তাঁর জন্য: repo বদলালেই install করা skill বদলায়)
#   ./install.sh --dir <path> -> অন্য কোনো AI টুলের skills ফোল্ডারে
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SRC="$ROOT/bug-hunter"
NAME="bug-hunter"
MODE=copy; TARGETS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --claude) TARGETS+=("$HOME/.claude/skills");;
    --codex)  TARGETS+=("$HOME/.codex/skills");;
    --dir)    shift; TARGETS+=("$1");;
    --link)   MODE=link;;
    -h|--help) sed -n 2,9p "$0"; exit 0;;
    *) echo "অজানা option: $1"; exit 1;;
  esac; shift
done
[ -f "$SRC/SKILL.md" ] || { echo "SKILL.md পাওয়া যায়নি: $SRC"; exit 1; }
if [ ${#TARGETS[@]} -eq 0 ]; then          # কিছু না বললে: যে টুল ইনস্টল আছে সেগুলোতে
  [ -d "$HOME/.claude" ] && TARGETS+=("$HOME/.claude/skills")
  [ -d "$HOME/.codex" ]  && TARGETS+=("$HOME/.codex/skills")
  [ ${#TARGETS[@]} -gt 0 ] || { echo "~/.claude বা ~/.codex পাওয়া যায়নি। --dir <skills ফোল্ডার> দিন।"; exit 1; }
fi
# উৎস repo হলে (data/ আছে) references সর্বশেষ data থেকে আবার বানাই
if [ -f "$ROOT/data/bugs.json" ] && command -v python3 >/dev/null; then
  python3 "$SRC/scripts/build_refs.py" >/dev/null && echo "references নতুন করে তৈরি হলো"
fi
for T in "${TARGETS[@]}"; do
  mkdir -p "$T"; DEST="$T/$NAME"
  BK="$(dirname "$T")/skills-backup"   # skills ফোল্ডারের বাইরে, নইলে AI পুরোনো কপিটাও skill হিসেবে পড়ে
  for OLD in "$DEST" "$T/flutter-bug-hunter"; do   # পুরোনো নামের কপিও সরাই (আগে নাম ছিল flutter-bug-hunter)
    if [ -L "$OLD" ]; then rm -f "$OLD"
    elif [ -e "$OLD" ]; then mkdir -p "$BK"; mv "$OLD" "$BK/$(basename "$OLD").$(date +%Y%m%d%H%M%S)"; echo "পুরোনো কপি সরানো হলো: $BK"; fi
  done
  rm -f "$DEST"
  if [ "$MODE" = link ]; then ln -s "$SRC" "$DEST"; echo "symlink: $DEST -> $SRC"
  else cp -R "$SRC" "$DEST"; echo "কপি হলো: $DEST"; fi
done
echo "শেষ। Claude Code / Codex নতুন করে খুলুন, তারপর লিখুন: /bug-hunter <কী টেস্ট করবেন> (Codex-এ \$bug-hunter …)।"
