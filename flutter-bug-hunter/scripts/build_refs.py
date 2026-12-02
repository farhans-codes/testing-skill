#!/usr/bin/env python3
"""bugs.json + taxonomy_rules.json থেকে skill-এর references আবার তৈরি করে।

চালানো (প্রজেক্টের মূল ফোল্ডার থেকে):
    python3 -I flutter-bug-hunter/scripts/build_refs.py
    python3 -I flutter-bug-hunter/scripts/build_refs.py --data /অন্য/data/ফোল্ডার

যা তৈরি হয় (প্রতিবার পুরোটা নতুন করে লেখা হয়, হাতে এডিট করবেন না):
    references/bug-taxonomy.md
    references/code-smells.md
    references/test-playbook.md
    references/apps/<app>.md
    examples/real-bugs.md

যা হাতে লেখা (এই স্ক্রিপ্ট ছোঁয় না): SKILL.md, references/report-format.md

নতুন বাগ এলে: bugs.json আপডেট → taxonomy_rules.json-এর "assignments"-এ id বসানো
(দরকার হলে নতুন pattern/check/smell) → এই স্ক্রিপ্ট চালানো।
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
GENERATED = "> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি। হাতে এডিট করবেন না; `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।"
APP_SLUGS = {"QM": "quran-majeed", "DR": "dua-ruqyah", "OU": "one-ummah", "AH": "al-hadith"}


def slug_for(bug):
    prefix = bug["id"].split("-")[0]
    return APP_SLUGS.get(prefix) or re.sub(r"[^a-z0-9]+", "-", bug["app"].lower()).strip("-")


RAW = {}   # id -> Notion-এর হুবহু লাইন (data/raw_lines.json থাকলে main() ভরে)
_TS = re.compile(r"\s*(?:@\s*)?\(?\d{1,2}\\?:\d{2}\s*-\s*\d{1,2}\\?:\d{2}.*$", re.S)   # প্রথম ভিডিও-সময় থেকে শেষ পর্যন্ত
_LINK = re.compile(r"\s*(?:\[[^\]]*\]\()?https?://\S+\)?")


def clean_raw(raw):
    """হুবহু লাইন থেকে শুধু ভিডিওর সময়, তার পরের developer-উত্তর আর লিংক বাদ; বাকি শব্দ অপরিবর্তিত।"""
    raw = re.sub(r"</?b>", "**", raw)
    raw = re.sub(r"</?code>", "`", raw)
    raw = re.sub(r"</?(?:span|s)\b[^>]*>", "", raw)   # inline comment-এর মোড়ক, strikethrough
    raw = re.sub(r"\\([\[\]:*_~`>#-])", r"\1", raw)   # Notion-এর markdown escape
    t = _TS.sub("", raw)
    t = _LINK.sub("", t).rstrip(" (-&")
    return t


def as_report(bug):
    """একটা বাগকে Notion ফরম্যাটে দেখায় (report-format.md-এর সাথে মিল রেখে)।"""
    box = "x" if bug["status"] == "fixed" else " "
    if bug["id"] in RAW:
        return f"- [{box}] {clean_raw(RAW[bug['id']]['raw'])}"
    desc = bug["description"].rstrip("।. ")
    line = f"- [{box}] **[{bug['title']}]** - **Path:** {bug['steps']}. {desc}।"
    fix = bug.get("expected")
    if fix and fix != bug["description"]:
        line += f" ({fix.rstrip('।. ')})।"
    lines = [line]   # ভিডিওর সময় ইচ্ছা করে বাদ: আমাদের টেস্ট ভিডিও ছাড়া
    return "\n".join(lines)


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"  {path.relative_to(SKILL)}  ({len(lines)} লাইন)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, default=SKILL.parent / "data",
                    help="bugs.json, taxonomy_rules.json আর categorize.py যে ফোল্ডারে")
    args = ap.parse_args()
    data = args.data.resolve()
    if not (data / "bugs.json").exists() or not (data / "categorize.py").exists():
        sys.exit(f"data ফোল্ডার পাওয়া যায়নি: {data}\n"
                 "এটা সম্ভবত install করা কপি (~/.claude/skills/…)। জ্ঞান বদলাতে হয় উৎস repo-তে "
                 "(যেখানে data/ আছে); সেখানে গিয়ে চালান, বা --data <path> দিন।")
    sys.path.insert(0, str(data))
    import categorize as cz  # একই ভাগ করার লজিক, যাতে দুই জায়গায় সংখ্যা না মেলার সুযোগ না থাকে

    bugs, rules = cz.load(data)
    raw_file = data / "raw_lines.json"
    if raw_file.exists():
        RAW.update(json.loads(raw_file.read_text(encoding="utf-8")).get("lines", {}))
    global GENERATED
    import datetime
    GENERATED = (f"> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি ({datetime.date.today().isoformat()}, {len(bugs)}টা বাগ থেকে)। "
                 "হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।")
    # টেস্টারের বাগ থেকে নয় এমন আইটেম (যেমন eval রাউন্ডে পাওয়া smell) `source` দিয়ে চিহ্নিত, id নেই।
    # validator id চায়, তাই যাচাইয়ের সময় এগুলো সরিয়ে রাখি, পরে আবার বসাই।
    extra = {}
    for c in rules["categories"]:
        keep = [s for s in c.get("smells", []) if not s.get("source")]
        extra[c["key"]] = [s for s in c.get("smells", []) if s.get("source")]
        c["smells"], c["_all_smells"] = keep, c.get("smells", [])
    cz.validate(bugs, rules)
    for c in rules["categories"]:
        c["smells"] = c.pop("_all_smells")
    cats, guessed = cz.classify(bugs, rules)
    if guessed:
        print(f"⚠️ {len(guessed)}টা বাগ assignments-এ নেই, keyword দিয়ে অনুমান করা হলো: {', '.join(guessed)}")
    by_id = {b["id"]: b for b in bugs}
    by_cat = defaultdict(list)
    for b in bugs:
        by_cat[cats[b["id"]]].append(b["id"])
    C = rules["categories"]
    name = {c["key"]: c["name"] for c in C}
    ids_of = lambda item: cz.expand(item["ids"])
    ref = lambda item: (f"উৎস: {item['source']}, বাগ তালিকা থেকে নয়" if item.get("source")
                        else cz.compact(ids_of(item)))
    refs = SKILL / "references"
    print("তৈরি হলো:")

    # ---- bug-taxonomy.md ----
    L = ["# বাগ ট্যাক্সোনমি", "", GENERATED, "",
         f"{len(bugs)}টা আসল বাগ থেকে। প্রতিটা লাইনের শেষে বন্ধনীতে যে বাগ থেকে এসেছে তার id। "
         "বাছাই করা উদাহরণ `examples/real-bugs.md`-এ; প্রতিটা অ্যাপের খোলা বাগের বর্ণনা `apps/<app>.md`-এ।", "",
         "## সূচি", "", "| # | ক্যাটাগরি | বাগ | কী নিয়ে |", "|---|---|---|---|"]
    for n, c in enumerate(C, 1):
        L.append(f"| {n} | [{c['name']}](#{n}) | {len(by_cat[c['key']])} | {c['summary']} |")
    L += ["", "সংখ্যা বেশি মানে ওই ধরনের বাগ আমাদের অ্যাপে বেশি হয়, তাই সময় কম থাকলে উপরের দিক থেকে শুরু করুন। "
          "তবে অগ্রাধিকার ঠিক হয় প্রভাব দিয়ে (ক্র্যাশ/ডেটা ক্ষতি > কার্যকারিতা > UI), সংখ্যা দিয়ে নয়।", ""]
    for n, c in enumerate(C, 1):
        L += [f'<a id="{n}"></a>', f"## {n}. {c['name']} ({len(by_cat[c['key']])})", "", c["summary"], "",
              "**যেভাবে বাগ আসে:**", ""]
        L += [f"- {p['text']} ({ref(p)})" for p in c["patterns"]]
        L += ["", "**চেক আইটেম:**", ""]
        L += [f"- [ ] {p['text']} ({ref(p)})" for p in c["checks"]]
        L.append("")
    write(refs / "bug-taxonomy.md", L)

    # ---- code-smells.md ----
    L = ["# Code smells (Mode A)", "", GENERATED, "",
         "কোডের কোন চেহারা থেকে আমাদের কোন আসল বাগ হয়েছিল। ",
         "**সতর্কতা:** বাগের ডেটায় শুধু উপসর্গ আছে, কোড নেই। তাই নিচের smell-গুলো ওই উপসর্গের "
         "*সম্ভাব্য* কারণ, নিশ্চিত কারণ নয়। grep মিললেই বাগ ধরে নেবেন না: কোড পড়ে দেখুন উপসর্গটা সত্যিই ঘটবে কিনা, "
         "তারপর রিপোর্ট করুন। grep প্যাটার্ন শুরু করার জায়গা মাত্র; প্রজেক্টের নিজস্ব helper-এর নাম অনুযায়ী বদলে নিন।", "",
         "প্রতিটা smell-এর নিচের regex `rg -n -e '<regex>' lib/` বা `grep -rnE '<regex>' lib/`-এ সরাসরি চলে। "
         "regex না থাকলে ওটা regex দিয়ে ধরা যায় না, ফাইল তুলনা করে দেখতে হবে। "
         "`উৎস: eval-round-…` লেখা smell টেস্টারের বাগ থেকে নয়, skill-এর পরীক্ষায় হারানো আসল বাগ থেকে।", ""]
    for n, c in enumerate(C, 1):
        if not c.get("smells"):
            continue
        L += [f"## {n}. {c['name']}", ""]
        for s in c["smells"]:
            why = f" → {s['why']}।" if s.get("why") else ""
            L.append(f"- **{s['smell']}**{why} ({ref(s)})")
            if s["grep"]:
                L.append(f"  - regex: `{s['grep']}`")
        L.append("")
    write(refs / "code-smells.md", L)

    # ---- test-playbook.md ----
    T = rules["techniques"]
    L = ["# টেস্ট প্লেবুক (Mode B)", "", GENERATED, "",
         "প্রথম অংশ: **কৌশল** (কীভাবে টেস্ট করলে বাগ বেরোয়)। দ্বিতীয় অংশ: ক্যাটাগরি → কোন কৌশল। "
         "স্ক্রিন-নির্দিষ্ট চেকলিস্ট বানাতে কৌশলগুলো থেকে প্রাসঙ্গিকগুলো নিন, তারপর "
         "`bug-taxonomy.md`-এর চেক আইটেম দিয়ে ভরুন।", "",
         "> বেশিরভাগ কৌশলের নিচে বাগ id আছে (প্রমাণ)। যেগুলোতে \"উৎস: টিমের checklist/audit\" লেখা সেগুলোর এখনো কোনো বাগ নেই: ওই এলাকা ভালো করে টেস্ট হয়নি, তাই নতুন বাগ পাওয়ার সম্ভাবনা বেশি। Mode C-তে নিজে চালানোর উপায়: `device-testing.md`।", "",
         "## কৌশল", ""]
    for n, t in enumerate(T, 1):
        L += [f"### T{n}. {t['title']}", "", t["how"], "",
              f"ধরে: {', '.join(name[k] for k in t['catches'])} · আসল বাগ: {ref(t)}", ""]
    L += ["## ক্যাটাগরি → কৌশল", "", "| ক্যাটাগরি | কৌশল |", "|---|---|"]
    for c in C:
        hits = [f"T{n}" for n, t in enumerate(T, 1) if c["key"] in t["catches"]]
        L.append(f"| {c['name']} | {', '.join(hits) or '— (শুধু চেক আইটেম)'} |")
    write(refs / "test-playbook.md", L)

    # ---- apps/<app>.md ----
    by_app = defaultdict(list)
    for b in bugs:
        by_app[slug_for(b)].append(b)
    for slug, app_bugs in sorted(by_app.items()):
        app_ids = {b["id"] for b in app_bugs}
        st = Counter(cz.status_of(b) for b in app_bugs)
        L = [f"# {app_bugs[0]['app']}", "", GENERATED, "",
             f"বাগ: **{len(app_bugs)}** ({', '.join(f'{k} {v}' for k, v in st.most_common())})"]
        if len(app_bugs) < 10:
            L.append("")
            L.append("⚠️ এই অ্যাপের ডেটা খুব কম। নিচের তালিকা সম্পূর্ণ ঝুঁকির ছবি নয়; "
                     "`bug-taxonomy.md`-এর সাধারণ চেকগুলোও চালান।")
        L += ["", "## ক্যাটাগরি অনুযায়ী", "", "| ক্যাটাগরি | বাগ | open |", "|---|---|---|"]
        cc = Counter(cats[b["id"]] for b in app_bugs)
        for key, n in cc.most_common():
            o = sum(1 for b in app_bugs if cats[b["id"]] == key and cz.status_of(b) == "open")
            L.append(f"| {name[key]} | {n} | {o} |")
        L += ["", "## এই অ্যাপে যে প্যাটার্ন দেখা গেছে", ""]
        for c in sorted(C, key=lambda c: -cc.get(c["key"], 0)):
            rows = [(p, [i for i in ids_of(p) if i in app_ids]) for p in c["patterns"]]
            rows = [(p, hit) for p, hit in rows if hit]
            if not rows:
                continue
            L += [f"**{c['name']}**", ""]
            L += [f"- {p['text']} ({cz.compact(hit)})" for p, hit in rows]
            L.append("")
        areas = defaultdict(list)
        for b in app_bugs:
            segs = [s.strip() for s in re.split(r"->|/", b["steps"] or "") if s.strip()]
            segs = [s for s in segs if s.lower() not in ("home", "হোম")] or segs or ["(path নেই)"]
            for seg in dict.fromkeys(segs):
                areas[seg].append(b["id"])
        L += ["## স্ক্রিন/এলাকা অনুযায়ী বাগ", "",
              "Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; "
              "যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।", "",
              "| এলাকা | বাগ | ক্যাটাগরি | id |", "|---|---|---|---|"]
        first = {([s.strip() for s in re.split(r"->|/", b["steps"] or "") if s.strip() and s.strip().lower() not in ("home", "হোম")] or [""])[0] for b in app_bugs}
        for area, ids in sorted(areas.items(), key=lambda kv: -len(kv[1])):
            if len(ids) < 2 and area not in first:
                continue
            kinds = ", ".join(name[k].split(" /")[0] for k, _ in Counter(cats[i] for i in ids).most_common(3))
            L.append(f"| {area} | {len(ids)} | {kinds} | {cz.compact(ids)} |")
        opens = [b for b in app_bugs if cz.status_of(b) == "open"]
        L += ["", f"## এখনো খোলা বাগ ({len(opens)})", "",
              "Notion-এ এখনো টিক পড়েনি (তালিকা bugs.json তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে)। "
              "ডুপ্লিকেট আর \"আগে থেকে জানা\" অংশের জন্য; নিয়ম SKILL.md-এ।", ""]
        for b in opens:
            L += [f"- **{b['id']}** · {name[cats[b['id']]]} · {b['title']} · Path: {b['steps']}", f"  {b['description']}"]
        if not opens:
            L.append("(নেই)")
        fixed = [b for b in app_bugs if cz.status_of(b) == "fixed"]
        if fixed:
            L += ["", f"## fixed বাগ, রিগ্রেশন চেকের জন্য ({len(fixed)})", "",
                  "নতুন পাওয়া বাগ এগুলোর কোনোটার সাথে মিললে সেটা সম্ভাব্য রিগ্রেশন (`রিগ্রেশন?: <id>`)। এক লাইনে title আর Path।", ""]
            L += [f"- {b['id']} · {b['title']} · Path: {b['steps'] or '-'}" for b in fixed]
        dropped = [b for b in app_bugs if cz.status_of(b) == "dropped"]
        if dropped:
            L += ["", f"## বাদ দেওয়া ({len(dropped)})", "",
                  "টিম সিদ্ধান্ত নিয়ে এগুলো আপাতত করছে না। পেলে বাগ হিসেবে নয়, \"জানা সীমাবদ্ধতা\" হিসেবে উল্লেখ করুন।", ""]
            L += [f"- {b['id']} · {b['title']}" for b in dropped]
        write(refs / "apps" / f"{slug}.md", L)

    # ---- examples/real-bugs.md ----
    ex_ids = [i for c in C for i in c["examples"]]
    n_raw = sum(1 for i in ex_ids if i in RAW)
    if n_raw == len(ex_ids):
        intro = ("প্রতিটা ক্যাটাগরি থেকে বাছাই করা আসল বাগ, Notion-এ টিম যেভাবে লিখেছিল **হুবহু** সেভাবে "
                 "(শুধু ভিডিওর সময় আর লিংক বাদ)। এখান থেকে নিন **সুর, দৈর্ঘ্য আর বিস্তারিতের মাত্রা**।")
    else:
        intro = (f"প্রতিটা ক্যাটাগরি থেকে বাছাই করা আসল বাগ। {n_raw}/{len(ex_ids)}টা Notion-এর হুবহু লেখা; "
                 "বাকিগুলো **সংক্ষেপিত** (আসল লাইন অনেক লম্বা), তাই ছোটগুলোকে দৈর্ঘ্যের মানদণ্ড ধরবেন না।")
    L = ["# আসল বাগের উদাহরণ", "", GENERATED, "", intro + " "
         "এগুলো নানা সময়ে নানা জনের লেখা, তাই খুঁটিনাটিতে অসঙ্গতি আছে "
         "(পুরোনো পেজে title-এ platform, `([Fix: …])`, রোমান হরফে বাংলা); সেসব অনুকরণ করবেন না, "
         "ফরম্যাটের নিয়মে `references/report-format.md`-ই চূড়ান্ত। "
         "`[x]` মানে fixed, `[ ]` মানে open/dropped।", ""]
    for n, c in enumerate(C, 1):
        L += [f"## {n}. {c['name']}", ""]
        for i in c["examples"]:
            L += [f"<!-- {i} · {by_id[i]['app']} -->", as_report(by_id[i]), ""]
    write(SKILL / "examples" / "real-bugs.md", L)


if __name__ == "__main__":
    main()
