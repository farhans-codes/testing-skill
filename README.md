# Testing Skill (flutter-bug-hunter)

আমাদের টিমের আসল বাগ থেকে শেখা একটা QA skill। Claude, Codex বা অন্য যেকোনো AI coding agent-কে এটা দিলে সে Flutter অ্যাপে বাগ খোঁজে আর টিমের Notion ফরম্যাটে লিখে দেয়।

- **যা জানে:** Quran Majeed, Al Hadith, Dua & Ruqyah আর One Ummah-র ৪৩৭টা আসল বাগ, ১০ ধরনের বাগ, ৫২টা টেস্ট কৌশল।
- **যেখানে চলে:** Claude Code, Claude desktop/web অ্যাপ, OpenAI Codex, আর যেকোনো AI যে ফাইল পড়তে পারে।
- **ভাষা:** উত্তর বাংলায়, বাগের title ইংরেজিতে।

---

## ১. এটা কী কী করে

| আপনি বললে | Skill যা করে |
|---|---|
| "এই ফিচারের কোডে বাগ খোঁজো" | **কোড রিভিউ:** কোড পড়ে ইউজারের চোখে পড়বে এমন বাগ খোঁজে |
| "রিলিজের আগে এই স্ক্রিনের টেস্ট চেকলিস্ট দাও" | **চেকলিস্ট:** হাতে টেস্ট করার তালিকা, "অবশ্যই" (সর্বোচ্চ ২০টা) আর "সময় থাকলে" ভাগে |
| "ফোনে অ্যাপ চালিয়ে নিজে টেস্ট করো" | **নিজে টেস্ট:** ফোন বা সিমুলেটরে ট্যাপ করে, স্ক্রিনশট দেখে বাগ ধরে |
| "এই বাগটা রিপোর্ট লিখে দাও" | **বাগ রিপোর্ট:** আপনার মুখের বর্ণনাকে Notion ফরম্যাটে লেখে |

বাগগুলো লেখা হয় অ্যাপের প্রজেক্টে `bug-list/` ফোল্ডারে, মডিউলের নামে আলাদা `.md` ফাইলে। ফরম্যাট:

```markdown
# 📖 Hadith

### 🔖 Hadith Bookmark

- [ ] **[Bookmark Not Persisted After Restart]** - **Path:** Home -> Hadith -> Book -> Hadith. হাদিস bookmark করলে আইকন ভরে যায়, কিন্তু অ্যাপ বন্ধ করে আবার খুললে bookmark থাকে না। (অ্যাপ restart-এর পরও bookmark থাকবে)।
```

ফাইল থেকে কপি করে সোজা Notion-এ পেস্ট করা যায়। Skill নিজে Notion-এ কিছু লেখে না।

---

## ২. Install

আপনার কাছে আছে `flutter-bug-hunter.zip`। ভেতরে একটাই ফোল্ডার: `flutter-bug-hunter/`। যে AI টুল ব্যবহার করেন, সেই অংশটা দেখুন।

### ক. Claude Code (terminal, VS Code বা desktop অ্যাপের Code tab)

zip খুলে ফোল্ডারটা `~/.claude/skills/`-এ রাখুন:

```bash
mkdir -p ~/.claude/skills && unzip -o ~/Downloads/flutter-bug-hunter.zip -d ~/.claude/skills/
```

