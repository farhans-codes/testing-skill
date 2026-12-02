# Al Hadith — BUG LIST extraction notes

উৎস: Notion `BUG LIST` (data source `collection://c944e2b1-8826-8300-8c1f-8703c3cb95d4`), ২১টি পেজ। Read-only fetch, ২০২৬-১২-০২। আউটপুট: `data/parts/ah.json` → `AH-006 … AH-247` (২৪২টি বাগ)। `25/11/26 after 5%` আগেই `AH-001…005` হিসেবে আছে, আবার তোলা হয়নি।

মোট: fixed ১৩১ · open ৮৩ · dropped (strikethrough) ২৭ · dropped (developer reply) ১। platform: android ৩৭, ios ১০, null ১৯৫।

## 1. পেজ-ভিত্তিক টেবিল

"to-do" = পেজে পাওয়া মোট to-do লাইন; "নেওয়া" = `ah.json`-এ যত entry; "checked" = নেওয়া entry-র মধ্যে টিক দেওয়া।

| পেজ | তারিখ | session type | to-do | নেওয়া | checked | skipped | duplicate |
|---|---|---|---|---|---|---|---|
| `Bug test 25/8/26` | 2026-08-25 | বহু-ভাষা (Arabic/Urdu/Indonesian) pass, ৫টি ভিডিও + শেষে "Arabic Cancel Prioriti Listing" (Priority 1/2 triage) | 47 | 34 (AH-006–039) | 10 | 0 | 13 (একই পেজে ভিডিও toggle + priority list) |
| `Redesign ` | নেই | redesign reference (Figma link + "Current" স্ক্রিনশট) | 0 | 0 | 0 | 0 | 0 |
| `Bug test 04/10/26 - 05/10/26` | 2026-10-04 | সাধারণ বাগ টেস্ট (২ ভিডিও) | 11 | 11 (AH-040–050) | 5 | 0 | 0 |
| `Bug test 06/10/26` | 2026-10-06 | সাধারণ বাগ টেস্ট (৩ ভিডিও) | 21 | 21 (AH-051–071) | 9 | 0 | 0 |
| `Sufi vai` | নেই | reviewer session (Video 1 = `[Android - …]`, Video 2–4 = sufi) | 70 | 39 (AH-072–110) | 11 | 5 | 26 লাইন merged পেজে চলে গেছে |
| `Saif-Sufi bugs (merged)` | নেই | দুই reviewer-এর merged তালিকা (⭐ Functional / 🎯 UI Problem) | 42 | 42 (AH-111–152) | 35 | 0 | 25 entry-তে `duplicate_of_page: ["Sufi vai"]` |
| `12 OCT` | 2026-10-12 (বছর অনুমান) | Android বাগ টেস্ট | 6 | 6 (AH-153–158) | 6 | 0 | 0 |
| `12/10/2026 -farhan` | 2026-10-12 | farhan-এর session (৫ ভিডিও) | 18 | 18 (AH-159–176) | 10 | 0 | 0 |
| `12/10/26 - before rels ` | 2026-10-12 | before release | 7 | 7 (AH-177–183) | 0 | 0 | 0 |
| `14/10/26 - post release 5%` | 2026-10-14 | post release 5% | 14 | 14 (AH-184–197) | 11 | 0 | 0 |
| `25/10/26 - ios bug test ` | 2026-10-25 | iOS | 10 | 10 (AH-198–207) | 0 | 0 | 0 |
| `01/11/26` | 2026-11-01 | সাধারণ (AI Search / নতুন Search) | 12 | 12 (AH-208–219) | 8 | 0 | 0 |
| `12/11/26` | 2026-11-12 | সাধারণ (Sadaqa reminder + Arabic ভাষা) | 8 | 8 (AH-220–227) | 8 | 0 | 0 |
| `16/11/26 - tab bug` | 2026-11-16 | tablet | 12 | 12 (AH-228–239) | 12 | 0 | 0 |
| `23/11/26` | 2026-11-23 | release 8.2.0-এর আগে (৪ ভিডিও) | 8 | 8 (AH-240–247) | 6 | 0 | 0 |
| `25/11/26 after 5% ` | 2026-11-25 | post release 5% | — | আগেই AH-001–005 | — | — | — |

