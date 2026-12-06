# 🧩 Skill ডিজাইন প্ল্যান: v0.1 (শুধু Notion ডেটার ভিত্তিতে)

> অবস্থা: **v0.1 তৈরি হয়েছে** (`flutter-bug-hunter/`, 2026-11-26)। Phase 6-এর প্রথম রাউন্ড টেস্ট হয়েছে; সংশোধনের পর দ্বিতীয় রাউন্ড বাকি।
> ভিত্তি: `data/bugs.json`-এর ১৯৫টা বাগ (fixed ১৫৯, open ৩৩, dropped ৩)
> পরে যা যোগ হবে: ভিডিও নোট (AI Studio), checklist আর audit finding। নিচের ৮ নম্বর অংশে আছে কোথায় কী যোগ হবে।

---

## ১. Skill-এর পরিচয়

- **নাম (প্রস্তাবিত):** `flutter-bug-hunter`
- **এক লাইনে:** আমাদের টিমের আসল ১৯৫টা বাগ থেকে শেখা প্যাটার্ন দিয়ে Flutter অ্যাপের স্ক্রিন বা ফিচার টেস্ট করে, আর বাগ রিপোর্ট লেখে আমাদের Notion ফরম্যাটে।
- **কখন চালু হবে (trigger):** "এই স্ক্রিন টেস্ট করো", "বাগ খোঁজো", "QA করো", "রিলিজের আগে চেক করো", "টেস্ট চেকলিস্ট দাও", "বাগ রিপোর্ট লিখে দাও"

## ২. মোড (একটা skill, কয়েকটা কাজ)

| মোড | কী করে | ইনপুট | v0.1-এ থাকবে? |
|---|---|---|---|
| **A. Code Review** | Flutter কোড পড়ে পরিচিত বাগের প্যাটার্ন খোঁজে (hardcoded font, offline handling নেই, l10n string নেই...) | ফাইল / ফোল্ডার / diff | ✅ |
| **B. Test Checklist** | নির্দিষ্ট স্ক্রিন বা ফিচারের জন্য ম্যানুয়াল টেস্ট চেকলিস্ট বানায় | স্ক্রিনের নাম বা পাথ | ✅ |
| **C. Live Testing** | সিমুলেটরে অ্যাপ চালিয়ে নিজে টেস্ট করে আর স্ক্রিনশট নেয় | অ্যাপ + স্ক্রিন | ✅ v0.3 (লেখা, পরীক্ষা বাকি) |
| **D. Bug Report** | পাওয়া বাগ Notion ফরম্যাটে লেখে | বাগের বর্ণনা বা স্ক্রিনশট | ✅ |

## ৩. ফাইল কাঠামো

```
flutter-bug-hunter/
├── SKILL.md                     # মূল নির্দেশনা: মোড বাছাই, ওয়ার্কফ্লো (সংক্ষিপ্ত, <300 লাইন)
├── references/
│   ├── bug-taxonomy.md          # ৮টা ক্যাটাগরি: প্রতিটায় কী দেখতে হবে, কোডে কী খুঁজতে হবে
│   ├── test-playbook.md         # টেস্টিং পদ্ধতি (font max, offline, ভাষা বদল...) → ভিডিও থেকে আরও যোগ হবে
│   ├── code-smells.md           # Mode A: কোডে কোন প্যাটার্ন থাকলে কোন বাগ হয়
│   ├── report-format.md         # Mode D: Notion ফরম্যাট + উদাহরণ
│   └── apps/
│       ├── quran-majeed.md      # অ্যাপ অনুযায়ী পরিচিত ঝুঁকি আর স্ক্রিনের তালিকা
│       ├── dua-ruqyah.md
│       ├── one-ummah.md
│       └── al-hadith.md
├── examples/
│   └── real-bugs.md             # প্রতি ক্যাটাগরি থেকে ২-৩টা বাছাই করা আসল বাগ (few-shot)
└── scripts/
    └── build_refs.py            # bugs.json থেকে references আবার তৈরি করে (আপডেটের জন্য)
```

**নীতি:** SKILL.md ছোট থাকবে, আর বিস্তারিত থাকবে references-এ। Claude শুধু দরকারি ফাইলটা পড়বে, তাই টোকেন বাঁচবে।

## ৪. বাগ ট্যাক্সোনমি (Notion থেকে, আনুমানিক সংখ্যা)

