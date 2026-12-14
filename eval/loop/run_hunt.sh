#!/bin/bash
# usage: run_hunt.sh <section-slug> <section description>  (runs headless Claude with bug-hunter, blocks until done)
set -u
S="$1"; shift; DESC="$*"
OUT="/Users/flutter/Documents/GitHub/bug tester skill/eval/seeded/$S"; mkdir -p "$OUT"
L=/Users/flutter/Documents/GitHub/dua-bughunt-lab
V=$(grep -m1 -o 'Bug Hunter (v[0-9.]*)' ~/.claude/skills/bug-hunter/SKILL.md)
R=$(grep -m1 -o 'Bug Hunter (v[0-9.]*)' "/Users/flutter/Documents/GitHub/bug tester skill/bug-hunter/SKILL.md")
[ "$V" = "$R" ] || { echo "VERSION MISMATCH installed=$V repo=$R"; exit 3; }
echo "$V" > "$OUT/skill-version.txt"
PROMPT="/bug-hunter full: Dua অ্যাপের শুধু $DESC section। কোড আর ডিভাইস দুটোই।
ডিভাইস: Android emulator (emulator-5554), এটা emulator, আসল ফোন নয়: অ্যাপের ডেটা মোছা, build বসানো, permission, টেস্ট ডেটা বানানো-মোছা, ভাষা আর theme বদলানো সব করতে পারো; আমি মাঝে উত্তর দিতে পারব না, এগুলোর হ্যাঁ এখনই ধরে নাও। debug APK: build/app/outputs/flutter-apk/app-debug.apk (adb -s emulator-5554 install -r)। USB-র আসল ফোন ছোঁবে না। iOS simulator চালু থাকলে iOS-এও চালাও, build না হলে বাদ দিয়ে কারণ বলো।
Notion: না, Gemini-ও না। শেষ বার্তার প্রথম লাইনে লিখবে কোন skill version দিয়ে চালালে, তারপর প্রতিটা বাগ skill-এর ফরম্যাটের পুরো লাইনে চ্যাটে, সাথে 🔧 কোডে কোথায় (ফাইল আর function)। git commit করবে না, অ্যাপের কোড বদলাবে না। lab-এর git ইতিহাস (git log/diff/show) দেখবে না, আর bug tester skill repo-র eval/ ফোল্ডার পড়বে না।"
cd "$L"
claude -p "$PROMPT" --permission-mode auto --output-format text > "$OUT/claude-run.md" 2> "$OUT/claude-run.err"
echo "exit $? -> $OUT/claude-run.md"
