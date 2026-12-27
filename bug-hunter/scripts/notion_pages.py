#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""বাগ ১০০ পার হলে Notion row-এর ভেতরের "Bug List" টেবিলে কোন পেজে কোন group থাকবে তার হিসাব।

    python3 -I notion_pages.py plan  <temp> [--final]
        কোন পেজে কোন group, আর এখনকার অবস্থা থেকে কী সরাতে হবে।
        --final: রানের শেষে; কোনো পেজ ১০০ পার না হলেও অসমান ভাগ সমান করে।
    python3 -I notion_pages.py apply <temp> [--final] --url "UI 1=<লিংক>" …
        Notion-এ সরানো আর মিলানো শেষ হলে; নতুন পেজের লিংক রেকর্ড করে।
    python3 -I notion_pages.py head  <temp> "UI 1" [--running]
        ওই পেজের মাথার ছোট সামারি।

নিয়ম: নিশ্চিত বাগ ১০০ পর্যন্ত এক পেজ, টেবিল নেই। ১০০ পার হলে UI, Functional, Database আলাদা
পেজ; কোনো ভাগ ১০০ পার হলে সেটা সমান ভাগে। Group কখনো ভাঙে না। Probable Bug গোনা হয় না,
ভাগের শেষ পেজে থাকে। সংখ্যা আসে <module>.md আর <module>.notion.md থেকে।
অবস্থা থাকে <temp>/notion-queue.json-এর "pages"-এ।
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notion_header import TITLE  # noqa: E402
from notion_queue import SECTIONS, load, save  # noqa: E402

LIMIT = 100
LABEL = {"UI": "🖼️ ইউআই বাগ", "Functional": "⚙️ ফাংশনাল বাগ", "Database": "🗄️ ডাটা বাগ"}


def groups(temp):
    """{ভাগ: {group heading: Notion-এ ওঠা বাগের সংখ্যা}}, আর কোন ভাগে Probable আছে।"""
    out, probable = {s: {} for s in SECTIONS}, set()
    for sent_file in sorted(temp.glob("*.notion.md")):
        source = temp / (sent_file.name[: -len(".notion.md")] + ".md")
        if not source.exists():
            sys.exit("মূল ফাইল নেই: %s" % source)
        sent = sent_file.read_text(encoding="utf-8")
        section = group = None
        for line in source.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                group = line[4:].strip()
            elif line.startswith(("# ", "## ")):
                section = next((s for s in SECTIONS if line.startswith("# ") and s in line), None)
                group = None
            m = TITLE.match(line)
            if not (m and section and "[%s]" % m.group(1) in sent):
                continue
            if group and "Probable Bug" in group:
                probable.add(section)
            else:
                g = group or "(group ছাড়া)"
                out[section][g] = out[section].get(g, 0) + 1
    return out, probable


def split(sizes, parts):
    """পরপর group-গুলো parts ভাগে, যত সমান সম্ভব। প্রতিটা ভাগের শুরু-শেষ index ফেরত।"""
    n, total = len(sizes), [0]
    for s in sizes:
        total.append(total[-1] + s)
    # best[i] = প্রথম i-টা group সাজানোর সবচেয়ে কম (বর্গের যোগফল, কাটার জায়গা)
    best = [(0, [0])] + [None] * n
    for _ in range(parts):
        new = [None] * (n + 1)
        for i in range(1, n + 1):
            options = [(best[j][0] + (total[i] - total[j]) ** 2, best[j][1] + [i])
                       for j in range(i) if best[j]]
            new[i] = min(options) if options else None
        best = new
    cuts = best[n][1]
    return list(zip(cuts, cuts[1:]))