| # | ক্যাটাগরি | ~সংখ্যা | যা চেক করতে হবে (প্রাথমিক) |
|---|---|---|---|
| 1 | **Typography / Font** | ৭০ | font size scaling (ছোট থেকে সর্বোচ্চ), app bar ও search-এর font, স্ক্রিনগুলোর মধ্যে মিল, আরবি/বাংলা font |
| 2 | **Offline / Empty state** | ২৮ | প্রথমবার offline-এ খোলা, database না থাকলে কী দেখায়, error বা empty message আছে কিনা |
| 3 | **UI consistency / Layout** | ২৭ | একই ধরনের component দেখতে একই কিনা (download UI, button), text কেটে যাওয়া বা ellipsis, alignment |
| 4 | **Localization** | ১৯ | ভাষা বদলালে সব লেখা অনুবাদ হয় কিনা, হিজরি বা তারিখের ফরম্যাট, লম্বা অনুবাদে layout ভাঙে কিনা |
| 5 | **Audio / Video / Download** | ১১ | download ব্যর্থ হলে কী হয়, retry, অগ্রগতি দেখায় কিনা, মাঝপথে বাধা পেলে |
| 6 | **Loading / Performance** | ৮ | banner বা animation দেরিতে আসা, skeleton বা loader আছে কিনা |
| 7 | **Navigation / Scroll** | ৭ | back করলে আগের অবস্থা থাকে কিনা, scroll position, deep path |
| 8 | **Notification / Reminder / Widget** | ৬ | reminder সেভ হয় কিনা, error toast, home widget sync |

> উপরের সংখ্যা ছিল প্রাথমিক অনুমান। Phase 3-এ ১৯৫টা বাগ আসলভাবে ভাগ করার পর (প্রতি বাগ একটাই প্রধান ক্যাটাগরিতে) যাচাই করা সংখ্যা:

| # | ক্যাটাগরি | অনুমান | আসল |
|---|---|---|---|
| 1 | Typography / Font | ~৭০ | ৬৩ |
| 2 | Offline / Empty state | ~২৮ | ২১ |
| 3 | UI consistency / Layout | ~২৭ | ৪০ |
| 4 | Localization | ~১৯ | ১১ |
| 5 | Audio / Video / Download | ~১১ | ১২ |
| 6 | Loading / Performance | ~৮ | ৭ |
| 7 | Navigation / Scroll | ~৭ | ৯ |
| 8 | Notification / Reminder / Widget | ~৬ | ৬ |
| 9 | **State / Logic / Interaction** (নতুন) | — | ১৫ |
| 10 | **Content / Copy / Product UX** (নতুন) | — | ১১ |

> বিস্তারিত (প্যাটার্ন, চেক আইটেম, বাগ id): `data/taxonomy.md`।

## ৫. ওয়ার্কফ্লো (SKILL.md-এর মূল অংশ)

1. **ঠিক করা:** কোন অ্যাপ, কোন স্ক্রিন বা ফিচার, কোন মোড
2. **ঝুঁকির তালিকা:** `apps/<app>.md` আর `bug-taxonomy.md` থেকে ওই স্ক্রিনের জন্য প্রাসঙ্গিক ক্যাটাগরি বাছাই
3. **চালানো:**
   - Mode A: `code-smells.md` অনুযায়ী কোড স্ক্যান → `file:line` সহ ফলাফল
   - Mode B: `test-playbook.md` থেকে স্ক্রিন-নির্দিষ্ট চেকলিস্ট
4. **রিপোর্ট:** প্রতিটা বাগ `report-format.md` অনুযায়ী
5. **অগ্রাধিকার:** ক্র্যাশ বা ডেটা ক্ষতি > কার্যকারিতা > UI

## ৬. রিপোর্ট ফরম্যাট (Notion-এর সাথে মিল রেখে)

```
- [ ] [Title] - Path: A -> B -> C
  বর্ণনা (বাংলায়): কী হচ্ছে, কোথায় হচ্ছে
  [Suggested fix: ...]
  ভিডিও/স্ক্রিনশট: <link> (mm:ss)
```

## ৭. ভার্সন রোডম্যাপ

| ভার্সন | কী যোগ হবে | উৎস |
|---|---|---|
| **v0.1** | Mode A, B, D + taxonomy + report format | Notion-এর ১৯৫টা বাগ |
| ~~v0.2~~ | ~~ভিডিও নোট~~ বাতিল, 2026-11-30 | — |
| v0.3 | Mode C (সিমুলেটরে লাইভ টেস্টিং) | iOS Simulator টুল |
| v0.4 | ক্যাটাগরি-ভিত্তিক বড় চেকলিস্ট, audit rules | ~৯০০টা checklist আর audit finding |

## ৮. আপডেট পদ্ধতি (প্ল্যান যেন সহজে বাড়ানো যায়)

- **নতুন বাগ Notion-এ এলে:** `bugs.json` আবার তৈরি → `build_refs.py` চালানো → references আপডেট
- **নতুন ভিডিও নোট এলে:** `test-playbook.md` আর `examples/`-এ যোগ
- **নতুন ক্যাটাগরি:** taxonomy টেবিলে নতুন সারি আর একটা চেকলিস্ট
- প্রতিটা পরিবর্তনের তারিখ ও কারণ এই ফাইলের শেষে "পরিবর্তন লগ"-এ লেখা হবে

## ৯. খোলা সিদ্ধান্ত