Duplicate মোট ৩৯টি লাইন একত্র করা হয়েছে (১৩ in-page + ২৬ cross-page)। দুই ক্ষেত্রেই পরের wording রাখা হয়েছে, আগের লাইন `raw_fields.earlier_raw`-এ আছে।

Skipped ৫টি (সব `Sufi vai`-এর নিচের দুই callout থেকে, শিরোনামহীন ছোট নোট): `Round circle`, `Use custom dropdown` (২ বার), `Shared image spacing`, `Align center instead of top`।

শিরোনাম ছিল না, তাই title অনুমান করা (`title_inferred: true`): AH-110, AH-157, AH-158।

## 2. Module → Section heading (যা আসলে ব্যবহার হয়েছে)

গঠন তিন রকম:

- **Module ছাড়া** (`Bug test 25/8/26`-এর ভিডিও toggle): শুধু `### ` section। যেমন `### 🏠 Home`, `### 📑 Subject-wise Hadith`, `### 🔖 Collection`, `### 👥 About Writers`, `### 📚 Publishers and Translators`, `### 🏠 App Launch & Language Switch`, `### 📥 Download & Storage (Unduhan & Penyimpanan)`, `### 📖 Hadith Detail / Reading Page`, `### 📑 Hadith Chapter List (Sub-category Page)`, `### 👤 Profile Page`, `### 🧭 Bottom Navigation`, `### 🔍 Search`, `### 🏠 Home & Book List (Arabic Mode)`, `### 🤲 Sadaqah Jariyah`, `### 🏷️ Tahqiq (Classification)`, `### ⚙️ Hadith Details & Settings (Arabic Mode)`, `### 📚 Chapter List & Content (Arabic Mode)`, `### 🔍 Hadith Search`, `### ℹ️ Info & Drawer Pages`, `### 📅 Daily Hadith & Hadith Details`, `### 📑 Tab Bar`, `### 💬 Toast Notification`, `### 🔄 Tab Switch & List View`। একই পেজের triage অংশে module হলো `# 🔴 Priority 1 — এখনই Fix করা উচিত` ও `# 🟡 Priority 2 — পরের Release-এ Fix করা যেতে পারে`।
- **`# module` → `### section`** (বেশিরভাগ পেজ):
  - `# 📖 Hadith` (সবচেয়ে বেশি; প্রায় সব কিছু এর নিচে পড়ে) → `### 📰 Hadith Feed`, `### 📖 Hadith Details Page`, `### 📄 Hadith Details Page`, `### 📖 Hadith Detail View`, `### 📖 Hadith Details`, `### 📑 Hadith Detail Options`, `### 🔍 Hadith Search`, `### 🔍 Search Page`, `### ❓ Hadith Quiz`, `### ❓ Quiz (হাদিস কুইজ)`, `### 🌅 Daily Hadith (আজকের হাদিস)`, `### 🌟 আজকের হাদিস (Today's Hadith)`, `### 🔍 Tahqiq (তাহকিক)`, `### 📜 Tahkik`, `### 🏠 Hadith Home & Download Manager`, `### ⬇️ Download Manager`, `### 📍 Location Permission Page`, `### 📅 Hadith Reading Plan`, `### 📅 Hadith Planner`, `### 📝 Hadith Reading Planner (Plan)`, `### 📅 Create Reading Plan`, `### 📝 Create Note Bottom Sheet`, `### 🗓️ Monthly Calendar Share`, `### 🗓️ Islamic Calendar`, `### 📚 বিষয়ভিত্তিক হাদিস`, `### 🏷️ Subject-wise Hadith`, `### 📚 Subject-wise Hadith`, `### 🔍 হাদিস যাচাই`, `### 📚 Hadith Book Chapters`, `### 📖 Hadith Chapter Details`, `### 📚 Hadith Book & Chapters`, `### 📑 Chapter List`, `### 🎴 হাদিস ফ্ল্যাশ কার্ড`, `### 🗂️ Hadith Flashcard`, `### 🗂️ Flashcards`, `### 🃏 Hadith Flashcards`, `### 🤝 Sadaqah`, `### 🧭 Qibla & Prayer Times`, `### 🔔 App Alerts & Toasts`, `### ✍️ Author Details`, `### 📱 Home Widgets`, `### 👤 Profile Tab`
  - `# 📅 Calendar` → `### 🗓️ Monthly Calendar (মাসিক ক্যালেন্ডার)`, `### 🗓️ মাসিক ক্যালেন্ডার`
  - `# 📱 Al Hadith General` → `### 🔄 App Navigation & Animation`
  - `# 🗓️ পরিকল্পনা (Plan)` → `### 🔔 Notification Navigation`; `# 📅 পরিকল্পনা (Reading Plan)` → `### 📖 হাদিস পড়ার প্ল্যান`; `# 📋 Plan` → `### 🗓️ নতুন প্ল্যান তৈরি (তারিখ বেছে নিন Dialog)`
  - `# 👤 Profile` → `### 📊 লাইফটাইম অ্যাক্টিভিটি ও কার্যক্রম`, `### 📊 Lifetime Activity`, `### 🪪 Profile Page`
  - `# 🎴 ফ্ল্যাশকার্ড (Flashcard)` → `### 📖 হাদিস ফ্ল্যাশ কার্ড`
  - `# 📥 Download Manager` → `### 📂 Download List`; `# 📚 Download Manager` → `### 📄 Page: Download Manager List`
  - `# 🎯 Hadith Quiz` → `### ⏳ Quiz Download Screen`, `### 📋 Quiz Home`; `# 📝 Hadith Quiz` → `### 🎯 Quiz Page`
  - `# ⚙️ Settings` → `### ⏰ Notification Settings`
  - `# ⏱️ Prayer Time (ওয়াক্ত)` → `### 📍 Location Permission`, `### 📜 Forbidden Prayer Time Reference Page`; `# 🕌 নামাজের সময়` → `### ⚠️ নিষিদ্ধ সময়`, `### ⏱️ নামাজের সময় ও ট্র্যাকিং`; `# 🕌 Prayer Times` → `### 🗓️ Salah Tracking Progress`; `# 🕌 Prayer & Calendar` → `### ⏰ Prayer Times (Waqt)`, `### 📅 Monthly Calendar`
  - `# 📖 হাদিস` → `### 📑 বুকমার্ক ও পিন কালেকশন`
  - `# 🔍 Search` → `### 🔎 Search Page`; `# 🔖 Collection` → `### 📁 Bookmarks`
  - `# 🧭 Qibla Compass` → `### 🧭 Qibla Compass Page`; `# 🧭 Qibla` → `### 🕋 Qibla Compass`
  - `# 🤲 Sadaqa` → `### 🔔 Sadaqa Reminder Notification`, `### 📋 Sadaqa Reminder Bottom Sheet`, `### 💚 Sadaqa Page`; `# 🔔 Sadaqah Reminder` → `### 📄 Page: Home / Sadaqah Reminder Bottom Sheet`
  - `# 🚀 App Launch` → `### ✨ Splash Screen`; `# 🏠 Home` → `### 🕒 Latest`; `# 📖 Hadith Detail` → `### 📄 Page: Hadith Slide View`
