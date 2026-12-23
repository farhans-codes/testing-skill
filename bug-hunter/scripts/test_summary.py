#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""খসড়া চেকলিস্ট গুনে টেস্টের সামারি ছাপে: কয়টা আইটেম, কত সময়, কয়টা সেশনে ভাগ।

    python3 -I test_summary.py <temp>/checklist.md --free <ফ্রি ডিভাইস কয়টা>
        [--since "<কখন থেকে · কয়টা commit · প্রথমটা>"] [--ask "<কী কী অনুমতি লাগবে>"]
        [--notion-pending] [--sessions N]   (N সর্বোচ্চ ৩)

ভাগ হয় `# ` শিরোনাম (ফিচার) ধরে। আউটপুট হুবহু turn-এর শেষ বার্তা। শুধু পড়ে।
"""
import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_gate import ITEM, is_critical, norm, status_of  # noqa: E402

PER_HOUR = 200      # আসল রান থেকে: One Ummah 22/12/26, ১ ডিভাইসে ১৬ ঘণ্টায় ~৩৫০০
PER_SESSION = 300   # প্রায় ২ ঘণ্টার কাজ
CRITICAL_PER_HOUR = 60      # অনুমান, এখনো মাপা হয়নি: প্রতিটা আইটেমে কয়েকটা ধাপ
CRITICAL_PER_SESSION = 130  # পুরো ক্রিটিক্যাল তালিকা এক সেশনেই
TIERS = (("🔴", "ভাঙলে release আটকাবে"), ("🟠", "বড় feature"), ("🟡", "বাকি মূল কাজ"))
MAX_SESSIONS = 3    # এর বেশি একসাথে চললে PC নিতে পারে না (ইউজারের সীমা, 23/12/26)
SETUP = 0.5


def bn(x):
    return str(x).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))


def hours(items):
    half = max(1, math.ceil((items / PER_HOUR + SETUP) * 2 - 0.2))
    n = half // 2
    if half % 2 == 0:
        return bn(n) + " ঘণ্টা"
    return {0: "আধ ঘণ্টা", 1: "দেড় ঘণ্টা", 2: "আড়াই ঘণ্টা"}.get(n, "সাড়ে %s ঘণ্টা" % bn(n))


def modules(path):
    out, name, fenced = [], None, False
    for line in norm(Path(path).read_text(encoding="utf-8")).split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        elif fenced:
            continue
        elif line.startswith("# "):
            name = line[2:].strip()
        elif ITEM.match(line) and status_of(line)[0] != "🙈":
            if not out or out[-1][0] != (name or "অন্যান্য"):
                out.append([name or "অন্যান্য", 0])
            out[-1][1] += 1
    return out


def size(part):
    return sum(c for _, c in part)


def split(mods, k):
    """ফিচারের ক্রম রেখে বড়জোর k ভাগ, যাতে সবচেয়ে বড় ভাগটা যত ছোট হয়।"""
    def pack(cap):
        parts = [[]]
        for m in mods:
            if parts[-1] and size(parts[-1]) + m[1] > cap:
                parts.append([])
            parts[-1].append(m)
        return parts

    lo, hi = max(c for _, c in mods), size(mods)
    while lo < hi:
        mid = (lo + hi) // 2
        if len(pack(mid)) <= k:
            hi = mid
        else:
            lo = mid + 1
    return pack(lo)


def names(mods, limit, sep=", "):
    more = len(mods) - limit
    return sep.join(m[0] for m in mods[:limit]) + (" আর আরও %sটা" % bn(more) if more > 0 else "")


def tiers(mods):
    """ক্রিটিক্যাল তালিকার `# 🔴 …` শিরোনাম ধরে টেবিল।"""
    out = ["| ধাপ | কী টেস্ট হবে | চেকলিস্ট |", "|---|---|:-:|"]
    for mark, label in TIERS:
        part = [m for m in mods if m[0].startswith(mark)]
        if part:
            out.append("| %s %s | %s | %sটা |" % (
                mark, label, names([[m[0][1:].strip(), m[1]] for m in part], 20, " · ").replace("|", "/"),
                bn(size(part))))
    return out


def main():
    global PER_HOUR, PER_SESSION
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("checklist")
    ap.add_argument("--free", type=int, required=True)
    ap.add_argument("--since")
    ap.add_argument("--ask")
    ap.add_argument("--notion-pending", action="store_true")
    ap.add_argument("--sessions", type=int)
    a = ap.parse_args()
    mods = modules(a.checklist)
    if not mods:
        sys.exit("চেকলিস্টে কোনো আইটেম নেই।")
    critical = is_critical(a.checklist)
    if critical:
        PER_HOUR, PER_SESSION = CRITICAL_PER_HOUR, CRITICAL_PER_SESSION
    total = size(mods)
    want = a.sessions or math.ceil(total / PER_SESSION)
    parts = split(mods, max(1, min(want, MAX_SESSIONS)))
    k = len(parts)
    est = total / PER_HOUR + SETUP
    scope = "ছোট" if est <= 2 else "বড়" if est <= 6 else "খুব বড়"

    out = ["### 📊 টেস্টের সামারি" + (" · ক্রিটিক্যাল" if critical else ""), "",
           "**%sটা চেকলিস্ট** · ১টা ডিভাইসে প্রায় **%s** · %s" % (
               bn(total), hours(total),
               "শুধু জরুরি জিনিসগুলো" if critical else "পরিধি " + scope)]
    if a.since:
        out += ["", "🕐 " + a.since]
    if critical:
        out += [""] + tiers(mods)
    if k == 1:
        out += ([] if critical else ["", "**কী টেস্ট হবে:** " + names(mods, 8)]) + ["",
                "👉 **সাজেশন:** " + ("ভাগ করার দরকার নেই, ১টা সেশন আর ১টা ডিভাইসই যথেষ্ট।"
                                    if total <= PER_SESSION else "এবার ১টা সেশনে, ১টা ডিভাইসেই চলবে।")]
    else:
        out += ["", "#### 👉 সাজেশন: %sটা সেশনে ভাগ, প্রায় %s" % (bn(k), hours(max(map(size, parts)))), "",
                "| সেশন | কী টেস্ট হবে | চেকলিস্ট | সময় |", "|:-:|---|:-:|:-:|"]
        out += ["| %s | %s | %sটা | %s |" % (bn(i), names(p, 6).replace("|", "/"), bn(size(p)), hours(size(p)))
                for i, p in enumerate(parts, 1)]
        line = "📱 %sটা ডিভাইস লাগবে, এখন ফ্রি **%sটা**" % (bn(k), bn(a.free))
        if k == 3:
            line += "। ২টা সেশনে করলে প্রায় %s" % hours(max(map(size, split(mods, 2))))
        out += ["", line + "।"]
    if not critical and max(map(size, parts)) > 2 * PER_SESSION:
        out += ["", "⏱️ আরও কম সময়ে চাইলে শুধু জরুরি ফিচারগুলোর নাম বলুন, বা `since <তারিখ>` দিয়ে শুধু নতুন বদলটুকু।"]
    ask = []
    if k > 1:
        ask.append("**এভাবে ভাগ করব, নাকি এক সেশনেই চালাব?**")
    if a.ask:
        ask.append("**এগুলো করতে পারি?** %s" % a.ask.rstrip("। "))
    if critical:
        text = Path(a.checklist).read_text(encoding="utf-8")
        need = [label for tag, label in (("[পুরোনো APK]", "আগের version-এর APK"),
                                         ("[login]", "login করা টেস্ট account")) if tag in text]
        if need:
            ask.append("**থাকলে দিন:** %s (না থাকলে ওই অংশটুকু শেষে যাবে)" % " আর ".join(need))
    if a.notion_pending:
        ask.append("**Notion লিংক** দিন, না লাগলে \"লাগবে না\" লিখুন")
    if ask:
        out += ["", "#### আপনার কাছে জানতে চাই", ""]
        out += ["%d. %s" % (i, x) for i, x in enumerate(ask, 1)]
        out += ["", "_উত্তর না দিলে %s।_" % (
            "ভাগ না করে এই সেশনেই পুরো টেস্ট (%sটা) শুরু হবে, প্রায় %s" % (bn(total), hours(total))
            if k > 1 else "টেস্ট শুরু হয়ে যাবে")]
    print("\n".join(out))


if __name__ == "__main__":
    main()