তারপর Claude Code নতুন করে খুলুন। Windows-এ ফোল্ডারটা রাখুন `C:\Users\<আপনার নাম>\.claude\skills\`-এ।

শুধু একটা প্রজেক্টে চাইলে সেই প্রজেক্টের `.claude/skills/`-এ রাখুন।

### খ. Claude অ্যাপ (claude.ai বা desktop অ্যাপের Chat)

Settings → Capabilities → Skills → **Upload skill** → `flutter-bug-hunter.zip` বেছে নিন। এখানে কোড রিভিউ আর ফোনে টেস্ট সীমিত, কারণ চ্যাট আপনার প্রজেক্ট বা ফোন ধরতে পারে না; চেকলিস্ট আর বাগ রিপোর্ট পুরো কাজ করে।

### গ. OpenAI Codex (CLI বা অ্যাপ)

একই ফোল্ডার, শুধু জায়গা আলাদা:

```bash
mkdir -p ~/.codex/skills && unzip -o ~/Downloads/flutter-bug-hunter.zip -d ~/.codex/skills/
```

তারপর Codex নতুন করে খুলুন। শুধু একটা প্রজেক্টে চাইলে `.codex/skills/`-এ রাখুন।

### ঘ. অন্য যেকোনো AI (Cursor, Gemini CLI, Windsurf, Copilot…)

Skill-টা শুধু Markdown ফাইল, তাই যে AI ফাইল পড়তে পারে সে-ই ব্যবহার করতে পারে।

1. zip খুলে `flutter-bug-hunter/` ফোল্ডারটা কোথাও রাখুন (যেমন `~/ai-skills/`)।
2. কাজ দেওয়ার সময় বলুন:

```text
~/ai-skills/flutter-bug-hunter/SKILL.md পড়ো আর সেই নিয়ম মেনে এই প্রজেক্টের Tafseer ফিচারে বাগ খোঁজো।
```

প্রতিবার বলতে না চাইলে প্রজেক্টের `AGENTS.md` (বা আপনার টুলের rules ফাইলে) এই লাইনটা যোগ করুন:

```text
QA, বাগ খোঁজা, টেস্ট চেকলিস্ট বা বাগ রিপোর্টের কাজ হলে আগে ~/ai-skills/flutter-bug-hunter/SKILL.md পড়ো আর সেটা মেনে চলো।
```

### ঙ. GitHub থেকে (যিনি skill আপডেট করবেন)

```bash
git clone https://github.com/farhans-codes/testing-skill.git
```

```bash
cd testing-skill && ./install.sh
```

`install.sh` নিজে দেখে নেয় কম্পিউটারে Claude Code বা Codex আছে কিনা, আর দুটোতেই বসায়। অন্য option:

| কমান্ড | কাজ |
|---|---|
| `./install.sh --claude` | শুধু Claude Code |
| `./install.sh --codex` | শুধু Codex |
| `./install.sh --link` | কপির বদলে symlink; repo বদলালেই install করা skill বদলে যায় |
| `./install.sh --dir <path>` | অন্য টুলের skills ফোল্ডারে |

### Install হয়েছে কিনা দেখা

AI-কে জিজ্ঞেস করুন: "তোমার কাছে flutter-bug-hunter skill আছে?" বা সরাসরি বলুন "QA করো"। সে skill-এর নাম বললে বা চারটা মোডের কথা বললে কাজ করছে।

---

## ৩. ব্যবহার

অ্যাপের প্রজেক্ট ফোল্ডারে AI খুলে সাধারণ ভাষায় বলুন। "skill" শব্দটা বলার দরকার নেই।

### কোড রিভিউ (Mode A)

```text
Dua অ্যাপের Copy আর Share ফিচারে বাগ খোঁজো। কোডে কিছু বদলাবে না।
```

- ফল: `bug-list/dua-copy-share.md`-এ বাগের তালিকা, চ্যাটে সারাংশ।
- প্রতিটা বাগের নিচে একটা 🔎 লাইন থাকে: কোন ফাইলে, কতটা নিশ্চিত, কোন পুরনো বাগের মতো।
- ফাইলের শেষে "হাতে দেখুন" অংশ: যা কোড পড়ে যাচাই করা যায়নি।

### টেস্ট চেকলিস্ট (Mode B)

```text
Quran Majeed-এর Tafseer স্ক্রিনের জন্য রিলিজের আগে একটা টেস্ট চেকলিস্ট দাও।
```

- ফল: চ্যাটে চেকলিস্ট। প্রতিটা লাইনে কী করবেন আর কী হওয়া উচিত।
- শেষে "আগে থেকে জানা" অংশ: এই স্ক্রিনের খোলা বাগ, আর আগে fix হওয়া বাগ যেগুলো আবার দেখা দরকার।

### ফোনে নিজে টেস্ট (Mode C)

```text
আমার ফোন USB-তে লাগানো। Quran Majeed-এর Tafseer ফিচারটা ফোনে টেস্ট করো।
```

প্রস্তুতি:
- Android ফোনে Developer options থেকে **USB debugging** চালু করুন, USB দিয়ে লাগান, ফোনে "Allow" চাপুন।
- কম্পিউটারে `adb` থাকতে হবে (Android SDK platform-tools)। পরীক্ষা: `adb devices`-এ ফোন দেখাবে।
- iOS-এর জন্য Xcode-এর simulator। আসল iPhone এখনো সমর্থিত নয়।

যা হবে:
- আসল ফোন হলে শুরুতে ২টা প্রশ্ন করবে: এই ফোনেই টেস্ট হবে তো? অ্যাপের ডেটা মোছা যাবে? (শুধু fresh install টেস্ট চাইলে)
- তারপর নিজে ট্যাপ, সোয়াইপ, স্ক্রিনশট নিয়ে টেস্ট করবে। ফোনের দিকে তাকিয়ে থাকলে দেখতে পাবেন।
- ফল: `bug-list/<module>.md` আর স্ক্রিনশট `bug-list/screenshots/`-এ।
- শেষে বলবে কী বদলেছিল (যেমন WiFi বন্ধ) আর ফিরিয়ে দিয়েছে কিনা।

### বাগ রিপোর্ট (Mode D)

```text
বাগ রিপোর্ট লিখে দাও: One Ummah-তে Hadith bookmark করলে আইকন ভরে যায়, কিন্তু অ্যাপ বন্ধ করে খুললে থাকে না।
```

- ফল: টিমের ফরম্যাটে বাগ লাইন, চ্যাটে আর ফাইলে।
- বর্ণনা অস্পষ্ট হলে ("কেমন যেন দেখায়") রিপোর্ট বানাবে না; ২-৩টা প্রশ্ন করবে।
- বাগটা আগে থেকে Notion-এ খোলা থাকলে নতুন করে লিখবে না, id বলে দেবে।

### ভালো ফল পেতে

- **পরিধি ছোট দিন:** "পুরো অ্যাপ টেস্ট করো"-র চেয়ে "Tafseer ফিচার টেস্ট করো" অনেক ভালো কাজ করে।
- **অ্যাপের নাম বলুন:** চারটা অ্যাপের আলাদা প্রোফাইল আছে। অন্য Flutter অ্যাপেও চলে, তবে শুধু সাধারণ প্যাটার্ন দিয়ে।
- **"কোডে কিছু বদলাবে না" বলে দিন**, যদি শুধু বাগ খুঁজতে চান।
- **বাগের id:** `QM-027`, `AH-058` এগুলো Notion-এর পুরনো বাগ। `≈` মানে "এর মতো", `রিগ্রেশন?` মানে আগে fix হওয়া বাগ ফিরে এসেছে মনে হচ্ছে।

---

## ৪. নিরাপত্তা: আসল ফোনে skill যা করে না

- আপনার স্পষ্ট হ্যাঁ ছাড়া অ্যাপ uninstall, ডেটা মোছা বা নতুন build বসায় না।
- Airplane mode চালু করে না; অফলাইন টেস্টে শুধু WiFi আর mobile data বন্ধ করে, শেষে ফিরিয়ে দেয়।
- Share-এ কাউকে কিছু পাঠায় না, Donate, Rate, login বা feedback submit চাপে না।
- আপনার আগের bookmark, note, download মোছে না।
- ব্যক্তিগত কিছু দেখা যায় এমন স্ক্রিনশট `bug-list/`-এ রাখে না।

তবু টেস্টের জন্য আলাদা ফোন ব্যবহার করাই ভালো।

---

## ৫. সীমাবদ্ধতা

- কোড রিভিউর বাগগুলো কোড পড়ে পাওয়া; ফোনে চালিয়ে নিশ্চিত করা নয়। 🔎 লাইনের "নিশ্চিত / সম্ভবত" দেখে নিন, আর Notion-এ তোলার আগে একবার হাতে দেখুন।
- অডিওর শব্দ, home widget, নির্দিষ্ট সময়ের notification আর আসল iPhone নিজে টেস্ট করতে পারে না; এগুলো "হাতে দেখুন" তালিকায় দেয়।
- ফোনে বাংলা বা emoji টাইপ করতে পারে না।
- বাগের ডেটা অসমান: Al Hadith ২৪৭, Quran Majeed ১২৫, Dua ৩৮, One Ummah ২৭। Login/sync, upgrade, তারিখ-মধ্যরাত নিয়ে প্রায় কোনো বাগের উদাহরণ নেই।
- `bug-list/` ফোল্ডার git-এ untracked থাকে। commit-এ না চাইলে প্রজেক্টের `.gitignore`-এ `bug-list/` যোগ করুন।

---

## ৬. Skill আপডেট করা (maintainer-এর জন্য)

Install করা কপিতে কিছু বদলাবেন না; বদলাতে হয় এই repo-তে।

```text
testing-skill/
├── flutter-bug-hunter/        ← skill (এটাই install হয়)
│   ├── SKILL.md               ← মূল নিয়ম (হাতে লেখা)
│   ├── references/            ← বাগের ধরন, কৌশল, অ্যাপের প্রোফাইল (বেশিরভাগ তৈরি করা)
│   ├── examples/              ← টিমের আসল বাগের উদাহরণ
│   └── scripts/build_refs.py  ← data থেকে references বানায়
├── data/                      ← সব জ্ঞানের উৎস
│   ├── bugs.json              ← সব বাগ
│   ├── raw_lines.json         ← Notion-এর হুবহু লাইন
│   └── taxonomy_rules.json    ← ধরন, চেক, কৌশল (হাতে লেখা)
├── dist/flutter-bug-hunter.zip
├── install.sh
└── make_zip.sh                ← নতুন zip বানায়
```

নতুন বাগ বা নিয়ম যোগ করার ধাপ:

1. `data/bugs.json`-এ বাগ, আর `data/taxonomy_rules.json`-এ তার ক্যাটাগরি/প্যাটার্ন যোগ করুন। (AI-কে বললে সে করে দেবে: "এই Notion পেজের বাগগুলো skill-এ যোগ করো"।)
2. references নতুন করে বানান:

```bash
python3 flutter-bug-hunter/scripts/build_refs.py
```

3. নতুন zip বানান আর নিজের কম্পিউটারে বসান:

```bash
./make_zip.sh && ./install.sh
```

4. commit করে push দিন, আর নতুন `dist/flutter-bug-hunter.zip` টিমকে পাঠান।

কাজের ইতিহাস আর সিদ্ধান্তগুলো `SKILL_PLAN.md` আর `SKILL_DESIGN.md`-এ; পরীক্ষার ফল `flutter-bug-hunter-workspace/`-এ।

---

## ৭. সমস্যা হলে

| সমস্যা | সমাধান |
|---|---|
| AI skill চেনে না | টুলটা পুরো বন্ধ করে আবার খুলুন। ফোল্ডারটা ঠিক জায়গায় আছে কিনা দেখুন: `~/.claude/skills/flutter-bug-hunter/SKILL.md` বা `~/.codex/skills/flutter-bug-hunter/SKILL.md` |
| zip খুলে ফোল্ডারের ভেতরে আরেকটা একই নামের ফোল্ডার | ভেতরের ফোল্ডারটাই skills-এ রাখুন; `SKILL.md` থাকতে হবে `flutter-bug-hunter/`-এর ঠিক ভেতরে |
| `adb devices`-এ ফোন নেই বা "unauthorized" | USB debugging চালু করুন, কেবল খুলে আবার লাগান, ফোনে "Allow USB debugging" চাপুন |
| ফোনের font বা সেটিং বদলাতে পারছে না | কিছু ফোন (যেমন Oppo) এটা আটকায়; skill সেটা "হাতে দেখুন"-এ দেবে |
| ভুল বা অপ্রাসঙ্গিক বাগ দিচ্ছে | পরিধি ছোট করুন, অ্যাপের নাম বলুন। ভুল প্যাটার্ন পেলে maintainer-কে জানান |
| অন্য কাজে (যেমন সাধারণ code review) skill চালু হয়ে যাচ্ছে | বলুন "flutter-bug-hunter skill ব্যবহার কোরো না" |