- **Android reviewer ধাঁচ** (`Sufi vai` Video 1, `12 OCT`, `23/11/26` Video 4): section সবসময় `### 📄 Page: <নাম>` এবং title `[Android - …]`। Module: `# 🌐 Common & Onboarding`, `# 📍 Location & Compass`, `# 📖 Hadith`, `# 📅 Tools & Utilities`, `# 👤 Profile & Collection`।
- **Merged পেজ**: toggle = `⭐ Functional` / `🎯 UI Problem`, module `## ` level-এ (`## 📖 Hadith`, `## 📥 Download Manager`, `## 🔖 Collection`, `## ⚙️ Settings`)। `ah.json`-এ `module` হিসেবে `## …` verbatim রাখা, toggle নাম `raw_fields.toggle`-এ।

লক্ষণীয়: একই feature-এর heading পেজভেদে আলাদা বানান/ভাষা/emoji (Tahqiq/Tahkik/তাহকিক, Plan/Planner/পরিকল্পনা)। তাই heading দিয়ে group না করে path দিয়ে করা ভালো।

## 3. Bug-dense এলাকা

| এলাকা | সংখ্যা | ids |
|---|---|---|
| Hadith Details / Reader (grade modal, more options, fast scroll, Word by Word, slide view) | ৩৪ | AH-014, 037, 053, 054, 077–082, 113–116, 120, 135–143, 153, 156, 158, 159, 196, 199, 216, 217, 224, 246 |
| Reading Plan / Planner | ১৮ | AH-048–050, 055, 071, 093–097, 121, 122, 151, 175, 176, 191, 227, 234 |
| Search (popular/history chip, filter, AI Search) | ১৭ | AH-006, 007, 018, 019, 058, 059, 112, 133, 198, 208–213, 225, 239 |
| Prayer Time / Location permission / Qibla | ১৭ | AH-052, 075, 110, 131, 132, 165, 166, 177–181, 192, 201, 203, 229, 237 |
| Hadith Feed (Reels, share/copy, shimmer) | ১৬ | AH-056, 057, 087, 088, 152, 160, 167, 168, 170–172, 182–184, 200, 231 |
| Monthly Calendar + share image | ১২ | AH-045, 046, 060–064, 090, 091, 173, 193, 230 |
| Quiz | ১২ | AH-043, 044, 103, 104, 163, 169, 185, 218, 219, 232, 242, 243 |
| Subject-wise Hadith | ১২ | AH-022, 023, 030–032, 065, 066, 089, 106–108, 236 |
| Collection / Note bottom sheet (reader থেকে) | ১১ | AH-117–119, 144–150, 226 |
| Download Manager | ১০ | AH-036, 051, 092, 102, 111, 123, 127, 134, 161, 245 |
| Sadaqa (page + reminder) | ১০ | AH-010, 186–188, 220–223, 228, 247 |
| Flashcard | ৮ | AH-070, 130, 155, 174, 189, 190, 207, 233 |
| Profile | ৮ | AH-029, 068, 069, 101, 109, 214, 215, 238 |
| Daily / Today's Hadith | ৭ | AH-009, 021, 027, 040, 041, 098, 164 |
| Tahqiq | ৭ | AH-011–013, 042, 076, 079, 235 |

