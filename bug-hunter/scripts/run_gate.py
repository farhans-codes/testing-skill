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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import notion_queue  # noqa: E402

ACTIVE = Path.home() / ".bug-hunter" / "active"
MAX_STUCK = 3  # এতবার আটকেও চেকলিস্ট একটুও না এগোলে ছেড়ে দেয় (অসীম চক্র নয়)

ITEM = re.compile(r"^\s*- \[[ xX]\] ")
MARK = re.compile("✅|🐞|⏭|🙈")
SKIP = re.compile(r"⏭️?\s*\[(নিরাপত্তা|ইউজার|ডিভাইস|অনুমতি|সময়|অবস্থা)\]\s*\S")
MATRIX = re.compile(r"^\s*- ভাষা\s*[×xX]\s*theme\s*:\s*(.*)$")
VISUAL = re.compile(r"^\s*- \[[ xX]\] 👁\ufe0f?\s*চেহারা")


def norm(text):
    # য় দুইভাবে লেখা যায় (এক অক্ষর বা য + নুকতা); মিলানোর আগে এক করা
    return text.replace("য়", "য়")


SKIP = re.compile(norm(SKIP.pattern))

# Full runs declare each applicable comparison independently. A screen can have
# several instances of a kind. The critic checks coverage against the inventory.
MEASURE = r"\d+(?:[.,]\d+)?\s*(?:px|dp|pt|sp|%)"
REVIEWS = {
    "🔗 সমতুল্য": (
        rf"{MEASURE}.*?(?:→|->).*?{MEASURE}.*?ফল\s*[:=]\s*\S",
        "উৎসের মাপ → গন্তব্যের মাপ ও ফল=<পার্থক্যের ব্যাখ্যা>",
    ),
    "📐 মাপ": (MEASURE, "ফাঁক, icon, লেখা ও baseline-এর মাপ"),
    "📐 অনুপাত": (
        rf"X\s*=\s*\d+(?:[.,]\d+)?\s*/\s*{MEASURE}\s+"
        rf"Y\s*=\s*\d+(?:[.,]\d+)?\s*/\s*{MEASURE}\s+"
        rf"icon\s*=\s*{MEASURE}\s+text\s*=\s*{MEASURE}",
        "X=<বাঁ>/<ডান>px Y=<উপর>/<নিচ>px icon=<দৃশ্যমান উচ্চতা>px text=<অক্ষরের উচ্চতা>px",
    ),
    "🎚 রং-গভীরতা": (r"#[0-9a-f]{6,8}\b|\d+(?:[.,]\d+)?\s*:\s*1", "রঙের hex বা contrast"),
    "↕ scroll সীমা": (MEASURE, "শেষ উপাদান থেকে দৃশ্যমান কিনারা পর্যন্ত ফাঁক"),
    "🎞 পরিবর্তন": (r"→|->", "আগের ছবি → মাঝের frame → পরের ছবি"),
    "🔤 লেখা": (r"→|->", "একই তথ্যের নমুনা → বর্তমান, line break, format ও hierarchy"),
}


def review_item(line, mark, rest, seen, issues, n):
    label = ITEM.sub("", line).split(" — ")[0].replace("\ufe0f", "").strip()
    kind = label.partition(":")[0].strip()
    if kind not in REVIEWS:
        return
    seen.add(kind)
    pattern, hint = REVIEWS[kind]
    if not label.partition(":")[2].strip():
        issues.append(f"{n}: {kind}: কোন অংশ পরীক্ষা করেছেন লিখুন")
    if mark in ("✅", "🐞") and not re.search(pattern, rest, re.I):
        issues.append(f"{n}: {kind}: {hint} লিখুন")


def is_critical(path):
    """`critical` মোডের চেকলিস্ট: চেহারা আর ভাষা×theme-এর প্রমাণ লাগে না।"""
    return any(x.startswith("> ক্রিটিক্যাল চেকলিস্ট")
               for x in Path(path).read_text(encoding="utf-8").split("\n")[:12])


def status_of(line):
    """আইটেমের অবস্থা: শেষ ' — ' এর পরের প্রথম চিহ্ন। নামের ভেতরের চিহ্ন ধরে না।"""
    for part in line.split(" — ")[1:]:
        m = MARK.match(part.strip())
        if m:
            return m.group(0), part.strip()
    return None, ""


