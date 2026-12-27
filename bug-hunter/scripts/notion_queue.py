#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""কোন বাগ Notion-এ কতদূর উঠেছে তার খাতা, যাতে মাঝপথে থামলেও কোনো বাগ না হারায়।

    python3 -I notion_queue.py open  <temp> --row <row-এর লিংক>
        row তৈরি হলে একবার। এর পর থেকে তোলা বাকি থাকলে run_gate.py রান শেষ মানবে না।
    python3 -I notion_queue.py doing <temp> line|comment "<title>" ["<title>" …]
        Notion-এ লেখার ঠিক আগে।
    python3 -I notion_queue.py done  <temp> line|comment "<title>" ["<title>" …]
        লেখা সফল হওয়ার সাথে সাথে। ছবি বা কোড কিছুই না থাকলে comment-ও done।
    python3 -I notion_queue.py skip  <temp> "<title>" --reason "আগেই আছে: <row>"
        যে বাগ এই row-তে উঠবে না।
    python3 -I notion_queue.py check <temp>
        যা বাকি। কিছু বাকি থাকলে exit 1।

বাগের তালিকা আসে <temp>/<module>.md থেকে, তাই খাতায় লিখতে ভুলে গেলেও বাকি হিসেবে ধরা পড়ে।
শুধু <temp>/notion-queue.json-এ লেখে।
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

NAME = "notion-queue.json"
TITLE = re.compile(r"^\s*- \[[ xX]\] .*?\*\*\[(.+?)\]\*\*")
SECTIONS = ("UI", "Functional", "Database")
STEPS = ("line", "comment")


def titles(temp):
    """<module>.md-এর UI/Functional/Database-এর সব বাগ, Probable-সহ।"""
    out = []
    for f in sorted(temp.glob("*.md")):
        if f.name.endswith(".notion.md") or f.name in ("checklist.md", "run.md", "changes.md"):
            continue
        inside = fenced = False
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                fenced = not fenced
            if fenced:
                continue
            if line.startswith(("# ", "## ")):
                inside = line.startswith("# ") and any(s in line for s in SECTIONS)
            m = TITLE.match(line)
            if m and inside and m.group(1) not in out:
                out.append(m.group(1))
    return out


def load(temp):
    path = temp / NAME
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def save(temp, q):
    # আগে পাশের ফাইলে, তারপর বদল: মাঝপথে বন্ধ হলেও খাতা আধখানা হয় না
    tmp = temp / (NAME + ".tmp")
    tmp.write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, temp / NAME)


def pending(temp):
    """প্রতিটা অসম্পূর্ণ বাগের এক লাইন। খাতা না থাকলে (Notion ছাড়া রান) খালি।"""
    temp = Path(temp)
    q = load(temp)
    if q is None:
        return []
    out = []
    for t in dict.fromkeys(titles(temp) + list(q["bugs"])):
        b = q["bugs"].get(t, {})
        if b.get("skip"):
            continue
        line, comment = b.get("line"), b.get("comment")
        if line == "doing":
            out.append("%s: লাইন তোলার মাঝে থেমেছে, আগে row পড়ে দেখুন উঠেছে কিনা" % t)
        elif line != "done":
            out.append("%s: Notion-এ ওঠেনি" % t)
        elif comment == "doing":
            out.append("%s: লাইন আছে; comment পাঠানোর মাঝে থেমেছে, আগে comment পড়ে দেখুন" % t)
        elif comment != "done":
            out.append("%s: লাইন আছে, ছবি/কোডের comment যায়নি" % t)
    return out


def report(temp):
    left = pending(temp)
    return "\n".join(["Notion-এ অসম্পূর্ণ বাগ: %d" % len(left)] + ["  - " + x for x in left])


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("open")
    p.add_argument("temp")
    p.add_argument("--row", required=True)
    for name in ("doing", "done"):
        p = sub.add_parser(name)
        p.add_argument("temp")
        p.add_argument("step", choices=STEPS)
        p.add_argument("title", nargs="+")
    p = sub.add_parser("skip")
    p.add_argument("temp")
    p.add_argument("title", nargs=1)
    p.add_argument("--reason", required=True)
    p = sub.add_parser("check")
    p.add_argument("temp")
    a = ap.parse_args()
    temp = Path(a.temp).expanduser()
    if not temp.is_dir():
        sys.exit("ফোল্ডার নেই: %s" % temp)
    q = load(temp)
    if a.cmd == "open":
        if q is None:
            # পুরোনো রানের continue: .notion.md-এ আছে মানে লাইন উঠেছে, comment অজানা
            sent = "\n".join(f.read_text(encoding="utf-8") for f in temp.glob("*.notion.md"))
            q = {"bugs": {t: {"line": "done", "comment": "doing"}
                          for t in titles(temp) if "[%s]" % t in sent}}
            q["split"] = not q["bugs"]  # পুরোনো রানের সাজানো বদলায় না (notion_pages.py)
        q["row"] = a.row
        save(temp, q)
        print("খাতা চালু: %s" % (temp / NAME))
        return
    if q is None:
        sys.exit("খাতা নেই। Notion row থাকলে আগে: open <temp> --row <লিংক>")
    if a.cmd == "check":
        print("row: %s\n%s" % (q["row"], report(temp)))
        sys.exit(1 if pending(temp) else 0)
    known = titles(temp)
    unknown = [t for t in a.title if t not in known]
    if unknown:
        sys.exit("<module>.md-এ এই title নেই, আগে সেখানে লিখুন (হুবহু): " + ", ".join(unknown))
    for t in a.title:
        b = q["bugs"].setdefault(t, {})
        if a.cmd == "skip":
            b["skip"] = a.reason
        else:
            if a.step == "comment" and b.get("line") != "done":
                sys.exit("আগে লাইন তুলুন: %s" % t)
            if a.cmd == "doing" and b.get(a.step) == "done":
                sys.exit("আগেই উঠেছে, আবার নয়: %s" % t)
            b[a.step] = a.cmd
    save(temp, q)
    print(report(temp))


if __name__ == "__main__":
    main()