## 4. নতুন pattern / tester technique (T1–T45 ও taxonomy-র তুলনায়)

তুলনা করা হয়েছে playbook-এর T-heading ও keyword grep দিয়ে; পুরো playbook লাইন ধরে পড়া হয়নি।

1. **Tablet-এ পেজ ধরে ধরে sweep (T41-এর ফাঁক পূরণ)।** T41 বলে tablet নিয়ে "একটাও বাগ নেই"; এখন ১২টি আছে: AH-228–239। নতুন খুঁটিনাটি: landscape-এ পেজ অর্ধেক স্ক্রিন জুড়ে থাকে (AH-230), বড় স্ক্রিনে skeleton loader-এর item সংখ্যা কম (AH-236), portrait + landscape দুটোই আলাদা করে (AH-232, 235)।
2. **Dark mode বাগ (T41-এর আরেক ফাঁক)।** AH-033 (tab ripple), AH-156, 158 (modal button রং), AH-180 (icon alignment), AH-183 (unselected radio contrast)।
3. **iOS-only বাগ (playbook/taxonomy-তে "iOS" শব্দই নেই)।** `[iOS Problem]` tag: AH-198 (chip-এর টেক্সট নিচে নেমে থাকা), AH-203 (compass ডেটা লোড হয় না)। একই session-এ: toggle-এ slide-এর বদলে flash (AH-199, 201), placeholder নিচে নামা (AH-202), আরবি ফন্টে বাড়তি দাগ (AH-200)। AH-198-এর একই সমস্যা পরে AH-211 হিসেবে আবার এসেছে, অর্থাৎ chip/pill-এর vertical alignment বারবার ফেরে।
4. **Widget: preview বনাম বসানোর পর (T17 শুধু মান sync ধরে)।** AH-204 (preview-এর artwork বসানোর পর নেই), AH-205 (widget-এর নিচের label), AH-206 ("Add to home screen" বাটন সরাসরি যোগ করে না, শুধু নির্দেশনা দেখায়)।
5. **Redesign / আগের version-এর সাথে তুলনা।** `Redesign` পেজে কোনো বাগ নেই; শুধু Figma link আর "Report bottom sheet" ও "Search page"-এর Current স্ক্রিনশট। বাগ লাইনে তুলনার ধরন: আগের ডিজাইনে ফেরানো (AH-053), আগের version-এর মতো animation (AH-086), এক পেজে icon আপডেট হয়েছে কিন্তু পাশের পেজে হয়নি (AH-160), update-এর পর list-এর ক্রম বদল (AH-241), নতুন build-এ feature tutorial আসে না (AH-247)।
6. **Notification tap-এর পর Back গুনে দেখা।** foreground / background / terminated তিন অবস্থায় double navigation (AH-048, 049), আগে Home ঝলক দিয়ে তারপর গন্তব্য (AH-040), একটিতে tap করলে tray-র সব notification মুছে যায় (AH-050, dropped)।
7. **নির্দিষ্ট ডিভাইসে notification না আসা (OEM)।** AH-222: Oppo F19s-এ daily আসে কিন্তু Sadaqa reminder আসে না। playbook-এ OEM/ডিভাইস-নির্দিষ্ট কৌশল নেই।
8. **সাজেশন/filter-এর option কি সত্যিই ফল দেয়?** Popular search keyword-এ ফল নেই (AH-006, 112), filter-এ এমন grade যা ওই বইতে নেই বা grade-ই নয় (AH-058, 210, 013), সাজেশনের নম্বর খুব কম বইয়ে আছে (AH-225)।
9. **বন্ধ করা feature-এ বাইরের পথ দিয়ে ঢোকা।** AH-067: "হাদিস যাচাই" বন্ধ, কিন্তু OS share sheet-এর target দিয়ে ঢোকা যায় (dropped হলেও কৌশলটা নতুন)।
10. **Spam tap → toast queue, আর raw exception toast।** AH-217 (debounce নেই, toast জমে), AH-120 (দ্রুত Next-এ lag); AH-026 (`FirebaseCrashlytics` `PlatformException` toast), AH-245 (মাঝপথে নেট কাটলে `DioException` toast)। T10/T3 আছে, কিন্তু "toast জমা" ও "technical error টেক্সট" আলাদা করে নেই।
11. **Share image-কে আলাদা স্ক্রিন ধরে টেস্ট।** Calendar share card (AH-060–064, 091), screenshot share-এ bookmark icon ধরা পড়ে (AH-119)। T18 copy/share-এর টেক্সট ধরে, ছবির layout নয়।
12. **Shimmer/skeleton-এর আকার আসল কার্ডের সাথে মেলানো।** AH-031, 089, 106, 136, 152, 236; ডেটা লোড থাকা সত্ত্বেও fast-scroll ধরে রাখলে shimmer (AH-081)।
13. **ভাষা-নির্দিষ্ট rendering।** আরবি টেক্সট বাটন/tab/toast-এ নিচে নামা (AH-018, 019, 024, 025), উর্দু line height (AH-038), ইন্দোনেশীয় বাটন টেক্সট কাটা (AH-036), আরবি ভাষায় সংখ্যার ফন্ট (AH-226, 227), বাংলা মাত্রা ভাঙা (AH-143), লাম-আলিফ (AH-078, 135), RTL পেজে ইংরেজি fallback ডানে সারিবদ্ধ (AH-010, 020, 023)।
14. **Input-এর hint/placeholder ও validation state।** hint-এ "উদাহরণ:"/"যেমন," prefix (AH-145, 148, 151), placeholder টাইপ করা লেখার চেয়ে গাঢ় (AH-084), খালি শিরোনামে field-এ error state নেই (AH-149)।
15. **কাজ সফল হলে feedback নেই।** AH-096, 113, 114, 212।
16. **ব্যতিক্রমী item ও চরম অনুপাত।** 'ভূমিকা' অধ্যায়ে quiz বাটন নেই (AH-163); `8/2607`-এ progress `0%` (AH-242); sheet dismiss করা যায় না (AH-116, 117)।
17. **Double splash / cold start ঝলক।** AH-240 (native splash + Flutter splash)।
18. **Triage ধাপ।** `Bug test 25/8/26`-এর শেষে একই বাগ Priority 1/2-তে ভাগ করে developer-এর মন্তব্য যোগ ("Database Issue", "Alochona kora lagbe"): AH-026–039।

