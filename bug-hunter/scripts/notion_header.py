#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Notion row-এর মাথার তথ্য-অংশ ছাপে; সংখ্যা ফাইল থেকে গোনে, স্মৃতি থেকে নয়।

    python3 -I notion_header.py <temp> --app "Al Hadith v8.3.0" \\
        --device "Emulator (Android 17)" --start "2026-12-22 17:10" \\
        [--testing-from "2026-12-22 17:40"] [--done | --stopped]

চেকলিস্ট: <temp>/checklist.md (না থাকলে ওই চার লাইন বাদ)।
বাগ: <temp>/<module>.md-এর যেগুলো <module>.notion.md-এ আছে, মানে Notion-এ উঠেছে।
Probable Bug গোনা হয় না। কিছু লেখে না, শুধু ছাপে।
যে বাগের title .notion.md-এ নেই তার তালিকা stderr-এ: হয় তোলা বাকি, নয় রেকর্ড লেখা হয়নি।
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_gate import count  # noqa: E402

TITLE = re.compile(r"^\s*- \[[ xX]\] .*?\*\*\[(.+?)\]\*\*")
MIN_CHECKED = 10  # এর কম চেকে শেষ সময়ের অনুমান অর্থহীন


def when(t):
    return "%s %d:%s" % (t.strftime("%d/%m/%y"), t.hour % 12 or 12, t.strftime("%M %p"))


def bugs(temp):
    n, unsent = {"UI": 0, "Functional": 0, "Database": 0}, []
    for sent_file in sorted(temp.glob("*.notion.md")):
        source = temp / (sent_file.name[: -len(".notion.md")] + ".md")
        if not source.exists():
            sys.exit("মূল ফাইল নেই: %s" % source)
        sent = sent_file.read_text(encoding="utf-8")
        section, probable = None, False
        for line in source.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                probable = "Probable Bug" in line
            elif line.startswith(("# ", "## ")):
                section = next((k for k in n if line.startswith("# ") and k in line), None)
                probable = False
            m = TITLE.match(line)
            if m and section and not probable:
                if m.group(1) in sent:
                    n[section] += 1
                else:
                    unsent.append("%s: %s" % (source.name, m.group(1)))
    if unsent:
        print("গোনা হয়নি, .notion.md-এ title নেই (%d):\n  - %s" % (len(unsent), "\n  - ".join(unsent)), file=sys.stderr)
    return n


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("temp")
    ap.add_argument("--app", required=True)
    ap.add_argument("--device", required=True)
    ap.add_argument("--start", required=True, type=datetime.fromisoformat)
    ap.add_argument("--testing-from", type=datetime.fromisoformat, help="প্রথম আইটেম চেকের সময়; build-এর সময় অনুমানে ঢোকে না")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--done", action="store_true")
    g.add_argument("--stopped", action="store_true")
    a = ap.parse_args()
    temp, now = Path(a.temp).expanduser(), datetime.now()
    if not temp.is_dir():
        sys.exit("ফোল্ডার নেই: %s" % temp)

    out = ["🧪 bug-hunter · " + a.app, "📱 ডিভাইস — " + a.device, "🕐 শুরুর সময় — " + when(a.start)]
    eta = None
    checklist = temp / "checklist.md"
    if checklist.exists():
        r = count(checklist)
        checked, failed, left = r["✅"] + r["🐞"], r["⏭"], len(r["open"])
        if a.done and left:
            sys.exit("শেষ বলা যাবে না: %dটা আইটেম বাকি" % left)
        out += ["📋 মোট চেকলিস্ট — %d" % (checked + failed + left), "✅ চেক হয়েছে — %d" % checked,
                "❌ ফেইল হয়েছে — %d" % failed, "⏳ বাকি আছে — %d" % left]
        if checked + failed >= MIN_CHECKED:
            eta = now + (now - (a.testing_from or a.start)) / (checked + failed) * left
    n = bugs(temp)
    tag = "" if a.done or a.stopped else " - [চলমান]"
    out += ["🐞 মোট বাগ — %d%s" % (sum(n.values()), tag), "🖼️ ইউআই বাগ — %d%s" % (n["UI"], tag),
            "⚙️ ফাংশনাল বাগ — %d%s" % (n["Functional"], tag), "🗄️ ডাটা বাগ — %d%s" % (n["Database"], tag)]
    if a.done:
        end = when(now)
    elif a.stopped:
        end = when(now) + " - [থেমেছে]"
    else:
        end = (when(eta) if eta else "হিসাব হচ্ছে") + " - [আনুমানিক]"
    out.append("🏁 শেষ সময় — " + end)
    print("\n".join(out))


if __name__ == "__main__":
    main()