def target(found, probable):
    """[(পেজের নাম, ভাগ, ক্রম, [group])]; ১০০ পর্যন্ত হলে খালি।"""
    if sum(sum(g.values()) for g in found.values()) <= LIMIT:
        return []
    pages = []
    for k, section in enumerate(SECTIONS, 1):
        names, sizes = list(found[section]), list(found[section].values())
        if not names:
            if section in probable:
                pages.append((section, section, k * 10 + 1, []))
            continue
        parts = min(-(-sum(sizes) // LIMIT), len(names))
        while True:
            ranges = split(sizes, parts)
            if parts == len(names) or all(sum(sizes[a:b]) <= LIMIT for a, b in ranges):
                break
            parts += 1
        for i, (a, b) in enumerate(ranges, 1):
            pages.append((section if parts == 1 else "%s %d" % (section, i), section, k * 10 + i, names[a:b]))
    return pages


def current(q, found):
    """সেভ করা পেজ; পরে যোগ হওয়া group ওই ভাগের শেষ পেজে আছে ধরে।"""
    pages = [dict(p, groups=list(p["groups"])) for p in q.get("pages", [])]
    for section in SECTIONS:
        mine = [p for p in pages if p["section"] == section]
        placed = {g for p in mine for g in p["groups"]}
        if mine:
            mine[-1]["groups"] += [g for g in found[section] if g not in placed]
    return pages


def decide(q, found, probable, final):
    """(রাখার মতো পেজ, নতুন সাজানো লাগবে কিনা)। চলতে চলতে বারবার সরানো হয় না।"""
    have = current(q, found)
    # পেজে যে ক্রমে আছে সেই ক্রমেই ভাগ, যাতে কম group সরাতে হয়
    ordered = {}
    for s in SECTIONS:
        placed = [g for p in have if p["section"] == s for g in p["groups"] if g in found[s]]
        ordered[s] = {g: found[s][g] for g in placed + [g for g in found[s] if g not in placed]}
    want = target(ordered, probable)
    if not want:
        # একবার টেবিল হলে বাগ কমলেও আর ফেরানো হয় না
        return have, False
    size = lambda p: sum(found[p["section"]].get(g, 0) for g in p["groups"])  # noqa: E731
    pages, changed = [], False
    for section in SECTIONS:
        old = [p for p in have if p["section"] == section]
        new = [{"name": n, "section": s, "order": o, "groups": g} for n, s, o, g in want if s == section]
        full = any(size(p) > LIMIT for p in old)
        if new and (not old or ((full or final) and [p["groups"] for p in old] != [p["groups"] for p in new])):
            for i, p in enumerate(new):
                p["url"] = old[i].get("url", "") if i < len(old) else ""
            pages, changed = pages + new, True
        else:
            pages += old
    return pages, changed


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("plan", "apply", "head"):
        p = sub.add_parser(name)
        p.add_argument("temp")
        if name == "head":
            p.add_argument("page")
            p.add_argument("--running", action="store_true")
        else:
            p.add_argument("--final", action="store_true")
        if name == "apply":
            p.add_argument("--url", action="append", default=[])
    a = ap.parse_args()
    temp = Path(a.temp).expanduser()
    q = load(temp) if temp.is_dir() else sys.exit("ফোল্ডার নেই: %s" % temp)
    if q is None:
        sys.exit("খাতা নেই। আগে: notion_queue.py open <temp> --row <লিংক>")
    if not q.get("split"):
        print("পুরোনো রানের row: সাজানো বদলাবে না, আগের মতো এক পেজেই যোগ করুন।")
        return
    found, probable = groups(temp)
    total = sum(sum(g.values()) for g in found.values())

    if a.cmd == "head":
        pages = current(q, found)
        page = next((p for p in pages if p["name"] == a.page), None)
        if page is None:
            sys.exit("এই নামে পেজ নেই: %s (আছে: %s)" % (a.page, ", ".join(p["name"] for p in pages) or "কোনোটাই না"))
        same = [p for p in pages if p["section"] == page["section"]]
        tag = " - [চলমান]" if a.running else ""
        here = sum(found[page["section"]].get(g, 0) for g in page["groups"])
        label = LABEL[page["section"]]
        if len(same) == 1:
            print("%s — %d%s" % (label, here, tag))
        else:
            print("%s · ভাগ %d/%d" % (label, same.index(page) + 1, len(same)))
            print("🐞 এই পেজের বাগ — %d%s" % (here, tag))
            print("📊 সব %s — %d%s" % (label.split(" ", 1)[1], sum(found[page["section"]].values()), tag))
        return

    pages, changed = decide(q, found, probable, a.final)
    if a.cmd == "apply":
        urls = dict(u.split("=", 1) for u in a.url if "=" in u)
        for p in pages:
            p["url"] = urls.pop(p["name"], p.get("url", ""))
        if urls:
            sys.exit("এই নামের পেজ পরিকল্পনায় নেই: " + ", ".join(urls))
        missing = [p["name"] for p in pages if not p["url"]]
        if missing:
            sys.exit("লিংক দিন (--url \"নাম=লিংক\"): " + ", ".join(missing))
        q["pages"] = pages
        save(temp, q)
        print("রেকর্ড হলো: " + (", ".join(p["name"] for p in pages) or "এক পেজ, টেবিল নেই"))
        return

    print("নিশ্চিত বাগ: %d (%s)" % (total, ", ".join("%s %d" % (s, sum(found[s].values())) for s in SECTIONS)))
    if not pages:
        print("এক পেজেই, টেবিল লাগবে না।")
        return
    have = {(p["section"], g): p["name"] for p in current(q, found) for g in p["groups"]}
    print("সাজানো বদলাবে:" if changed else "কিছু সরাতে হবে না। এখনকার পেজ:")
    for p in pages:
        size = sum(found[p["section"]].get(g, 0) for g in p["groups"])
        print("- %s (Order %d, %dটা বাগ)%s" % (p["name"], p["order"], size, "" if p.get("url") else " [নতুন পেজ]"))
        for g in p["groups"]:
            # একই নামের পুরোনো পেজ থেকে নাম বদল (UI → UI 1) সরানো নয়
            old = have.get((p["section"], g))
            old_url = next((x.get("url") for x in q.get("pages", []) if x["name"] == old), None)
            move = changed and (old is None or old_url != p.get("url"))
            print("    %s%s" % (g, "  ← সরান: %s থেকে" % (old or "মূল পেজ") if move else ""))
        if size > LIMIT:
            print("    ⚠️ একটা group-ই %d পার, ভাঙা যায় না; group ছোট করুন।" % LIMIT)
    last = {p["section"]: p["name"] for p in pages}
    if probable:
        print("Probable Bug থাকবে: " + ", ".join(last[s] for s in SECTIONS if s in probable)
              + (" (অন্য পেজে থাকলে সরান)" if changed else ""))


if __name__ == "__main__":
    main()