## 5. Checklist পেজগুলো থেকে

পড়ার মাত্রা: `CRITICAL CHECK LIST`, `Check list 23/11/26`, `V6 to V7 Check List` পুরো পড়া; `FULL CHECK LIST` পুরো পড়া (তবে পেজটি নিজেই SECTION 1 থেকে 4-এ লাফ দেয়, 2–3 নেই); `V4 - V7 Ui check list` (৯০৬ to-do) **শুধু outline + ৮টি অংশ পড়া**, ৪৮টি page-wise section skim করা হয়নি।

**`CRITICAL CHECK LIST` (v4/v5 → v6 migration সময়ের) — যা critical ধরা:**
- 🔴 TIER 1 Migration (Release Blocker): `v4.0.1 install → bookmark/pin/note বানাও → v6.0.0 upgrade → সব data intact (count match)`; hadith_id পুরোনো → নতুন mapping (`migration_mapping` table, composite key `bookId:oldId`); পুরোনো download করা book DB পড়া যায় কিনা; Firestore synced data restore।
- 🔴 TIER 1 Bookmark/Pin/Note edge case: force close-এর পর persist, দীর্ঘ title/content, emoji/RTL/যুক্তাক্ষর, `language` field NULL হলে default `'bn'`, cross-language data leak, 10,000+ bookmark।
- 🔴 TIER 1 Search: empty query, কোনো বই download নেই, সব বই deselect, `normal`/`full`/`partial`/`number` type, বাংলা digit → English digit, tashkeel সহ/ছাড়া, result cap 1000 ("1000+"), throttle 1s, `0` দিয়ে শুরু query block।
- 🟠 TIER 2: Firestore sync/conflict/ভিন্ন account; Notification (timezone বদল, permission deny, Android 12+ exact alarm, boot-এর পর re-schedule, killed state); Theme/Font/Localization (Urdu RTL, OS text scaler উপেক্ষা)।
- 🟡 TIER 3: Export/Import (corrupt JSON, পুরোনো schema, duplicate), lifecycle (mid-migration kill, force update), performance।
- 🆕 "Missing/Untested Areas": dead search path, iOS notification delegate comment out, hardcoded book ID mapping, search history stub।

