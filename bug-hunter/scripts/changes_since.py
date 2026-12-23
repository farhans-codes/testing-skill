#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""একটা তারিখ-সময়ের পর থেকে branch-এ কী কী বদলেছে বের করে। শুধু পড়ে, git-এ কিছু বদলায় না।

    python3 -I changes_since.py <repo> "15/12/26 3:30 PM" [--ref <branch>]

তারিখ: DD/MM/YY, DD/MM/YYYY বা YYYY-MM-DD। সময় ঐচ্ছিক (3:30 PM, 3 PM, 15:30); না দিলে রাত 12:00 AM।
ভিত্তি = ওই সময়ের ঠিক আগে branch যেখানে ছিল (first-parent), তাই আগে লেখা কিন্তু পরে
merge হওয়া কাজও ধরা পড়ে। exit 0 = বদল আছে, 1 = কোনো commit নেই, 2 = ইনপুট ভুল।
"""
import argparse
import re
import subprocess
import sys
from datetime import datetime

EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
DATE = re.compile(r"(\d{1,4})[-/.](\d{1,2})[-/.](\d{1,4})(?:[\sT,]+(.+))?$")
TIME = re.compile(r"(\d{1,2})(?::(\d{2}))?\s*([ap]m)?$", re.I)


def fail(text):
    print(text, file=sys.stderr)
    sys.exit(2)


def parse(text):
    m = DATE.match(text.strip())
    if not m:
        fail("তারিখ বোঝা যায়নি: %r (যেমন 15/12/26 বা 15/12/26 3:30 PM)" % text)
    a, month, c = int(m[1]), int(m[2]), int(m[3])
    year, day = (a, c) if len(m[1]) == 4 else (c, a)
    if year < 100:
        year += 2000
    hour = minute = 0
    if m[4]:
        t = TIME.match(m[4].strip())
        if not t or (t[2] is None and t[3] is None):
            fail("সময় বোঝা যায়নি: %r (যেমন 3:30 PM বা 15:30)" % m[4])
        hour, minute = int(t[1]), int(t[2] or 0)
        if t[3]:
            if not 1 <= hour <= 12:
                fail("সময় ঠিক নয়: %r" % m[4])
            hour = hour % 12 + (12 if t[3].lower() == "pm" else 0)
    try:
        return datetime(year, month, day, hour, minute)
    except ValueError:
        fail("এমন তারিখ বা সময় নেই: %r" % text)


def show(t):
    return "%s %d:%s" % (t.strftime("%d/%m/%y"), t.hour % 12 or 12, t.strftime("%M %p"))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("since")
    ap.add_argument("--ref", default="HEAD")
    a = ap.parse_args()

    def git(*args):
        r = subprocess.run(["git", "-C", a.repo, "-c", "core.quotepath=off", *args],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            fail("git: " + r.stderr.strip())
        return r.stdout.strip("\n")

    since = parse(a.since)
    if since > datetime.now():
        fail("সময়টা ভবিষ্যতের: " + show(since))
    head = git("rev-parse", "--verify", "--end-of-options", a.ref + "^{commit}")
    # --before-এ "সময়ের আগে" কড়া রাখতে এক সেকেন্ড কম: ঠিক ওই সময়ের commit-ও বদলের ভেতরে
    base = git("rev-list", "-1", "--first-parent", "--before=%d" % (since.timestamp() - 1), head)
    log = git("log", "--no-merges", "--format=%ct%x09%h%x09%s", (base + ".." if base else "") + head)
    commits = sorted((int(c[0]), c[1], c[2]) for c in (x.split("\t", 2) for x in log.splitlines()))
    dirty = git("status", "--porcelain") if a.ref == "HEAD" else ""

    print("কখন থেকে: %s" % show(since))
    print("ভিত্তি: %s → এখন: %s" % (base[:9] or "শুরু থেকে", head[:9]))
    if dirty:
        print("commit না-করা বদল: %dটা ফাইল (build-এ থাকবে)" % len(dirty.splitlines()))
    if not commits:
        t, h, s = git("log", "-1", "--format=%ct%x09%h%x09%s", head).split("\t", 2)
        print("এই সময়ের পরে কোনো commit নেই। শেষ commit: %s · %s \"%s\"" % (show(datetime.fromtimestamp(int(t))), h, s))
        sys.exit(1)
    print("commit: %dটা" % len(commits))
    for t, h, s in commits:
        old = "  (আগে লেখা, পরে merge)" if t < since.timestamp() else ""
        print("  %s · %s · %s%s" % (show(datetime.fromtimestamp(t)), h, s, old))
    files = git("diff", "--name-status", "-M", base or EMPTY_TREE, head).splitlines()
    print("\nফাইল: %dটা (A নতুন, M বদল, D মোছা, R নাম বদল)" % len(files))
    print("\n".join("  " + f for f in files))
    if dirty:
        print("\ncommit না-করা:\n" + dirty)


if __name__ == "__main__":
    main()