def count(path, *, full=False):
    r = {"total": 0, "✅": 0, "🐞": 0, "⏭": 0, "🙈": 0,
         "open": [], "bad_skip": [], "no_retry": [], "matrix": [], "visual": [], "reviews": []}
    seen_reviews = set()
    lines = norm(Path(path).read_text(encoding="utf-8")).split("\n")
    content = []
    fenced = False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            content.append((n, line))
    head = [x for _, x in content if x.startswith(">")]
    need_matrix = full or any(("ভাষা:" in x and "theme:" in x) or "পূর্ণ টেস্ট" in x for x in head)
    need_matrix |= any(MATRIX.match(line) or re.match(r"^#+\s*ভাষা\s*[×xX]\s*theme", line)
                       for _, line in content)
    section, has_matrix, has_items, has_visual = None, False, False, False
    saw_screen = False

    def close():
        if need_matrix and section and has_items and not has_matrix:
            r["matrix"].append("%s: ভাষা×theme লাইন নেই" % section)
        if need_matrix and section and has_items and not has_visual:
            r["visual"].append(
                "%s: আলাদা 👁 চেহারা — ✅/🐞 নমুনা → বর্তমান, background ও shadow-এর মিল/অমিল এবং ছবির নাম লিখুন। "
                "গন্তব্য একত্র করবেন না। আলাদা ### ও - ভাষা×theme: লাইন দিন।" % section)

    for n, line in content:
        if line.startswith("#"):
            close()
            section = line.strip("# ").strip() if line.startswith("### ") else None
            has_matrix = has_items = has_visual = False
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
        if section:
            saw_screen = True
        mark, rest = status_of(line)
        if full:
            review_item(line, mark, rest, seen_reviews, r["reviews"], n)
        if VISUAL.match(line) and mark:
            comparison = re.search(r"\S\s*(?:→|->)\s*\S", rest[1:])
            has_visual |= mark == "⏭" or (mark in ("✅", "🐞") and bool(comparison))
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
    if need_matrix and r["✅"] + r["🐞"] and not saw_screen:
        r["visual"].append("প্রতিটি দৃশ্যমান স্ক্রিনের জন্য আলাদা ### শিরোনাম দিন")
    if full and r["✅"] + r["🐞"]:
        for kind, (_, hint) in REVIEWS.items():
            if kind not in seen_reviews:
                r["reviews"].append(
                    f"{kind}: <স্থান> — প্রতিটি প্রযোজ্য স্থানের জন্য {hint} লিখুন। "
                    "পরিধিতে একেবারেই না থাকলে 🙈 ও কারণ দিন।")
    return r