**`FULL CHECK LIST`:** fresh install (splash, onboarding, permission), upgrade-এর পর setting persistence, Home ৪ tab (তখন Books/Categories/Tahkik/Collections), reader, search, bookmark/note/pin CRUD, last read, export/import round-trip, settings, notification, theme, ৪ ভাষা, download/offline, share/copy, auth/sync, review/update, announcement। বেশিরভাগ item টিক ছাড়া।

**`V6 to V7 Check List` (v6.0.5 → v7.0.0, 492 commits) — verbatim ছোট অংশ:**
- "আগে এটা পড়ুন" ৫টি বড় পরিবর্তন: বান্ডেল করা ২৫টা বাংলা বই সরানো; Profile ট্যাব Tahkik ট্যাবকে সরিয়েছে; ট্যাবলেটে rotation চালু (ফোন portrait লক); Firebase Remote Config লাইভ; App UI ভাষা ৪ → ১৭।
- Upgrade check:
  - `v6.0.5 থেকে upgrade করলে আগের ডাউনলোড করা বই হারায় না, Home-এ ঠিকঠাক দেখায়`
  - `Upgrade করা পুরোনো ইউজারকে আবার Onboarding দেখায় না (ভাষা/ডাউনলোড ধাপে ফেরত পাঠায় না)`
  - `Upgrade-এর পর Bookmark, Collection, Note, Last Read, Settings — সব অক্ষত আছে`
  - `Upgrade-এর পর পুরোনো বইয়ে “Update available” ব্যাজ আসে, update করলে কনটেন্ট ঠিক থাকে`
  - `Startup gate: স্টার্টআপ ১২ সেকেন্ডের বেশি লাগলে Retry / Exit বাটনসহ error কার্ড দেখায়`
  - `পুরোনো .sqlite ফাইল থাকা ডিভাইসে (upgrade case) সাইজ ও লিস্ট ঠিক দেখায়`
