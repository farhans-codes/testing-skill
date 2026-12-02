#!/usr/bin/env python3
"""Phase 3: bugs.json-এর বাগগুলোকে ক্যাটাগরিতে ভাগ করে।

চালানো:  python3 -I data/categorize.py
ইনপুট:   data/bugs.json, data/taxonomy_rules.json
আউটপুট:  data/bug_categories.json (id -> category), data/taxonomy.md

নিয়ম:
  1. taxonomy_rules.json-এর "assignments"-এ id থাকলে সেটাই চূড়ান্ত (হাতে যাচাই করা)।
  2. না থাকলে (নতুন বাগ) keyword গুনে অনুমান করা হয়, আর taxonomy.md-তে
     "যাচাই দরকার" তালিকায় দেখানো হয়।
  3. rules-এর যেকোনো id bugs.json-এ না থাকলে স্ক্রিপ্ট ব্যর্থ হয়।
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent


def expand(ids):
    """["QM-072..QM-074", "OU-001"] -> ["QM-072", "QM-073", "QM-074", "OU-001"]"""
    out = []
    for item in ids:
        m = re.fullmatch(r"([A-Z]+)-(\d+)\.\.([A-Z]+)-(\d+)", item)
        if not m:
            out.append(item)
            continue
        if m.group(1) != m.group(3):
            raise ValueError(f"রেঞ্জের দুই পাশে ভিন্ন prefix: {item}")
        width = len(m.group(2))
        for n in range(int(m.group(2)), int(m.group(4)) + 1):
            out.append(f"{m.group(1)}-{n:0{width}d}")
    return out


def compact(ids):
    """পরপর id-গুলোকে রেঞ্জে ছোট করে দেখায়।"""
    parsed = [(i.split("-")[0], int(i.split("-")[1]), i) for i in ids]
    out, k = [], 0
    while k < len(parsed):
        j = k
        while (j + 1 < len(parsed) and parsed[j + 1][0] == parsed[k][0]
               and parsed[j + 1][1] == parsed[j][1] + 1):
            j += 1
        out.append(parsed[k][2] if j - k < 2 else f"{parsed[k][2]}…{parsed[j][2]}")
        if j - k == 1:
            out.append(parsed[j][2])
        k = j + 1
    return ", ".join(out)


def load(data_dir=DATA):
    bugs = json.loads((data_dir / "bugs.json").read_text(encoding="utf-8"))
    rules = json.loads((data_dir / "taxonomy_rules.json").read_text(encoding="utf-8"))
    return bugs, rules


def validate(bugs, rules):
    known = {b["id"] for b in bugs}
    keys = {c["key"] for c in rules["categories"]}
    errors = []
    seen = {}
    for key, ids in rules["assignments"].items():
        if key not in keys:
            errors.append(f"assignments-এ অজানা ক্যাটাগরি: {key}")
        for i in expand(ids):
            if i not in known:
                errors.append(f"assignments[{key}]: {i} bugs.json-এ নেই")
            if i in seen:
                errors.append(f"{i} দুই ক্যাটাগরিতে: {seen[i]} ও {key}")
            seen[i] = key
    for c in rules["categories"]:
        for section in ("patterns", "checks", "smells"):
            for n, item in enumerate(c.get(section, []), 1):
                if not item.get("ids") and not item.get("source"):  # source থাকলে উৎস জানা (eval/audit)
                    errors.append(f"{c['key']}.{section}[{n}]: কোনো বাগ id নেই (বানানো চেক চলবে না)")
                for i in expand(item.get("ids", [])):
                    if i not in known:
                        errors.append(f"{c['key']}.{section}[{n}]: {i} bugs.json-এ নেই")
        for i in c.get("examples", []):
            if i not in known:
                errors.append(f"{c['key']}.examples: {i} bugs.json-এ নেই")
    for n, t in enumerate(rules.get("techniques", []), 1):
        if not t.get("ids") and not t.get("source"):  # source = বাগ নয়, টিমের checklist থেকে
            errors.append(f"techniques[{n}]: কোনো বাগ id বা source নেই")
        for i in expand(t.get("ids", [])):
            if i not in known:
                errors.append(f"techniques[{n}]: {i} bugs.json-এ নেই")
        for k in t.get("catches", []):
            if k not in keys:
                errors.append(f"techniques[{n}]: অজানা ক্যাটাগরি {k}")
    if errors:
        sys.exit("taxonomy_rules.json-এ সমস্যা:\n  " + "\n  ".join(errors))


def guess(bug, rules):
    text = " ".join(str(bug.get(f) or "") for f in ("title", "description", "expected", "steps")).lower()
    scores = {c["key"]: sum(text.count(k.lower()) for k in c.get("keywords", []))
              for c in rules["categories"]}
    best = max(scores, key=scores.get)
    return best if scores[best] else "ui"


def classify(bugs, rules):
    """ফেরত দেয়: ({id: key}, [অনুমান করা id])"""
    manual = {i: key for key, ids in rules["assignments"].items() for i in expand(ids)}
    result, guessed = {}, []
    for b in bugs:
        if b["id"] in manual:
            result[b["id"]] = manual[b["id"]]
        else:
            result[b["id"]] = guess(b, rules)
            guessed.append(b["id"])
    return result, guessed


def status_of(bug):
    s = (bug.get("status") or "").lower()
    return "dropped" if s.startswith("dropped") else s or "unknown"


def render(bugs, rules, cats, guessed):
    by_id = {b["id"]: b for b in bugs}
    by_cat = defaultdict(list)
    for b in bugs:
        by_cat[cats[b["id"]]].append(b["id"])
    apps = sorted({b["app"] for b in bugs})
    L = ["# বাগ ট্যাক্সোনমি (Phase 3)", "",
         "> এই ফাইল `data/categorize.py` দিয়ে তৈরি। হাতে এডিট করবেন না; "
         "`data/taxonomy_rules.json` বদলে স্ক্রিপ্ট আবার চালান।", "",
         f"মোট বাগ: **{len(bugs)}** · " +
         " · ".join(f"{k} {v}" for k, v in Counter(status_of(b) for b in bugs).most_common()), "",
         "## সারাংশ", "",
         "| # | ক্যাটাগরি | সংখ্যা | ডিজাইনের অনুমান | " + " | ".join(apps) + " | open |",
         "|---|---|---|---|" + "---|" * (len(apps) + 1)]
    for n, c in enumerate(rules["categories"], 1):
        ids = by_cat[c["key"]]
        per_app = Counter(by_id[i]["app"] for i in ids)
        est = "নতুন" if c.get("is_new") else f"~{c['design_estimate']}"
        opens = sum(1 for i in ids if status_of(by_id[i]) == "open")
        L.append(f"| {n} | **{c['name']}** | {len(ids)} | {est} | " +
                 " | ".join(str(per_app.get(a, 0)) for a in apps) + f" | {opens} |")
    L += ["", "একটা বাগ একটাই (প্রধান) ক্যাটাগরিতে গোনা হয়েছে। অনেক বাগ দুই ক্যাটাগরি ছোঁয় "
          "(যেমন অফলাইন empty state-এর icon), তাই প্যাটার্ন/চেকে একই id অন্য ক্যাটাগরিতেও আসতে পারে।", ""]
    if guessed:
        L += ["## ⚠️ যাচাই দরকার (keyword দিয়ে অনুমান করা)", "",
              "এই বাগগুলো `assignments`-এ নেই। দেখে `taxonomy_rules.json`-এ যোগ করুন:", ""]
        L += [f"- {i} → {cats[i]}: {by_id[i]['title']}" for i in guessed] + [""]
    for n, c in enumerate(rules["categories"], 1):
        ids = by_cat[c["key"]]
        L += [f"## {n}. {c['name']} ({len(ids)})", "", c["summary"], "",
              f"**বাগ:** {compact(ids)}", "", "### বারবার আসা প্যাটার্ন", ""]
        L += [f"- {p['text']} ({compact(expand(p['ids']))})" for p in c["patterns"]]
        L += ["", "### চেক আইটেম", ""]
        L += [f"- [ ] {p['text']} ({compact(expand(p['ids']))})" for p in c["checks"]]
        L.append("")
    return "\n".join(L)


def main():
    bugs, rules = load()
    validate(bugs, rules)
    cats, guessed = classify(bugs, rules)
    (DATA / "bug_categories.json").write_text(
        json.dumps(cats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (DATA / "taxonomy.md").write_text(render(bugs, rules, cats, guessed), encoding="utf-8")
    counts = Counter(cats.values())
    for c in rules["categories"]:
        print(f"{counts[c['key']]:4d}  {c['name']}")
    print(f"{len(bugs):4d}  মোট  (অনুমান করা: {len(guessed)})")


if __name__ == "__main__":
    main()