- [x] skill-এর নাম: `flutter-bug-hunter` (আপাতত ডিফল্ট)
- [x] মোড: v0.1-এ A + B + D
- [x] Scope: সাধারণ Flutter কাঠামো + `apps/` ফোল্ডারে ৪টা অ্যাপের প্রোফাইল (আপাতত ডিফল্ট)
- [x] রিপোর্ট: title ইংরেজিতে, বর্ণনা বাংলায় (আপাতত ডিফল্ট)
- [ ] skill কোথায় ইনস্টল হবে: `~/.claude/skills/` (ব্যক্তিগত) নাকি প্রজেক্টের `.claude/skills/` (টিম)। এখনো খোলা: v0.1 শুধু এই প্রজেক্টের `flutter-bug-hunter/` ফোল্ডারে আছে, কোথাও ইনস্টল হয়নি

## পরিবর্তন লগ

| তারিখ | পরিবর্তন |
|---|---|
| 2026-11-26 | v0.1 খসড়া: Notion-এর ১৯৫টা বাগের ভিত্তিতে |
| 2026-11-26 | **Phase 3:** ১৯৫টা বাগ ভাগ করা হলো (`data/categorize.py` → `data/taxonomy.md`, `data/bug_categories.json`)। হাতে লেখা জ্ঞান এক জায়গায়: `data/taxonomy_rules.json` (ক্যাটাগরি, বাগ→ক্যাটাগরি ম্যাপ, প্যাটার্ন, চেক, code smell, টেস্টিং কৌশল; প্রতিটার সাথে বাগ id, স্ক্রিপ্ট যাচাই করে) |
| 2026-11-26 | **ডিজাইন থেকে পার্থক্য:** ৮টার সাথে ২টা নতুন ক্যাটাগরি: State / Logic / Interaction (১৫) আর Content / Copy / Product UX (১১)। কারণ: ২৬টা বাগ আগের ৮টার কোনোটায় খাপ খায় না (ভুল দোয়া কপি, ভুল default, বানান ভুল ইত্যাদি)। সংখ্যাও বদলেছে: UI ২৭→৪০, Localization ১৯→১১ (৪ নম্বর অংশের টেবিল দেখুন) |
| 2026-11-26 | **v0.1 skill তৈরি:** `flutter-bug-hunter/` (SKILL.md ১৪৪ লাইন; Mode A, B, D)। `scripts/build_refs.py` দিয়ে তৈরি: `references/bug-taxonomy.md`, `code-smells.md`, `test-playbook.md`, `apps/*.md` (৪টা), `examples/real-bugs.md` (প্রতি ক্যাটাগরিতে ৩টা)। হাতে লেখা: `SKILL.md`, `references/report-format.md` |
| 2026-11-26 | **জানা সীমাবদ্ধতা:** code smell-গুলো বাগের উপসর্গ থেকে অনুমান করা (বাগের ডেটায় কোড নেই), আসল প্রজেক্টে যাচাই হয়নি। skill-creator-এর eval/টেস্ট রান করা হয়নি, Phase 6-এ হবে। কোথাও ইনস্টল হয়নি |
| 2026-11-26 | **Phase 6, রাউন্ড ১:** আসল প্রজেক্টে ৪টা রান (আউটপুট: `flutter-bug-hunter-workspace/iteration-1/`)। Mode A: dua-flutter-v4-এর copy/share (skill সহ ৯টা বাগ, skill ছাড়া baseline ১০টা; মূল বাগগুলো দুটোতেই প্রায় এক)। Mode B: Quran-Majeed-এর Tafseer চেকলিস্ট (~৭০টা চেক)। Mode D: দুটো বর্ণনা (একটায় দুটো রিপোর্ট, অস্পষ্টটায় প্রশ্ন) |
| 2026-11-26 | **রাউন্ড ১-এর পর সংশোধন:** (১) বাগ id জোর করে বসানো বন্ধ: মিল থাকলে id, কাছাকাছি হলে `≈id`, নইলে "তালিকার বাইরে" (Mode B-তে reminder-এর id নোটের চেকে বসেছিল)। (২) Mode A-তে তালিকার বাইরের বাগ severity-র বিভাগেই থাকে; নিশ্চয়তা দুই ভাগ (কোডে / ইউজার দেখবে); প্রজেক্টের error-গেলা wrapper আগে চেনার ধাপ। (৩) Mode B-তে "অবশ্যই" (<=২০) আর "সময় থাকলে" স্তর। (৪) খোলা বাগের এক নিয়ম, আর কোডে মিলিয়ে দেখা (তালিকা বাসি হতে পারে: DR-024 কোডে fix মনে হয়)। (৫) Mode D-তে taxonomy পড়া বাদ; কখন লিখবে আর কখন জিজ্ঞেস করবে তার নিয়ম। (৬) প্রোফাইলে খোলা বাগের বর্ণনা আর Path-এর সব ধাপ দিয়ে index। (৭) code-smells থেকে টেবিল বাদ (regex-এ `\|` ঢুকে যাচ্ছিল), ২টা smell নতুন/বিস্তৃত (hardcoded `Text('…')`, ফল না দেখে success)। (৮) template থেকে emoji বাদ, অ্যাপের ডাকনামের টেবিল |
| 2026-11-26 | **এখনো যাচাইহীন:** সংশোধিত skill আবার চালানো হয়নি (রাউন্ড ২ বাকি)। Mode B আর D-র baseline চালানো হয়নি। dua-flutter-v4-এ পাওয়া বাগগুলো শুধু কোড পড়ে পাওয়া, ডিভাইসে যাচাই হয়নি |
| 2026-11-30 | **Phase 6, রাউন্ড ২:** একই ৩টা eval আবার চালানো হলো (প্রম্পট সেভ করা আছে `flutter-bug-hunter-workspace/evals.json`-এ), সাথে Mode B আর D-র baseline প্রথমবার। রিভিউ: `iteration-2/review.md`। রাউন্ড ১-এর ৮টা সংশোধনের ৭টা কাজ করেছে, ১টা আংশিক (hardcoded Text smell যাচাই করা যায়নি)। Mode A-তে ৯টা থেকে ৫টা বাগ: বেশি নির্ভুল, কারণ রাউন্ড ১-এর screenshot বাগগুলো একটা বন্ধ (TODO) ফিচারের ছিল। কিন্তু iPad-এ `sharePositionOrigin` বাগ হারিয়েছে, যেটা baseline ধরেছিল। Mode B আর D-তে skill স্পষ্টভাবে baseline-এর চেয়ে ভালো |
| 2026-11-30 | **রাউন্ড ৩-এর জন্য সুপারিশ (প্রয়োগ হয়নি):** (১) ফিচার আসলে পৌঁছানো যায় কিনা যাচাই (TODO, comment বা flag-এ বন্ধ থাকলে) (২) iPad share-এ `sharePositionOrigin` smell + platform অনুযায়ী helper পড়া (৩) Mode A template-এ `UI / লেখা / কনটেন্ট` বিভাগ (৪) Mode B-তে "তালিকার বাইরে" আলাদা বিভাগ বাদ দিয়ে inline ট্যাগ (৫) "ধরে নিয়ে পূর্ণ উত্তর, প্রশ্ন প্রস্তুতি অংশে" নিয়ম (৬) fixed বাগের regression চেক: প্রোফাইলে fixed বাগের বর্ণনা (`build_refs.py`) |
| 2026-11-30 | **রাউন্ড ৩ সংশোধন:** রাউন্ড ২-এর ৬টা সুপারিশ প্রয়োগ। (১) Mode A-তে ফিচারে ইউজার পৌঁছাতে পারে কিনা যাচাই (comment/TODO/flag/dead route হলে বাগ নয়, বড়জোর এক লাইনের নোট) (২) `sharePositionOrigin` smell `taxonomy_rules.json`-এ (`source: eval-round-2`, id ছাড়া; `build_refs.py` এগুলো validator থেকে আলাদা রাখে) + shared helper platform ভেদে পড়া (৩) Mode A-তে `UI / লেখা / কনটেন্ট` বিভাগ, UI-ক্যাটাগরি নিয়মটা শুধু খোঁজার জন্য বলে স্পষ্ট (৪) Mode B-তে "তালিকার বাইরে" বিভাগ বাদ, inline ট্যাগ (৫) সব মোডে অনুমান লিখে পূর্ণ উত্তর, শুধু অস্পষ্ট উপসর্গে থেমে জিজ্ঞেস (৬) প্রোফাইলে fixed বাগের এক লাইনের তালিকা, নতুন বাগে `রিগ্রেশন?: <id>` |
| 2026-11-30 | **Phase 6, রাউন্ড ৩ ফলাফল** (`iteration-3/`, শুধু skill সহ ৩টা রান; আলাদা grader চালানো হয়নি, মূল আচরণ হাতে দেখা হয়েছে): Mode A-তে ৭টা বাগ। iPad `sharePositionOrigin` এবার ধরা পড়েছে ✅, বন্ধ থাকা Share Screenshot পেজ বাদ গেছে ✅, খোলা বাগ DR-024/025 কোডে fixed মনে হচ্ছে। Mode B: অবশ্যই ২০টা + সময় থাকলে ১৮টা, "তালিকার বাইরে" আলাদা বিভাগ নেই ✅। Mode D: fixed OU-019-কে একই এলাকার বাগ হিসেবে উল্লেখ করেছে, কিন্তু রিগ্রেশন বলেনি ✅। **নতুন ছোট অস্পষ্টতা (প্রয়োগ হয়নি):** (১) একই এলাকায় লক্ষণ আলাদা fixed বাগকে "কাছাকাছি" হিসেবে লেখার নিয়ম (২) Mode B-তে খোলা আর fixed-মনে-হওয়া বাগ আলাদা উপ-অংশে রাখা (৩) eval থেকে আসা smell-এর প্যাটার্ন ট্যাগ। Mode A-র ২টা নতুন UI বাগ (ad-এর পরে toast, Android 13-এ দুবার feedback) কোডে যাচাই হয়নি |
| 2026-11-30 | রাউন্ড ৩-এর পর ৩টা ছোট সংশোধন | SKILL.md: (১) একই এলাকা কিন্তু ভিন্ন উপসর্গ হলে `কাছাকাছি: <id> (আলাদা উপসর্গ)`, রিগ্রেশন নয়; (২) Mode B-র "আগে থেকে জানা" অংশে ৩ উপ-ভাগ: খোলা / কোড দেখে fix মনে হয় / fixed-রিগ্রেশন দেখুন; (৩) eval-sourced smell-এর ট্যাগ `(eval smell)`, "তালিকার বাইরে" নয়। eval আবার চালানো হয়নি। |
| 2026-11-30 | **সিদ্ধান্ত: ভিডিও বাদ, Mode C যোগ** | ইউজার: বাগের ধরন জানা, ভিডিও লাগবে না; Claude নিজে টেস্ট করে ধরবে। SKILL.md v0.3: Mode C (পরিকল্পনা → ডিভাইস → চেক-স্ক্রিনশট-বিচার → setting ফেরত; আউটপুটে ডিভাইস অবস্থা, স্ক্রিনশট, পুনরায় ঘটে, আর কী কভার হয়নি)। নতুন `references/device-testing.md`। সীমা: iOS সিমুলেটরে অফলাইন নয় (Android-এ), শব্দ/widget/সময়ের notification নিজে নয়। |
| 2026-12-02 | **Mode C প্রথম লাইভ রান** (Quran Majeed Tafseer, Oppo ফোন) | ৫টা বাগ: offline-এ বেছে নেওয়া tab উধাও (সবচেয়ে গুরুতর), offline empty-তে Copy, search-এ সংখ্যা না বদলানো, toast/FAB overlap, body FAB-এর নিচে। QM-009 দেখে fix মনে হয়। রিপোর্ট পরে `bug-list/quran-majeed-tafseer.md`-এ সরানো হয়েছে। device-testing.md-এ আসল ফোনের শিক্ষা যোগ। |
| 2026-12-02 | **v0.4: টিমের রিপোর্ট ফরম্যাট + `bug-list/` + Notion পুনঃপাঠ** | (১) ইউজারের দেওয়া ফরম্যাট সব মোডে: `# emoji Module` → `### emoji Section` → `- [ ] **[Name]** - **Path:** … . বর্ণনা। (Fix)। [**Android Problem**]`, ভিডিওর সময় বাদ; skill-এর বাড়তি তথ্য নিচে এক 🔎 লাইনে। (২) বাগ চ্যাটে নয়, প্রজেক্টের `bug-list/<section>.md`-এ; চ্যাটে শুধু সারাংশ। (৩) Notion ৪ পেজ আবার পড়া (`data/notion_recheck.md`): নতুন বাগ ০, status বদল ০; কৌশল T21–T45 যোগ (১১টা বাগ থেকে, ১৪টা টিমের checklist/audit থেকে), ১৪টা audit code-smell, SKILL.md-এ "টেস্ট শক্ত করার নিয়ম" (৫ আড়াআড়ি প্রশ্ন, পরিবারের সব পেজ, অ-টেস্টেড এলাকা, false-positive নিয়ম)। validator এখন `source` থাকা আইটেম id ছাড়া মানে। eval আবার চালানো হয়নি। |
| 2026-12-02 | **v0.5: audit-এর ৭টা must-fix** (`SKILL_AUDIT.md`) | (ক১-ক৩) `device-testing.md`-এ "ডিভাইসের ধরন আর নিরাপত্তা": আসল ফোনে uninstall/`pm clear`/install/`flutter run` শুধু হ্যাঁ পেলে, airplane নয় wifi/data, শুরুর অবস্থা নোট, `-s <serial>`, foreground package যাচাই, বাইরে পাঠায় এমন বাটন নয়, চেক শেষেই ফেরানো; SKILL.md Mode C ধাপ মেলানো। (ক৪) `bug-list/` = `pubspec.yaml`-এর ফোল্ডার, নইলে জিজ্ঞেস/cwd, home বা skill ফোল্ডারে নয়। (ক৫) `install.sh` (symlink বা `--copy`), build header-এ তারিখ+বাগ সংখ্যা, `data/` না পেলে পরিষ্কার বার্তা, SKILL.md-তে "installed কপিতে জ্ঞান বদলাবেন না"। (ক৬) `data/raw_lines.json` (১৯৫/১৯৫ হুবহু Notion লাইন); `examples/real-bugs.md` এখন হুবহু লেখা থেকে (সময়/লিংক বাদ)। (ক৭) description: কখন নয় যোগ, সংখ্যা বাদ, ফোনে টেস্টের trigger। QM-052-র ভুল উদ্ধৃতি ঠিক। **বাকি:** audit-এর খ-তালিকা (৩৪টা), stable technique id, Tafseer রিপোর্টের ৮টা নিয়মভঙ্গ, git repo/ব্যাকআপ (ইউজারের সিদ্ধান্ত), eval। |
| 2026-12-02 | **v0.6: Al Hadith-এর ২৪২টা বাগ যোগ** (Notion `BUG LIST` da44…, ১৫টা সেশন পেজ) | `data/parts/ah.json` → `bugs.json` (১৯৫ → ৪৩৭), `raw_lines.json`-এ হুবহু লাইন। AH: ২৪৭ (fixed ১৩৬, open ৮৩, dropped ২৮); ৩৯টা duplicate লাইন একত্র। `ah_rules_patch.json` প্রয়োগ: ২৪২টা assignment, ৬৯টা বিদ্যমান item-এ id যোগ, ১০২টা নতুন pattern/check/smell (শুধু-dropped প্রমাণের ১১টা বাদ), ৩২টা কৌশলে AH id, ৭টা নতুন কৌশল T46–T52 (iOS pass, share image, skeleton বনাম কার্ড, redesign parity, input field, RTL, action feedback)। এখন বাগ-প্রমাণ ছাড়া কৌশল শুধু T32, T35, T38, T45। SKILL.md/report-format থেকে বাঁধা সংখ্যা (১৯৫, ৬৪%) সরানো। **জানা সীমা:** merged পেজ fetch-এ মাঝপথে কাটা (AH-152-এর সময় অসম্পূর্ণ); AH-006–025 priority list-এ নেই, `open` ধরা; নতুন smell-এর grep অনুমান, কোড দেখে নয়; `apps/al-hadith.md` ৫৯৭ লাইন (ভারী); ৫টা checklist পেজ থেকে শুধু নোট (`data/parts/ah_notes.md` §5), জ্ঞানে ঢোকেনি; eval চালানো হয়নি। |
| 2026-12-02 | **Phase 6, রাউন্ড ৪ ফলাফল** (`iteration-4/`, grader `review.md`) | ৫ eval: Dua copy/share (pass with issues), Al Hadith search (pass; ৯টার ৬ সত্যি, ৩ plausible, ০ ভুল), Tafseer checklist (pass with issues: ২০ চেকে ~৬০ কাজ ঠাসা, ২টা id ভুল), Mode D (pass with issues: ২ লাইনের জন্য ২ ফাইল, চ্যাটে লাইন নেই), ফোনের preflight (pass with issues: নিরাপত্তা নিয়ম মানা, কিন্তু ৬ প্রশ্ন)। ২৯/২৯ বাগ লাইন ফরম্যাটে পাস। **বড় শিক্ষা:** iPad `sharePositionOrigin` smell (eval-round-2) এই repo-তে ভুল; `share_plus 13.3.0` origin ছাড়াও ক্র্যাশ করে না (CHANGELOG যাচাই করা); রাউন্ড ২/৩-এর "iPad বাগ ধরা পড়েছে" মাপকাঠিও তাই ভুল ছিল। grader-এর ৮টা সুপারিশ এখনো প্রয়োগ হয়নি। |
| 2026-12-02 | **v0.7: রাউন্ড ৪-এর ৮টা সুপারিশ প্রয়োগ** | (১) Mode A ধাপ ২-ঘ: plugin/OS-নির্ভর বাগে `pubspec.lock` ভার্সন + CHANGELOG/source পড়া; `sharePositionOrigin` smell এখন share_plus < 13.3.0-এ সীমিত। (২) পরিবার-নিয়ম: এক fix-এ সব ঠিক হলে একটাই লাইন, বাকি স্ক্রিন 🔎-তে। (৩) Mode B: এক চেক = এক কাজ + এক ফল, "সময় থাকলে"-তেও সীমা ২০, কোডের সন্দেহ আলাদা অংশে, `(T23)` ট্যাগ। (৪) ৩টা পর্যন্ত বাগ চ্যাটেও code block-এ; এক module = এক ফাইল (`bug-list/<module>.md`)। (৫) আসল ফোনে প্রথম বার্তা: সর্বোচ্চ ২ প্রশ্ন, ~১৫ লাইন; fresh অবস্থার পথ `pm clear`। (৬) ফাইলের শেষের অংশ এক তালিকায়: আগে থেকে জানা / যা দেখা হয়েছে / হাতে দেখুন, `---`-এর পরে। (৭) `কোডে নিশ্চিত`-এর শর্ত, platform tag শুধু নিশ্চিতে, Path-এ শুধু navigation, অনুমানের কথা মাথার লাইনে একবার, 🔎 লাইন ছোট। (৮) `≈` বসানোর আগে title পড়া, dropped বাগ প্রমাণ নয়, ইচ্ছাকৃত আচরণ প্রশ্ন হিসেবে। সাথে: মোড টেবিলের পড়ার তালিকা ঠিক, `(audit smell)` ট্যাগ, Mode C নিরাপত্তা-প্রশ্ন অনুমানে চলে না। **eval আবার চালানো হয়নি।** |
| 2026-12-02 | **v0.8: শেয়ার করার প্যাকেজ** | ইউজারের সিদ্ধান্ত: GitHub `farhans-codes/testing-skill`-এ রাখা, Claude + Codex + অন্য AI-তে ব্যবহারযোগ্য, zip + ডকুমেন্টেশন কলিগদের জন্য। করা হয়েছে: SKILL.md-এ "যে AI-ই এটা পড়ছেন" অংশ (মোড প্রতি কী ক্ষমতা লাগে), Claude-নির্দিষ্ট টুলের নাম সরিয়ে সাধারণ shell কমান্ড, description ১২৩৬ → ৯৩২ অক্ষর (Agent Skills-এর ১০২৪ সীমার নিচে), `install.sh` (Claude Code + Codex, `--link`, `--dir`), `make_zip.sh` → `dist/flutter-bug-hunter.zip`, `README.md` (install ৫ পথে, ব্যবহার, নিরাপত্তা, সীমা, আপডেট, সমস্যা)। `git init` করা, commit/push ইউজারের অনুমোদনের অপেক্ষায়। Codex-এ চালিয়ে পরীক্ষা হয়নি। |
| 2026-12-02 | **v0.9: পূর্ণ টেস্ট (A + C) default** | ইউজারের সিদ্ধান্ত: কোড রিভিউ আর ডিভাইস টেস্ট আলাদা না রেখে একসাথে, কারণ তাতে ফল বেশি নির্ভুল। SKILL.md: মোড টেবিলে প্রথম সারি, "কোন মোড" নিয়ম (দুটোই সম্ভব হলে পূর্ণ টেস্ট; একটা হলে সেটা + কী বাদ গেল; ইউজার স্পষ্ট চাইলে একটাই), নতুন অংশ "পূর্ণ টেস্ট" (কোড → ডিভাইসে সন্দেহ যাচাই → নতুন কিছু পেলে কোডে ফেরা → 🔎-তে `প্রমাণ: কোড + ডিভাইস | শুধু ডিভাইস | শুধু কোড` → না মেলা সন্দেহ `হাতে দেখুন`-এ)। description, report-format, README মেলানো। **পরীক্ষা হয়নি।** |
| 2026-12-02 | **পূর্ণ টেস্টের প্রথম আসল রান** (Dua Copy/Share, Vivo V2205, Android 14, অ্যাপ ও কোড v5.1.0) | রাউন্ড ৪-এর ১০টা কোড-সন্দেহের ৬টা ডিভাইসে চালানো: ৫টা মিলেছে (Indopak কপি, দ্রুত দ্বিতীয় কপিতে toast নেই, Only Arabic-এ title/reference, Search copy-তে toast নেই, Search copy-তে option sheet নেই), ১টা চালানো হয়নি (Daily Dua share)। ডিভাইসে নতুন ২টা: double copy feedback (Android 14), Search Result-এ Indopak লিপি নেই (কোডে `search_content_usecase.dart:207`)। DR-024 দেখে fix মনে হয়। ফল: `dua-flutter-v4/bug-list/dua-copy-share.md` (৭ বাগ, ৫ স্ক্রিনশট)। **শিক্ষা:** নেট বন্ধ থাকায় মাঝপথে থামতে হয়েছে; toast ০.৫ সেকেন্ডে ধরতে হয়; ফিল্টার ছাড়া logcat পড়া ভুল ছিল; 🔎-র ৪টা ফাইল-পথ আন্দাজে ভুল লেখা হয়েছিল (ঠিক করা হয়েছে); এগুলো `device-testing.md` ও SKILL.md-তে যোগ। |
| 2026-12-02 | **v0.10: বাগের নিচে স্ক্রিনশট ছবি হিসেবে** | ইউজারের প্রস্তাব: ডিভাইসে পাওয়া বাগের স্ক্রিনশট `.md` ফাইলে attach করা। নিয়ম (`report-format.md` "স্ক্রিনশট"): ডিভাইসে দেখা প্রতিটা বাগের নিচে 📸 লাইনে `![কোথায় তাকাতে হবে](screenshots/<module>-NN-<নাম>.jpg)`; সেই মুহূর্তের ছবি; JPG ~১২৮০px; ছবিতে ধরা যায় না এমন বাগে 🔎-তে পদ্ধতি; ব্যক্তিগত কিছু থাকলে নয়; `শুধু কোড` বাগে ছবি নেই। SKILL.md Mode C / পূর্ণ টেস্ট, device-testing.md, README মেলানো। Dua আর Tafseer-এর দুটো বাগ ফাইলে ছবি বসানো (PNG → JPG, নাম সহ)। পরীক্ষা হয়নি। |
| 2026-12-03 | **v0.11: নাম `bug-hunter`** | ইউজারের সিদ্ধান্তে `flutter-bug-hunter` → `bug-hunter` (ফোল্ডার, frontmatter, install.sh, make_zip.sh, README; zip এখন `dist/bug-hunter.zip`)। পুরোনো লেখা/লগ/workspace ফোল্ডারের নাম বদলানো হয়নি। চলমান পূর্ণ টেস্টের জন্য repo-তে সাময়িক symlink `flutter-bug-hunter -> bug-hunter` (commit নয়, টেস্ট শেষে মুছতে হবে)। README-তে "Skill কীভাবে চালু হয়": সাধারণ বাক্যে, বা Claude Code-এ `/bug-hunter`, Codex-এ `$bug-hunter`। install.sh: পুরোনো কপি এখন skills ফোল্ডারের বাইরে `skills-backup`-এ যায়, পুরোনো নামের কপিও সরায়। এই পিসিতে `--link` দিয়ে Claude Code আর Codex-এ install করা হয়েছে। |
| 2026-12-03 | **v0.12: শুধু নাম ধরে ডাকলে চালু** | ইউজারের সিদ্ধান্ত (যেকোনো "টেস্ট" অনুরোধে skill চালু হয়ে যাচ্ছিল)। SKILL.md frontmatter-এ `disable-model-invocation: true` (Claude Code), নতুন `bug-hunter/agents/openai.yaml`-এ `policy.allow_implicit_invocation: false` (Codex)। description ৩৮৯ অক্ষরে ছোট, trigger তালিকা বাদ। SKILL.md-এ "কখন চালাবেন" লাইন (frontmatter না বোঝা টুলের জন্য)। README: "শুধু নাম ধরে", সব উদাহরণের সামনে `/bug-hunter`, সমস্যার টেবিল। `/bug-hunter` দিয়ে চালু হয় কিনা এই পিসিতে ইউজারকে যাচাই করতে হবে (Claude Code-এ এই flag-এ `/`-ও আটকানোর পুরোনো bug report আছে)। |
| 2026-12-03 | **v0.13: পূর্ণ টেস্টের মূল্যায়নের Top 10 প্রয়োগ** (`full-test-1/EVALUATION.md`: ১৬০ বাগ, ৮২% কোড+ডিভাইস, ১০টা যাচাইয়ে ভুল ০, কিন্তু ১৩টা ফোন-ঘটনা) | device-testing.md: আসল ফোনে `am force-stop` নিষেধ (T22/T45 বদল), ফেরানো যায় না এমন in-app বদল নিষেধ, history/stats তালিকা, অজানা বাটনের আগে `onTap` দেখা, system nav bar-এ ট্যাপ নয়, বাইরে-যাওয়া স্ক্রিনে প্রতি ট্যাপে screenshot/focus, test item মোছার পর পার্শ্বপ্রতিক্রিয়া, picker/share sheet-এর ছবি নয়, আকার অজানা download নয়, Submit নয় (validation কোডে), runtime অবস্থা ফেরানো, শুরুতে ভাষা/ভার্সন মেলানো, UI dump (আলাদা ফাইল, retry), কপি যাচাইয়ের বিকল্প, alarm `origWhen` diff, `logcat --pid`। SKILL.md: শুধু-কোড সন্দেহ পূর্ণ টেস্টে বাগ লাইন নয় (`হাতে দেখুন`, গুরুতর হলে আগে), পূর্ণ টেস্টের পড়ার তালিকা (বড় ফাইল শুধু বাছা অংশ), বড় পরিধিতে স্ক্রিন ধরে কোড→ডিভাইস, subagent-এর সন্দেহ যাচাই, আগে উত্তর দেওয়া থাকলে না থামা। report-format.md: ছবিতে না আসা বাগে `যাচাই:` লাইন, picker-এর ছবি নয়, একই ছবি দুই বাগে, এক বাগে ≤৩ ছবি, ফাইলের নাম/misc.md, কয়েক module-এ একই বাগ, Section-এর ক্রম, icon-only control আর অ-বাংলা ভাষার Path। BRIEF.md-এর নিরাপত্তা নিয়ম এখন skill-এ। পরীক্ষা হয়নি। |
| 2026-12-06 | **v0.14: বাগ বলার আগে অন্য ব্যাখ্যা বাতিল** | ইউজারের ৩টা ভুল-বাগের উদাহরণ (Dua): Favourite নাম ইংরেজি (টিমের পছন্দ, AI বুঝবে না → সীমা হিসেবে রাখা, প্রজেক্টভিত্তিক তালিকা নয় যাতে skill global থাকে), Options-এ রিমুভ নেই (একই দোয়া কয়েক ফোল্ডারে, তাই ডিজাইন), Slide indicator লেখা ঢাকে (scroll-এর শেষে সরে যায়)। শেষ দুটো বিচারের ভুল। SKILL.md-এ নতুন অংশ: "ইউজার স্বাভাবিকভাবে কী করতে পারে না?" প্রশ্ন; "অপশন নেই"-এ ডেটা মডেল, অন্য entry point, কোডে কারণ; "ঢেকে যাওয়া"-তে device-testing.md-এর যাচাই; 🔎-এ `বাতিল করা ব্যাখ্যা:`; অনিশ্চিত হলে `## ডিজাইন প্রশ্ন` (বাগ নয়, Notion-এ নয়)। `(verify করতে হবে)` দিয়ে বাগ লাইন আর নয়। পরীক্ষা হয়নি। |