- "টেস্টের অগ্রাধিকার": ১) v6.0.5 → v7.0.0 upgrade path ২) ট্যাবলেট rotation ও layout ৩) ডাউনলোড / online-offline fallback ৪) Notification timing (`flutter_timezone` সরানো) ৫) নতুন ফিচার (Profile, AI Search, Word by Word, নতুন Search)।
- রিলিজের আগে: Remote Config-এর `ai_search_enabled`, `hadith_api_enabled`, DB version, base URL প্রোডাকশন মানে; AI Search host `beta.ihadis.com` ও Word-by-word host `dev.ihadis.com` বদল।
- Al Hadith-নির্দিষ্ট flow: Download Manager (resume হয় না, 50 MB সীমা, Delete All-এ bookmark অক্ষত), Online/Downloaded ট্যাব, kill switch, Go to Hadith (বাংলা/আরবি-ইন্ডিক সংখ্যা, `10a` আইডি), Word by Word, Profile habit tracker (streak, মধ্যরাত), Subject-wise DB। ট্যাবলেট অংশটাই একমাত্র বড় অংশ যা টিক ছাড়া।

**`V4 - V7 Ui check list` (skim):** "v4 vs v7 Complete UI QA Master Checklist"। মূল নিয়ম: v4 ও v7 পাশাপাশি install, একই বই/content; প্রতিটি mismatch-এ side-by-side screenshot; Test Matrix (Android/iPhone small, tablet portrait/landscape, Light/Dark/System, Online/Slow/Offline/recovery, Empty/Loading/Populated/Error, bn/en/ar/ur/id, min/max font)। Redesign sign-off-এর নিয়ম verbatim: `v4-এ page-টিতে যা যা করা যেত তার function inventory বানিয়ে v7-এ item-by-item parity check করা হয়েছে`। Issue note format: `Page → Element → Language → Light/Dark → Online/Offline → Device/Orientation`; severity: `🔴 Function broken · 🟡 UI mismatch · 🟢 Minor polish`; intentional redesign আর accidental regression আলাদা mark।

