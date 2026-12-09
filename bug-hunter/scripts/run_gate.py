#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""পূর্ণ টেস্ট সত্যিই শেষ কিনা চেকলিস্ট ফাইল থেকে গোনে, আর শেষ না হলে থামা আটকায়।

    python3 -I run_gate.py check <temp>/checklist.md
        গোনে। সব শেষ হলে exit 0, বাকি থাকলে exit 1 আর কোনগুলো বাকি।
    python3 -I run_gate.py start <temp> --session <id>
        রান চালু: এখন থেকে এই সেশনে hook থামা আটকাবে। চালিয়ে গেলে আবার দিন।
    python3 -I run_gate.py pause --session <id> --reason "<কারণ>"
        সত্যিই থামতে হলে (ইউজার বলেছেন, ফোন খুলে গেছে)।
    python3 -I run_gate.py wait --session <id> --reason "<কী চলছে>"
        background-এ টেস্ট চলছে, তার ফলের অপেক্ষা: পরের একটা থামা ছাড় পায়।
    python3 -I run_gate.py hook
        Claude Code-এর Stop hook (stdin-এ JSON)। হাতে চালাতে হয় না।

শুধু ~/.bug-hunter/active/ এর ফাইলে লেখে; চেকলিস্ট কখনো বদলায় না।
"""
import argparse
import json
import re
import sys
from pathlib import Path

ACTIVE = Path.home() / ".bug-hunter" / "active"
MAX_STUCK = 3  # এতবার আটকেও চেকলিস্ট একটুও না এগোলে ছেড়ে দেয় (অসীম চক্র নয়)

ITEM = re.compile(r"^\s*- \[[ xX]\] ")
MARK = re.compile("✅|🐞|⏭|🙈")
SKIP = re.compile(r"⏭️?\s*\[(নিরাপত্তা|ইউজার|ডিভাইস|অনুমতি|সময়|অবস্থা)\]\s*\S")
MATRIX = re.compile(r"^\s*- ভাষা\s*[×xX]\s*theme\s*:\s*(.*)$")


def norm(text):
    # য় দুইভাবে লেখা যায় (এক অক্ষর বা য + নুকতা); মিলানোর আগে এক করা
    return text.replace("য়", "য়")


SKIP = re.compile(norm(SKIP.pattern))


def status_of(line):
    """আইটেমের অবস্থা: শেষ ' — ' এর পরের প্রথম চিহ্ন। নামের ভেতরের চিহ্ন ধরে না।"""
    for part in line.split(" — ")[1:]:
        m = MARK.match(part.strip())
        if m:
            return m.group(0), part.strip()
    return None, ""


def count(path):
    r = {"total": 0, "✅": 0, "🐞": 0, "⏭": 0, "🙈": 0,
         "open": [], "bad_skip": [], "no_retry": [], "matrix": []}
    lines = norm(Path(path).read_text(encoding="utf-8")).split("\n")
    head = [x for x in lines if x.startswith(">")]
    need_matrix = any("ভাষা:" in x and "theme:" in x for x in head)
    section, has_matrix, has_items = None, False, False

    def close():
        if need_matrix and section and has_items and not has_matrix:
            r["matrix"].append("%s: ভাষা×theme লাইন নেই" % section)

    fenced = False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        if line.startswith("#"):
            close()
            section = line.strip("# ").strip() if line.startswith("### ") else None
            has_matrix = has_items = False
            continue
        m = MATRIX.match(line)
        if m:
            has_matrix = True
            for pair in m.group(1).split(" · "):
                m2 = MARK.search(pair)
                skipped = m2 and m2.group(0) == "⏭"
                if "/" in pair and (not m2 or (
                        skipped and not SKIP.match(pair[m2.start():]))):
                    r["matrix"].append("%s: %s" % (section or n, pair.strip()))
            continue
        if not ITEM.match(line):
            continue
        r["total"] += 1
        mark, rest = status_of(line)
        short = "%d: %s" % (n, line.strip()[6:96])
        if mark is None:
            r["open"].append(short)
            has_items = True
            continue
        r[mark] += 1
        if mark != "🙈":
            has_items = True
        if mark == "⏭":
            if not SKIP.match(rest):
                r["bad_skip"].append(short)
            elif "↺" not in rest and not re.search(r"\[(নিরাপত্তা|ইউজার)\]", rest):
                r["no_retry"].append(short)
        if mark == "🙈" and len(rest.strip("🙈 ")) < 4:
            r["bad_skip"].append(short)
    close()
    return r


KINDS = (("open", "অবস্থা নেই"),
         ("matrix", "ভাষা×theme বাকি"),
         ("bad_skip", "⏭/🙈-এর কারণ নেই বা নির্দিষ্ট তালিকার নয়"),
         ("no_retry", "⏭ কিন্তু দ্বিতীয় চেষ্টা (↺) হয়নি"))


def pending(r):
    if not r["total"]:
        return 1
    return sum(len(r[k]) for k, _ in KINDS)


def report(r, limit=5):
    seen = r["✅"] + r["🐞"]
    out = ["মোট %d · দেখা %d (✅ %d, 🐞 %d) · বাদ ⏭ %d · লুকানো 🙈 %d"
           % (r["total"], seen, r["✅"], r["🐞"], r["⏭"], r["🙈"])]
    if not r["total"]:
        out.append("চেকলিস্টে কোনো আইটেম নেই।")
    for key, label in KINDS:
        if r[key]:
            out.append("%s: %d" % (label, len(r[key])))
            out += ["  - " + x for x in r[key][:limit]]
    out.append("ফল: বাকি নেই" if not pending(r) else "ফল: শেষ হয়নি, বাকি %d" % pending(r))
    return "\n".join(out)


def state_file(session):
    if not re.fullmatch(r"[A-Za-z0-9_-]{4,100}", session or ""):
        sys.exit("session id ঠিক নয়: %r" % session)
    return ACTIVE / (session + ".json")


def save(path, state):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")


def hook():
    """কোনো ভুল হলে থামতে দেয়: hook-এর নিজের সমস্যায় সেশন আটকানো চলবে না।"""
    data = json.load(sys.stdin)
    path = ACTIVE / (str(data.get("session_id")) + ".json")
    if not path.exists():
        return
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("paused"):
        return
    # Claude Code hook-কে background কাজের খবর দেয় না (2.1.129-এ দেখা), তাই wait লাগে
    if state.pop("wait", None):
        save(path, state)
        return
    temp = Path(state["temp"])
    if not temp.is_dir():
        return
    checklist = temp / "checklist.md"
    if checklist.exists():
        r = count(checklist)
        left, text = pending(r), report(r)
        if not left:
            path.unlink()
            return
    else:
        left, text = -1, "checklist.md এখনো বানানো হয়নি।"
    size = checklist.stat().st_mtime if checklist.exists() else 0
    same = state.get("left") == left and state.get("mtime") == size
    state["stuck"] = state.get("stuck", 0) + 1 if same else 1
    state["left"], state["mtime"] = left, size
    if state["stuck"] > MAX_STUCK:
        state["stuck"] = 0
        save(path, state)
        return
    save(path, state)
    here = Path(__file__).resolve()
    reason = (
        "bug-hunter: টেস্ট শেষ হয়নি, তাই থামা যাবে না।\n" + text + "\n\n"
        "এখন রিপোর্ট বা প্রশ্ন নয়, পরের বাকি আইটেম ধরুন।\n"
        "চেকলিস্ট: " + str(checklist) + "\n"
        "নিয়ম মনে না থাকলে পড়ুন: "
        + str(here.parent.parent / "references" / "inventory.md") + " (ধাপ ৭-ক)\n"
        "প্রমাণ ছাড়া ✅ বা ⏭ বসিয়ে সংখ্যা মেলাবেন না।\n"
        "background-এ টেস্ট সত্যিই চললে নিচের কমান্ডে pause-এর জায়গায় wait।\n"
        "ইউজার থামতে বলে থাকলে, বা ফোন/টুল সত্যিই বন্ধ হলে:\n"
        "python3 -I \"" + str(here) + "\" pause --session "
        + str(data.get("session_id")) + " --reason \"<কারণ>\"")
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


def main():
    for s in (sys.stdin, sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("checklist")
    p.add_argument("--all", action="store_true", help="বাকি সবগুলো দেখায়")
    p = sub.add_parser("start")
    p.add_argument("temp")
    p.add_argument("--session", required=True)
    for name in ("pause", "wait"):
        p = sub.add_parser(name)
        p.add_argument("--session", required=True)
        p.add_argument("--reason", required=True)
    sub.add_parser("hook")
    a = ap.parse_args()
    if a.cmd == "hook":
        try:
            hook()
        except Exception as e:
            print("bug-hunter hook: %s" % e, file=sys.stderr)
    elif a.cmd == "check":
        r = count(a.checklist)
        print(report(r, 10 ** 6 if a.all else 5))
        sys.exit(1 if pending(r) else 0)
    elif a.cmd == "start":
        temp = Path(a.temp).expanduser().resolve()
        if not temp.is_dir():
            sys.exit("ফোল্ডার নেই: %s" % temp)
        save(state_file(a.session), {"temp": str(temp)})
        print("রান চালু: %s" % temp)
    else:
        path = state_file(a.session)
        if not path.exists():
            sys.exit("এই সেশনে চালু রান নেই।")
        state = json.loads(path.read_text(encoding="utf-8"))
        state["paused" if a.cmd == "pause" else "wait"] = a.reason
        save(path, state)
        print("%s: %s" % ("রান থামানো" if a.cmd == "pause" else "একবার অপেক্ষা", a.reason))


if __name__ == "__main__":
    main()