KINDS = (("open", "অবস্থা নেই"),
         ("reviews", "তুলনার প্রমাণ বাকি"),
         ("visual", "চেহারা যাচাই বাকি"),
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


def summary_missing(state, last):
    """টেস্ট শুরুর আগে সামারি turn-এর শেষ বার্তায় গেছে কিনা। গেলে state-এ "now" বসায়।"""
    if state.get("summary") or not state.get("temp") or not isinstance(last, str):
        return False
    checklist = Path(state["temp"]) / "checklist.md"
    if not checklist.exists():
        return False
    r = count(checklist)
    if (not r["total"] or r["✅"] + r["🐞"] + r["⏭"]
            or checklist.read_text(encoding="utf-8").startswith("> part ")):
        state["summary"] = "done"  # continue বা part: সামারি লাগে না
        return False
    if "টেস্টের সামারি" in last:
        state["summary"] = "now"
        return False
    state["summary_tries"] = state.get("summary_tries", 0) + 1
    if state["summary_tries"] > MAX_STUCK:
        state["summary"] = "done"
        return False
    return True


def hook():
    """কোনো ভুল হলে থামতে দেয়: hook-এর নিজের সমস্যায় সেশন আটকানো চলবে না।"""
    data = json.load(sys.stdin)
    path = ACTIVE / (str(data.get("session_id")) + ".json")
    here = Path(__file__).resolve()
    sid = str(data.get("session_id"))
    if not path.exists():
        # skill চালু (hook আছে) কিন্তু start হয়নি: চেকলিস্ট ছাড়া পূর্ণ টেস্ট শেষ বলা যাবে না
        state = {"temp": None, "stuck": 1}
        save(path, state)
        print(json.dumps({"decision": "block", "reason": (
            "bug-hunter: রান চালু (start) হয়নি, চেকলিস্টও নেই।\n"
            "পূর্ণ টেস্ট (A + C) হলে: inventory.md ধরে <temp>/checklist.md বানান, তারপর\n"
            "python3 -I \"" + str(here) + "\" start <temp> --session " + sid + "\n"
            "আর সব আইটেম শেষ করুন।\n"
            "শুধু Mode A/B/D, বা ইউজার থামতে বলেছেন হলে:\n"
            "python3 -I \"" + str(here) + "\" pause --session " + sid + " --reason \"<মোড বা কারণ>\"")},
            ensure_ascii=False))
        return
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("paused"):
        return
    if summary_missing(state, data.get("last_assistant_message")):
        save(path, state)
        print(json.dumps({"decision": "block", "reason": (
            "bug-hunter: চেকলিস্ট হয়েছে, কিন্তু ইউজার সামারি পাননি (মাঝপথে লেখা হলে অ্যাপ সেটা ছোট করে ফেলে)।\n"
            "এখন এটা চালান, আর আউটপুট হুবহু এই turn-এর শেষ বার্তা হিসেবে দিন, আর কিছু নয়:\n"
            "python3 -I \"" + str(here.parent / "test_summary.py") + "\" \""
            + str(Path(state["temp"]) / "checklist.md") + "\" --free <ফ্রি ডিভাইস কয়টা>\n"
            "নিয়ম: " + str(here.parent.parent / "references" / "plan.md") + " (ধাপ ২)")},
            ensure_ascii=False))
        return
    if state.get("summary") == "now":
        state["summary"] = "done"
        state.pop("wait", None)
        save(path, state)
        return
    # Claude Code hook-কে background কাজের খবর দেয় না (2.1.129-এ দেখা), তাই wait লাগে
    if state.pop("wait", None):
        save(path, state)
        return
    if not state.get("temp"):
        state["stuck"] = state.get("stuck", 0) + 1
        save(path, state)
        if state["stuck"] > MAX_STUCK:
            state["paused"] = "start হয়নি, %d বার আটকে ছেড়ে দেওয়া" % MAX_STUCK
            save(path, state)
            return
        print(json.dumps({"decision": "block", "reason":
            "bug-hunter: এখনো start হয়নি। চেকলিস্ট বানিয়ে start করুন, নয়তো pause --reason দিন।"},
            ensure_ascii=False))
        return
    temp = Path(state["temp"])
    if not temp.is_dir():
        return
    checklist = temp / "checklist.md"
    if checklist.exists():
        r = count(checklist, full=not is_critical(checklist))
        unsent = notion_queue.pending(temp)
        left, text = pending(r) + len(unsent), report(r)
        if unsent:
            text += "\n" + notion_queue.report(temp)
        if not left:
            path.unlink()
            return
    else:
        left, text = -1, "checklist.md এখনো বানানো হয়নি।"
    size = sum(f.stat().st_mtime for f in (checklist, temp / notion_queue.NAME) if f.exists())
    same = state.get("left") == left and state.get("mtime") == size
    state["stuck"] = state.get("stuck", 0) + 1 if same else 1
    state["left"], state["mtime"] = left, size
    if state["stuck"] > MAX_STUCK:
        state["stuck"] = 0
        save(path, state)
        return
    save(path, state)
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
        + sid + " --reason \"<কারণ>\"")
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


def main():
    for s in (sys.stdin, sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("checklist")
    p.add_argument("--full", action="store_true", help="পূর্ণ টেস্টে শিরোনাম অসম্পূর্ণ হলেও চেহারা ও ভাষা×theme যাচাই করে")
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
        r = count(a.checklist, full=a.full)
        print(report(r, 10 ** 6 if a.all else 5))
        sys.exit(1 if pending(r) else 0)
    elif a.cmd == "start":
        temp = Path(a.temp).expanduser().resolve()
        if not temp.is_dir():
            sys.exit("ফোল্ডার নেই: %s" % temp)
        save(state_file(a.session), {"temp": str(temp)})
        print("রান চালু: %s" % temp)
        if notion_queue.pending(temp):
            print("আগে এগুলো শেষ করুন, তারপর পরের আইটেম (notion.md ধাপ ৪-ক):\n" + notion_queue.report(temp))
    else:
        path = state_file(a.session)
        if not path.exists():
            sys.exit("এই সেশনে চালু রান নেই।")
        state = json.loads(path.read_text(encoding="utf-8"))
        state["paused" if a.cmd == "pause" else "wait"] = a.reason
        save(path, state)
        print("%s: %s" % ("রান থামানো" if a.cmd == "pause" else "একবার অপেক্ষা", a.reason))
        if a.cmd == "pause" and state.get("temp") and notion_queue.pending(state["temp"]):
            print(notion_queue.report(state["temp"]))


if __name__ == "__main__":
    main()