**`Check list 23/11/26` (8.2.0 release, `v8.1.2` → `8.2.0+124`):** P0 = আপগ্রেড/স্টার্টআপ/ডেটা, রিডিং প্রগ্রেস ও সিঙ্ক, দৈনিক হাদিস রিমাইন্ডার, CDN ক্যাটালগ ও বিষয়ভিত্তিক সংখ্যা। P1 = লিস্ট/স্লাইড ভিউ, সাদাকা রিমাইন্ডার ও টিউটোরিয়াল, সাদাকা প্রম্পট ও Firestore ব্যানার, ট্যাবলেট ও ক্র্যাশ ফিক্স। P2 = ভাষা/লেখা/রিলিজ কনফিগ। আলাদা অংশ: Firebase Analytics DebugView (event নাম ধরে যাচাই)। Upgrade check verbatim: `v8.1.2এ বুকমার্ক, পিন, নোট, Last Read, রিডিং প্ল্যান, ডাউনলোড করা বই এবং থিম ও ভাষা সেট করে 8.2.0+124এ আপগ্রেড করুন। প্রথম লঞ্চে প্রতিটি ডেটা ও সেটিং আগের মতো পাওয়া যায় এবং ডাউনলোড করা বই অফলাইনে খোলে।` ট্যাবলেট, দুই-ডিভাইস সিঙ্ক ও Analytics অংশ টিক ছাড়া।

## 6. অপাঠ্য / অস্পষ্ট

- `Saif-Sufi bugs (merged)` পেজের content শেষ লাইনে মাঝপথে কাটা: `(sufi - Video 4 - 00:46 - 0`। fetch-এ `truncated` flag নেই, তাই Notion-এই লেখা অসম্পূর্ণ মনে হয়। ফলে AH-152-এর timestamp অসম্পূর্ণ, আর Sufi-র বাকি লাইনগুলো (AH-102–109) merged পেজে নেই, `Sufi vai` থেকেই নেওয়া।
- `Bug test 25/8/26`: priority list-এর নাম "Arabic Cancel Prioriti Listing"। যে ২০টি বাগ ওই তালিকায় নেই (AH-006–025, বেশিরভাগ Arabic mode-এর) সেগুলো `open` রাখা হয়েছে এবং `raw_fields.not_in_priority_list: true` দেওয়া; এগুলো আসলে বাতিল কিনা পেজে স্পষ্ট লেখা নেই।
- Developer মন্তব্য "Database Issue" (AH-032, 034, 035) ও "Alochona kora lagbe" (AH-037) বাতিল হিসেবে ধরা হয়নি; status `open`, মন্তব্য `raw_fields.dev_note`-এ। শুধু AH-244 ("ETAO KISU KORA LAGBE NA") dropped।
- To-do-র রং (`green` / `purple` / `yellow` / `red`)-এর অর্থ কোথাও লেখা নেই; `raw_fields.color`-এ রাখা। AH-138-এর title-এর আগে `+++` আছে, অর্থ অজানা (`raw_fields.title_prefix`)।
- `Sufi vai` Video 1-এ "sufi" লেখা নেই এবং ধরন `[Android - …]` (অন্য reviewer-এর মতো); পেজের নাম ধরে reporter `Sufi` দেওয়া (AH-072–101), নিশ্চিত নয়। পেজের তারিখও নেই; `Sufi vai` ও merged পেজ database-এর ক্রম অনুযায়ী 06/10 ও 12 OCT-এর মাঝে বসানো।
- `12 OCT`-এ বছর নেই; 2026 ধরা হয়েছে।
- `16/11/26 - tab bug`-এ timestamp আছে কিন্তু কোনো ভিডিও link নেই, তাই `video_ref` null (AH-228–239)।
- `25/10/26 - ios bug test`-এর সব ১০টিকে platform `ios` দেওয়া; এর মধ্যে মাত্র ২টিতে (AH-198, 203) `[iOS Problem]` tag আছে, বাকিগুলো Android-এও থাকতে পারে।
- কাছাকাছি কিন্তু আলাদা লাইন একত্র করা হয়নি: AH-092 ≈ AH-123 (download cancel), AH-167 ≈ AH-171 (share-এ আরবি), AH-095 ≈ AH-121 (plan-এ বইভিত্তিক count), AH-156 ≈ AH-158, AH-198 ≈ AH-211।
- AH-156-এ এক to-do-তে দুইটি উপ-বাগ (Color Issue, Shape Consistency); একটি entry রাখা, `raw_fields.multi_part: true`, `expected` null।
- `Redesign` পেজের দুইটি ছবি (notion-file-block) খোলা হয়নি।
