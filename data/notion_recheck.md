# Notion পুনঃপাঠ (recheck) — লেখার ধরন, কভারেজ diff, কম-ব্যবহৃত টেস্টিং জ্ঞান

> পড়া হয়েছে: 2026-12-02 · শুধু পড়া (Notion-এ কিছু লেখা/কমেন্ট/তৈরি হয়নি)
> তুলনা: `data/bugs.json` (195), `data/taxonomy_rules.json`, `flutter-bug-hunter/references/test-playbook.md` (T1–T20)

## 0. কী কী পড়া হয়েছে

| অ্যাপ | মূল পেজ | ভেতরের পেজ (inline database-এর row) | অবস্থা |
|---|---|---|---|
| Al Hadith | `25/11/26 after 5%` | নিজেই একটা সেশন-পেজ (child নেই) | পড়া হয়েছে, last edited 2026-11-26 09:16 UTC |
| Quran Majeed | `🐞 BUG TEST` | Typography bug · full big test 29/10/26 · 3/10/26 · 09/11/26 - 12/11/26 · 19/11/26 - 22/11/26 · 25/11/26 - font size bug | **মূল পেজ + ৬টা child + inline database সবই এখন Trash-এ (`deleted`)**; মূল পেজ "blank" দেখায় (last edited 2026-12-01 03:06 UTC)। child-গুলো page id দিয়ে এখনো পুরো পড়া গেছে। |
| Dua & Ruqyah | `🐞 BUG LIST` | CHECK LIST · Bug 7/9/26 · bug list 28/09/26 · 29/09/26 · 5/11/26 -8/11/26 (+ মূল পেজে সরাসরি ২টা বাগ) | সব পড়া হয়েছে |
| One Ummah | `🐞 BUG LIST` | Critical Check list · Audit check list · Check List · Function Test · 📺 Video 3 · 27 july · 30 july | সব পড়া হয়েছে |

কোনো পেজে `truncated` বা `unknown_block` আসেনি। Dua-র `CHECK LIST` (৭৫ হাজার অক্ষর, ১৩৬৪ আইটেম) ফাইলে সেভ হয়ে এসেছে; পুরো outline আর মূল সেকশনগুলো পড়া হয়েছে, প্রতিটা লাইন নয়।

**যা পড়া যায়নি / হয়নি**
- `27 july` (One Ummah) পেজের ৩টা inline comment-এ শুধু ছবি (প্রতিটায় ১টা image, কোনো টেক্সট নেই); ছবি খোলা হয়নি।
- Google Drive-এর ভিডিওগুলো দেখা হয়নি (শুধু লিংক ও timestamp)।
- **Al Hadith-এর `BUG LIST` database-এ আরও ২০টা sibling পেজ আছে যেগুলো এই ৪টা URL-এর বাইরে** (নিচে §2.4)। শুধু একটা (`25/10/26 - ios bug test`) নমুনা হিসেবে পড়েছি, লেখার ধরন যাচাইয়ের জন্য।

---

## 1. লেখার ধরন (হুবহু)

### 1.1 পেজের গঠন

```
<অ্যাপের BUG LIST / BUG TEST পেজ>
└─ inline database "New database" (শুধু Name কলাম)
   └─ প্রতি টেস্ট-সেশনে একটা row/পেজ, নাম = তারিখ বা বিষয়
      └─ toggle heading (H1), যার শিরোনাম নিজেই ভিডিওর লিংক:  [Video 1](https://drive.google.com/…)
         ├─ # <emoji> Module
         ├─ ### <emoji> Section / Screen
         ├─ - [ ] / - [x]  বাগ লাইন (Notion to-do)
         └─ ---   (মডিউলের মাঝে; কখনো section-এর মাঝেও)
```

- **সেশন-পেজের নাম** (হুবহু): `09/11/26 - 12/11/26`, `19/11/26 - 22/11/26`, `25/11/26 - font size bug`, `full big test 29/10/26`, `3/10/26`, `Typography bug`, `Bug 7/9/26`, `bug list 28/09/26`, `29/09/26`, `5/11/26 -8/11/26`, `27 july`, `30 july`, `25/11/26 after 5% `, আর One Ummah-তে পেজের নামটাই ভিডিও লিংক: `[Video 3](https://drive.google.com/…)` (icon 📺)। নামে তারিখ + ঐচ্ছিক প্রসঙ্গ ("font size bug", "after 5%" = ৫% rollout-এর পর, "ios bug test", "before rels", "post release 5%", "tab bug")।
- **এক পেজে একাধিক ভিডিও** = একাধিক toggle (`Video 1` … `Video 5`)। প্রতিটা toggle-এর ভেতরে মডিউল heading আবার নতুন করে শুরু হয় (একই `# 🕌 Quran` একাধিক toggle-এ আসে)। বাগগুলো ভিডিওতে দেখানোর ক্রমে, timestamp মোটামুটি ঊর্ধ্বক্রমে।
- heading স্তর সবসময় `#` (H1) মডিউল আর `###` (H3) section; `##` ব্যবহার হয় না (শুধু checklist পেজে হয়)।
- মূল `BUG LIST` পেজেও (Dua) database-এর নিচে সরাসরি একটা `[VIDEO](…)` toggle আছে।

### 1.2 বাগ লাইনের হুবহু রূপ: দুইটা ধরন চালু আছে

**ধরন A — Quran Majeed, Al Hadith, Dua-র তারিখ-পেজ (নতুন, বেশিরভাগ বাগ):**

```
- [ ] **[Issue Name In Title Case]** - **Path:** Home -> A -> B. <বর্ণনা>। (<fix>)। (MM:SS - MM:SS)
```

- `**[...]**` bold, বর্গ-বন্ধনীসহ; তারপর ` - `; তারপর bold `**Path:**`; path-এর শেষে ফুলস্টপ `.`; বর্ণনা বাংলা দাঁড়ি `।` দিয়ে শেষ; fix সাধারণ `( )` বন্ধনীতে, শেষে `)।`; একদম শেষে ভিডিওর সময় `(00:13 - 00:30)` (ড্যাশের দুই পাশে space)।
- একাধিক সময়: `(01:58 - 02:31, 03:24 - 04:01)` বা `(02:17 - 03:25, 06:14 - 07:43)`।

**ধরন B — One Ummah সব পেজ + Dua-র মূল পেজ (পুরোনো):**

```
- [ ] **[Platform - Component]** - **Path:** Home -> A -> B. <বর্ণনা>। ([Fix: <fix>])। (MM\:SS-MM\:SS)
```

- bold ট্যাগের **ভেতরে আগে platform**, তারপর component (সমস্যার নাম নয়): `[Both Devices - Language List]`, `[Both Devices - App Bar / Scroll Behavior]`, `[Mobile App - Report Issue Blank Screen]`, `[Android - Content Loading/Empty State]`, `[Android / Both Devices - Hijri Date Syncing]`।
- fix বন্ধনীর ভেতরে আবার বর্গ-বন্ধনী: `([Fix: …])`, `([Instruction/Fix]: …)`, বা শুধু `([…])`।
- সময় space ছাড়া: `(00:00-01:13)`; দুইটা হলে `(02:47-02:59) & (05:39-06:05)`।
- section heading-এ `📄 Page:` উপসর্গ: `### 📄 Page: General Settings`।
- মডিউল heading দ্বিভাষিক: `# ⚙️ Settings (সেটিংস)`, `# 💬 Feedback & About (মতামত এবং অ্যাপ সম্পর্কে)`।

**platform ট্যাগ `[**iOS Problem**]`:** এই ৪টা পেজের ১৯৫টা বাগে **একবারও নেই**। নমুনা হিসেবে পড়া Al Hadith-এর sibling পেজ `25/10/26 - ios bug test`-এ আছে, এবং অবস্থান হলো **fix-এর পরে, timestamp-এর আগে**:

> `…(Chip-এর ভেতরের টেক্সটগুলোকে সঠিকভাবে middle-aligned করতে হবে)। [**iOS Problem**] (00:00 - 00:43)`

অর্থাৎ `report-format.md`-এ যে `[**Android Problem**]` শেষে বসানোর নিয়ম আছে তা ঠিক, তবে প্রমাণ শুধু `[**iOS Problem**]`-এর (ওই একটা পেজে ২ বার); `[**Android Problem**]` আমি কোথাও দেখিনি।

### 1.3 আসল বাগ লাইন (হুবহু উদ্ধৃতি)

1. Al Hadith · `# 🏠 Home` › `### 🤲 Sadaqa`
   > - [x] **[Sadaqa Reminder Save Failure]** - **Path:** Home -> Sadaqa. সাদাকাহ রিমাইন্ডারের বটম শীট থেকে নোটিফিকেশন টাইম সিলেক্ট করে "Turn on reminder" বাটনে ট্যাপ করলে রিমাইন্ডার সেভ হচ্ছে না এবং বারবার "An error occurred" টোস্ট এরর মেসেজ দেখাচ্ছে। (00:28 - 00:39)

2. Quran Majeed · `3/10/26` · `# 🕌 Quran` › `### 📜 Surah List`
   > - [ ] **[Offline Toast Message Dot]** - **Path:** Home -> Surah List. অফলাইন মোডে কোনো সূরাতে ট্যাপ করলে যে Toast মেসেজটি আসে ("Turn on the internet to read this section."), সেটির শেষে অপ্রয়োজনীয় ডট (.) শো করছে। ([Toast টেক্সটের শেষের ডট রিমুভ করতে হবে])। (00:15 - 00:25)

3. Quran Majeed · `09/11/26 - 12/11/26` · `# 📱 System & Navigation` › `### 🔙 App Exit Interaction`
   > - [x] **[Double Back Press Exit Logic]** - **Path:** Home. হোম পেজে ব্যাক প্রেস করার পর 'বের হওয়ার জন্য আবার ব্যাক বাটন ক্লিক করুন' Toast আসে। কিন্তু এই Toast স্ক্রিন থেকে চলে যাওয়ার (Dismiss হওয়ার) পরেও আবার ব্যাক প্রেস করলে অ্যাপ সরাসরি ক্লোজ হয়ে যাচ্ছে। (Toast স্ক্রিনে ভিজিবল থাকা অবস্থায় সেকেন্ড টাইম ব্যাক প্রেস করলেই কেবল অ্যাপ থেকে এক্সিট হবে। Toast চলে যাওয়ার পর ব্যাক প্রেস করলে সরাসরি এক্সিট না হয়ে পুনরায় Toast ট্রিগার হতে হবে)। (01:05 - 01:42)

4. Quran Majeed · `25/11/26 - font size bug` · `# 🧭 Navigation Drawer` › `### 📂 Drawer Menu` (fix ছাড়া, এক বাক্য)
   > - [x] **[Header Title Font Size]** - **Path:** Home -> Drawer. Drawer Header-এ থাকা "Quran Majeed" Title-এর Font Size ছোট হয়ে গেছে (তবে Version টেক্সটের সাইজ ঠিক আছে)। (01:43 - 01:51)

5. Quran Majeed · `25/11/26 - font size bug` · `# 🕌 Quran` › `### 🔢 Jump To Ayah`
   > - [x] **[Jump To Ayah Font Scaling]** - **Path:** Home -> Jump. Jump to Ayah Bottom Sheet-এর Title, Search bar-এর Placeholder Text, Surah list-এর নাম এবং ডানপাশের Ayah Number-এর Font Size ছোট হয়ে গেছে। (Bottom Sheet Title, Search placeholder, Surah list এবং Number-এর Font Size ১ বা ২ পিক্সেল বড় করতে হবে, Button text ঠিক আছে)। (01:27 - 01:50)

6. Quran Majeed · `19/11/26 - 22/11/26` · `# ⬇️ ডাউনলোড ম্যানেজার` › `### 📥 ডাউনলোড লিস্ট` (বাংলা heading, বাংলা UI টেক্সট উদ্ধৃত)
   > - [x] **[Offline Download Error Indicator]** - **Path:** ডাউনলোড ম্যানেজার. ইন্টারনেট না থাকলে অ্যাপের অন্য সব জায়গায় "ইন্টারনেট সংযোগ নেই" Toast দেখানো হয়, কিন্তু এখানে "প্রায়ার ডাটাবেস ডাউনলোড করুন" কার্ডে Toast না দেখিয়ে নিচে একটি inline red text ("ডাউনলোড হয়নি। আবার চেষ্টা করুন") দেখানো হচ্ছে। (এখানে inline text-এর বদলে অন্য জায়গার মতো Toast দেখাতে হবে)। (02:20 - 02:28)

7. Quran Majeed · `Typography bug` · `# 🧭 Bottom Navigation` › `### 🔘 Bottom Bar` (**রোমান হরফে বাংলা / Banglish**; শুধু এই পেজে)
   > - [x] **[Memorization Tab Label Text Overflow]** - **Path:** Home -> Bottom Navigation Bar. German language select kora thakle Bottom Navigation Bar-e Memorization tab-er text ("Auswendiglernen") beshi boro howay shundormoto space fit hocche na ebong text wrap hoye layout nosto korche. (Bottom Navigation Bar-e boro text-er poriborte Page Title-e thaka "Memorierung" shobdoti bebohar kora jete pare). (00:00 - 00:16)

8. Dua & Ruqyah · `29/09/26` · `# 🤲 Dua & Ruqyah` › `### 📖 Dua Details Page` (fix ছাড়া, দুইটা সময়)
   > - [ ] **[Incorrect Content Copied from Dua Card]** - **Path:** Home -> Dua -> Sleep -> Before Sleep. দোয়ার কার্ডের নিচের কপি মেনু থেকে 'শুধুমাত্র আরবি', 'শুধুমাত্র অনুবাদ' অথবা 'সম্পূর্ণ কপি' সিলেক্ট করলে সংশ্লিষ্ট কার্ডে থাকা দোয়ার টেক্সট কপি না হয়ে ক্লিপবোর্ডে সম্পূর্ণ ভিন্ন দোয়ার টেক্সট (যেমন: সুবহানাল্লাহ-এর জায়গায় আলহামদুলিল্লাহ, আল্লাহু আকবার ও ভিন্ন হাদিসের অংশ) কপি হয়ে পেস্ট হচ্ছে; বাংলা ও ইংরেজি উভয় ল্যাঙ্গুয়েজেই এই ডেটা মিসম্যাচ লক্ষ্য করা যায়। (02:17 - 03:25, 06:14 - 07:43)

9. Dua & Ruqyah · `bug list 28/09/26` · `# 🤲 Dua & Ruqyah` › `### 📑 Dua Options Menu` (শেষে developer-এর উত্তর)
   > - [x] **[Go to Main Page Icon Direction]** - **Path:** Home -> Dua -> Dua Details -> Options. "Go to Main Page" অপশনের বাম পাশের অ্যারো আইকনটি লেফট পয়েন্ট করে আছে। কিন্তু নেভিগেশন পেজ ফ্লো অনুযায়ী মেইন পেজে যেতে হলে আইকনটির ডিরেকশন বিপরীত অর্থাৎ রাইট-পয়েন্টিং হওয়া উচিত ছিল। ([আইকনটি Left-pointing থেকে পরিবর্তন করে Right-pointing করতে হবে])। (03:57 - 04:17) - যেটা আছে এটাই ঠিক। মূলত ব্যাক করতেছি।

10. One Ummah · `30 july` · `# 📱 Home Screen Widget` › `### 📄 Page: Widget UI & Hijri Sync` (ধরন B)
    > - [x] **[Android / Both Devices - Hijri Date Syncing]** - **Path:** Home -> Prayer Times Bar -> Adjust Hijri Date -> Home Screen Widget. অ্যাপের ভেতর থেকে হিজরি তারিখ পরিবর্তন/এডজাস্ট করলে (যেমন: ১৭ সফর) তা হোম স্ক্রিন উইজেটে আপডেট হচ্ছে না; উইজেটে আগের তারিখই (১৫ সফর) থেকে যাচ্ছে। ([অ্যাপের ভেতর হিজরি ডেট পরিবর্তনের সাথে উইজেটের রিয়েল-টাইম ডাটা সিঙ্ক নিশ্চিত করতে হবে]) (00:58-01:24)

11. Dua & Ruqyah · মূল পেজ · `# 🤲 Daily Dua` › `### 📄 Page: Daily Dua Screen` (ধরন B; path-এ দুইটা প্রবেশপথ `/` দিয়ে; অ্যাপের ভাষার টেক্সট হুবহু)
    > - [ ] **[Android - Content Loading/Empty State]** - **Path:** Push Notification (Tap) -> Daily Dua Page / Home -> Sidebar Menu -> Daily Dua. Daily Notification-এ ক্লিক করে অ্যাপে প্রবেশ করলে অথবা ম্যানুয়ালি মেন্যু থেকে Daily Dua পেজে গেলে কোনো দুয়া লোড হচ্ছে না। স্ক্রিনে শুধুমাত্র একটি Empty State ("Keine Dua verfügbar" / No Dua available) শো করছে। অ্যাপ ব্যাকগ্রাউন্ড থেকে Force Close করে পুনরায় ওপেন করার পরও একই সমস্যা (ডেটা না আসা) দেখা যাচ্ছে। ([Daily Dua-এর API রেসপন্স এবং লোকাল ক্যাশ লজিক চেক করে দুয়া সঠিকভাবে ফেচ এবং রেন্ডার করার ব্যবস্থা করুন]) (01:00-01:36)

### 1.4 আসলে ব্যবহৃত মডিউল → section heading (emoji সহ, হুবহু)

**Quran Majeed** (`BUG TEST`-এর ৬ পেজ)
- `# 🕌 Quran` → `### 📖 Tafseer Page` · `### 📜 Surah List` · `### 📖 Surah Detail Page` / `### 📖 Surah Details Page` / `### 📖 Surah Reading Page` · `### 📚 Tafseer Page` · `### 📚 Tafseer` · `### 🔍 Quran Search` · `### 🏠 Home Screen & Navigation` · `### 🏠 Home Page` · `### 🏠 Home / Surah List` · `### 🤲 Quranic Duas` · `### 📖 Mushaf View` · `### 🔊 Audio Settings & Playback` · `### 🔊 Audio Settings` · `### 📚 Subjectwise Quran` · `### 📑 Subjectwise Quran (Topics)` · `### 📝 Quran Grammar` · `### 🔢 Jump To Ayah` · `### ℹ️ Quran Info` · `### ⚡ Quick Access` · `### 🛠️ Quick Tools` · `### 📋 Copy Ayah` · `### 🔤 Word by Word` · `### 📖 Word by Word / Grammatical Analysis` · `### 📖 Last Read`
- `# 📥 Download Manager` → `### 📂 Download Management` ; `# ⬇️ Download Manager` → `### 🎧 Audio Download Manager`
- `# 📅 Calendar` → `### 🗓️ Monthly Calendar Page` · `### 🗓️ Monthly Calendar` · `### 📆 Monthly Calendar`
- `# ⏱️ Prayer Times` → `### 📋 Prayer Times Details` ; `# ⏰ Prayer Times` → `### ⏱️ Prayer Time Details` ; `# 🕌 Prayer Times` → `### 📅 Monthly Calendar` · `### 🕒 Prayer Times Page`
- `# 🏠 Home` → `### 🎛️ Feature Grid / Main Menu`
- `# 📑 Collection` → `### 🔖 Bookmark Page` · `### 📁 Bookmark Tab` · `### 📌 Pin & Note Tabs` ; `# 📁 Collection` → `### 📑 Bookmarks & Pins`
- `# 📅 Daily Ayah` → `### 🗓️ Daily Ayah Page`
- `# 👤 Profile` → `### 📊 Activity Card` · `### 📊 Memorization Progress` · `### ⚙️ Profile Options Menu` · `### ⚙️ Profile Main Screen`
- `# 📑 Side Drawer` → `### 📂 Drawer Navigation Menu` ; `# 🧭 Navigation Drawer` → `### 📂 Drawer Menu`
- `# 🧭 Bottom Navigation` → `### 🔘 Bottom Bar`
- `# 🔔 Notification` → `### 📅 Daily Ayah Deep Link & Redirection` ; `# 🔔 Notifications` → `### 📲 Notification Panel`
- `# 📊 Activity Tracker` → `### 📈 কাজের ডিটেইলস`
- `# 📱 System & Navigation` → `### 🔙 App Exit Interaction`
- `# 🚀 Onboarding` → `### 📱 Onboarding Screens` · `### ⏳ Loading Screen`
- `# ⚙️ Settings` → `### 🛠️ General & Item Settings` · `### 🔤 Font Settings` · `### 🌐 Translation` · `### 🔔 Notification Settings`
- `# 📖 Quran & Content` → `### 🤲 Sadaqah Jariah` · `### 📥 Download Manager` · `### 📅 Daily Ayah` · `### 📚 Tafseer List` · `### 🌐 Translation List` · `### 🔍 Quran Search`
- `# ℹ️ App Info & Support` → `### 🤝 Our Project` · `### 🛡️ Privacy Policy` · `### 🐛 Report a Bug` · `### 📖 About Us & Tafseer`
- অ্যাপ বাংলায় রেখে টেস্ট করা সেশনে heading-ও বাংলায়/দ্বিভাষিক: `# 📖 অনুবাদ (Translation)` → `### 📥 অনুবাদ ডাউনলোড` ; `# 📚 তাফসীর (Tafsir)` → `### 📄 তাফসীর Empty State` ; `# 🤲 কুরআনিক দোয়া` → `### 📄 কুরআনিক দোয়া Empty State` ; `# 📜 শানে নুযূল` → `### 📄 শানে নুযূল Empty State` · `### 📖 শানে নুযূল ডিটেইলস পেজ` ; `# ℹ️ কুরআনের তথ্য` → `### 📄 কুরআনের তথ্য Empty State` ; `# ⬇️ ডাউনলোড ম্যানেজার` → `### 📥 ডাউনলোড লিস্ট` ; `# 📖 টেক্সট মুসহাফ` → `### 📄 মুসহাফ পেজ` ; `# 👤 প্রোফাইল (Profile)` → `### 📊 কাজের ডিটেইলস (Work Details)` · `### 🎯 মুখস্থের প্রগ্রেস (Memorization Progress)` ; `# 🧠 মুখস্থ করুন (Memorization)` → `### 📝 মেমোরাইজেশন প্ল্যানার (Memorization Planner)` · `### 📋 মেমোরাইজেশন লিস্ট (Memorization List)` ; `# 🍔 হোম ও নেভিগেশন ড্রয়ার (Home & Drawer)` → `### 🛠️ প্রধান মেনু (Navigation Drawer)` ; `# 📚 বিষয়ভিত্তিক কুরআন (Subjectwise Quran)` → `### 🔤 আলফাবেট স্ক্রলার (Alphabet Scroller)`

**Al Hadith** (`25/11/26 after 5%`)
- `# 🏠 Home` → `### 🖼️ Banner` · `### 🤲 Sadaqa`
- `# ⚙️ Settings` → `### 🔔 Notification Settings`
- `# 📅 Planner` → `### ⏰ Hadith Reading Planner`
- `# 📁 Collection` → `### 🔄 Backup & Import`
- (নমুনা sibling পেজে: `# 🔍 Search` → `### 🔎 Search Page` ; `# 📖 Hadith` → `### 📄 Hadith Details Page` · `### 📰 Hadith Feed` · `### 📱 Home Widgets` · `### 🗂️ Flashcards` ; `# 🕌 Prayer Times` → `### 🗓️ Salah Tracking Progress` ; `# 🔖 Collection` → `### 📁 Bookmarks` ; `# 🧭 Qibla Compass` → `### 🧭 Qibla Compass Page`)

**Dua & Ruqyah**
- `# 🕌 Prayer Time` → `### 📄 Page: Location Permission Onboarding` ; `# 🤲 Daily Dua` → `### 📄 Page: Daily Dua Screen` (মূল পেজ, ধরন B)
- `# 🚀 Onboarding` → `### 🌐 Language Selection Screen` · `### 🌐 Language Selection`
- `# 🕌 Salah` → `### ⏰ Salah Dashboard` · `### ⏰ Prayer Times Page` ; `# 🕌 Prayer` → `### 🕋 Salah Page`
- `# 🎧 Ruqyah` → `### 🎵 Ruqyah Audio Player`
- `# ⚙️ Settings` → `### 🌐 Language Settings` · `### 🌐 App Language` · `### 🔔 Notification Settings`
- `# 🤲 Dua & Ruqyah` → `### 🎵 Background Audio Player` · `### 🛠️ Quick Tools` · `### ⏰ Time Picker (Memorize & Scheduler)` · `### 🔔 Scheduler Notification` · `### 📑 Dua Options Menu` · `### 🏠 Home Daily Dua` · `### 📖 Dua Details Page` · `### 📖 Dua Chapter & Content Details` · `### 🧭 Navigation & Drawer` · `### 🎧 Audio Section` · `### 📚 Books Section` · `### 🏠 Home Screen` · `### 🎨 UI Consistency & Button Styling` · `### 🏠 Dua & Ruqyah Home` · `### 🎵 Ruqyah Audio Player`
- `# 🤲 Dua` → `### 🎬 Video Details Page`
- `# 📋 Menu & Support` → `### 💬 Feedback Page`

**One Ummah** (ধরন B; section সবসময় `### 📄 Page: …`)
- `# ⚙️ Settings (সেটিংস)` → `General Settings` · `Notification Settings`
- `# 💬 Feedback & About (মতামত এবং অ্যাপ সম্পর্কে)` → `Feedback Page`
- `# 📅 Calendar (ক্যালেন্ডার)` → `Hijri Calendar`
- `# 🏠 Home & Onboarding (হোম এবং নেভিগেশন)` → `Home Screen`
- `# 📖 Quran (কোরআন)` → `Quran Home (Surah / Para List)` · `Quran Detail Page (Surah View)` · `Word Info / Bottom Sheet` · `Word-by-Word Settings (শব্দে শব্দে সেটিংস)`
- `# 📚 Hadith` → `Chapters on Supplication` · `Report Issue` · `Hadith Book List (Bengali Language)`
- `# 📖 Quran` → `Tafsir Detail Page` · `Tafsir & Translation Download Manager` · `Verse Card Options (Bottom Sheet Menu)`
- `# 📖 Tafsir` → `Download Manager` ; `# 🧭 Qibla Compass` → `Compass Screen & Settings Bottom Sheet` ; `# 📱 Home Screen Widget` → `Widget UI & Hijri Sync`

লক্ষণীয়: emoji আর নাম **স্থির নয়** (একই মডিউল `📥`/`⬇️ Download Manager`, `⏱️`/`⏰`/`🕌 Prayer Times`, `📑`/`📁 Collection`)। নিয়ম হলো "মানানসই একটা emoji", কোনো নির্দিষ্ট তালিকা নয়।

### 1.5 ভাষা, দৈর্ঘ্য, fix-এর ভঙ্গি

- **ভাষা:** বাংলা বাক্য, ভেতরে ইংরেজি UI/টেকনিক্যাল শব্দ ইংরেজি হরফেই (Toast, Bottom Sheet, App Bar, Font Size, Empty State, Retry, ripple effect, FAB)। নতুন পেজগুলোতে ইংরেজি শব্দ বেশি আর বিভক্তি হাইফেনে: `Card-টির height`, `Toast-টি show করে`, `download-এর জন্য`। শুধু `Typography bug` পেজ পুরো Banglish (রোমান হরফ)।
- **শিরোনাম (bold ট্যাগ) সবসময় ইংরেজি**, ২–৭ শব্দ, Title Case; `&` আর `/` চলে: `Empty State Icon & Offline Message`, `Offline Tafseer Empty State / Redirection`। font-size পেজে উপসর্গ দিয়ে: `Typography / Font Size - Onboarding Screen 1`।
- **অ্যাপের দেখানো লেখা** হুবহু উদ্ধৃতিতে, অ্যাপ যে ভাষায় ছিল সেই ভাষায়: `"Failed to load tafseer"`, `"ইন্টারনেট সংযোগ নেই"`, `"Keine Dua verfügbar"`, `"Auswendiglernen"`। `19/11/26 - 22/11/26`-এর Video 3-এ UI শব্দ inline code-এ: `` `অনুবাদ` ``, `` `চলতি মাস` ``, `` `ঠিক আছে` ``। অনেক জায়গায় single quote-ও: `'See details'`, `'Sync With Google'`।
- **নির্দিষ্ট উদাহরণ দেয়:** "১৭ সফর … ১৫ সফর", "2:45 PM", "17pt সিলেক্ট থাকা সত্ত্বেও", "`খ`তে থাকলে Scroller-এ `ক` highlight", "'Pin'-এর জায়গায় শুধু 'ن'", "১১৪টি সুরা"।
- **দৈর্ঘ্য:** ১–৩ বাক্য। typography বাগ এক বাক্য (~১০০–১৮০ অক্ষর); logic/offline বাগ ২–৩ বাক্য (~২৫০–৪৫০ অক্ষর); সবচেয়ে লম্বাগুলো (QM-046, QM-047, QM-062, DR-010, OU-008) ~৫০০+।
- **বাক্যের ক্রম:** শর্ত আগে ("অফলাইন মোডে…", "German language select kora thakle…", "ছোট স্ক্রিনের ডিভাইসে…", "অ্যাপ পুরোপুরি ক্লোজ বা টার্মিনেট থাকা অবস্থায়…", "নতুন আপডেটে…") → কী করা হলো → হুবহু কী দেখা গেল → দরকার হলে কেন এটা সমস্যা ("যা অ্যাপের সামগ্রিক UI-এর সাথে বেমানান", "পূর্বের ভার্সনে এটি Hide হওয়ার ফাংশনালিটি ছিল", "সার্চ সিস্টেম যেহেতু এপিআই নির্ভর")।
- **fix-এর ভঙ্গি** (১৯৫-এর ১৯০টায় fix আছে):
  - আদেশ: "…করতে হবে", "…ফিক্স করতে হবে", "…রিমুভ করতে হবে", "…নিশ্চিত করতে হবে" (সবচেয়ে বেশি)।
  - প্রস্তাব: "…রাখা যেতে পারে", "…করা যেতে পারে", "…দিলে দেখতে ভালো লাগবে", "…করলে বেটার হয়"।
  - বিকল্প দুইটা: "A করুন, অথবা B" (DR-001, QM-009, QM-069)।
  - যাচাই চাওয়া (বাগ নিশ্চিত নয়): "এই behavior-টি ঠিক আছে কিনা verify করতে হবে এবং ঠিক না থাকলে এটি change করতে হবে" (QM-047); "ইচ্ছাকৃত কোনো ফিচার নাকি বাগ তা ভেরিফাই করতে হবে" (DR-011)।
  - fix ইউজারের চোখে আচরণ; ধরন B-তে কখনো কোড-ইঙ্গিত থাকে ("SliverAppBar behavior", "Cached Image বা SVG Loader", "Debounce", "State Management")।
  - font-size পেজে fix-এর ভেতরে **কোনটা ঠিক আছে** তাও লেখা: "Subtitle ঠিক আছে", "Button text ঠিক আছে", "Alphabet header 'A' ঠিক আছে"।
- **"স্পিকারের মতে"** শব্দবন্ধ (DR-001, OU-001, sibling পেজ): লাইনগুলো টেস্টারের কথা-বলা screen recording থেকে লেখা; তাই শেষে ভিডিওর সময় থাকে।

### 1.6 অন্য চিহ্ন ও status

| চিহ্ন | অর্থ | কোথায় |
|---|---|---|
| `- [x]` / `checked="true"` | fix হয়েছে | সব পেজ |
| to-do-র রঙ `purple` | টিক দেওয়া অনেক বাগ purple রঙে (developer/reviewer-এর চিহ্ন; অর্থ লেখা নেই) | QM `09/11`, `19/11`, `25/11`, AH, DR `5/11` (DR-এ টিক-ছাড়া ২টাও purple) |
| to-do-র রঙ `red_bg`, `blue` | অর্থ লেখা নেই | One Ummah `Video 3` (৪টা red_bg, ২টা blue) |
| পুরো লাইন ~~strikethrough~~, টিক ছাড়া | বাদ দেওয়া হয়েছে (এখন করা হবে না) | QM-031, QM-032, QM-033 |
| timestamp-এর পরে ` - <মন্তব্য>` | developer-এর উত্তর | DR-011 "ফিচারটা নতুন আনা হয়েছে, এর জন্য এটা বাই ডিফল্ট অন রাখা হয়েছে।" · DR-012 "এটা রিকমেন্ডেশন ছিল।" · DR-013 "এটা মূলত অ্যান্ড্রয়েড নেটিভ থেকে হ্যান্ডেল করা হয়।" · DR-014 "যেটা আছে এটাই ঠিক। মূলত ব্যাক করতেছি।" · QM-071 "eta thak" |
| inline comment (ছবি সহ) | fix-এর প্রমাণ স্ক্রিনশট | OU `27 july`-এর টিক দেওয়া ৩টা বাগ |
| অসম্পূর্ণ/খালি লাইন | খালি `- [ ]`; শুধু "বৃহস্পতি লাইন ব্রেক" (OU-007, কোনো ট্যাগ/path নেই) | QM `09/11` Video 2; OU `Video 3` |
| severity | **বাগ লাইনে কখনো নেই।** 🔴🟠🟡🟢 শুধু checklist পেজে (TIER 1–3, P0–P3, Critical/High/Low) | checklist পেজ |
| platform | ধরন B-তে ট্যাগের ভেতরে (`Both Devices` ১৮, `Mobile App` ৬, `Android` ২, `Android / Both Devices` ২); ধরন A-তে নেই, শুধু দরকারে `[**iOS Problem**]` | — |

`report-format.md`-এর সাথে পার্থক্য যা মাথায় রাখার মতো: (ক) ধরন B (platform-উপসর্গ + `📄 Page:` + `([Fix: …])`) One Ummah-তে এখনো আসল রূপ; (খ) platform ট্যাগ বসে fix-এর পরে; (গ) heading বাংলা/দ্বিভাষিক হতে পারে যখন অ্যাপ বাংলায় টেস্ট হয়; (ঘ) fix-এ "কোনটা ঠিক আছে" লেখা একটা চালু অভ্যাস; (ঙ) নিশ্চিত না হলে fix-এর জায়গায় "verify করতে হবে" লেখা হয়।

---

## 2. কভারেজ diff (`bugs.json` বনাম এখনকার Notion)

### 2.1 গণনা

| পেজ | Notion-এ এখন | bugs.json | টিক (Notion) | fixed (json) |
|---|---|---|---|---|
| AH `25/11/26 after 5%` | 5 | 5 | 5 | 5 |
| QM `Typography bug` | 2 | 2 | 2 | 2 |
| QM `full big test 29/10/26` | 4 | 4 | 0 | 0 |
| QM `3/10/26` | 5 | 5 | 0 | 0 |
| QM `09/11/26 - 12/11/26` | 35 (৩টা strikethrough) | 35 | 32 | 32 (+3 dropped) |
| QM `19/11/26 - 22/11/26` | 25 | 25 | 23 | 23 |
| QM `25/11/26 - font size bug` | 54 | 54 | 54 | 54 |
| DR মূল পেজ | 2 | 2 | 0 | 0 |
| DR `Bug 7/9/26` | 4 | 4 | 0 | 0 |
| DR `bug list 28/09/26` | 13 | 13 | 13 | 13 |
| DR `29/09/26` | 6 | 6 | 0 | 0 |
| DR `5/11/26 -8/11/26` | 13 | 13 | 9 | 9 |
| OU `Video 3` | 16 | 16 | 16 | 16 |
| OU `27 july` | 6 | 6 | 3 | 3 |
| OU `30 july` | 5 | 5 | 2 | 2 |
| **মোট** | **195** | **195** | **159** | **159** |

- **নতুন বাগ: 0। বাদ পড়া বাগ: 0। status বদল: 0।**
- কারণ: বাগ-পেজগুলোর শেষ edit সবই 2026-11-26 09:18 UTC বা তার আগে, অর্থাৎ extraction-এর আগে। তুলনা করা হয়েছে পেজ ধরে লাইন গুনে ও checkbox মিলিয়ে; শব্দে-শব্দে diff চালানো হয়নি।

### 2.2 একমাত্র পরিবর্তন: Quran Majeed-এর `BUG TEST` Trash-এ

- `🐞 BUG TEST` পেজ, তার inline database, আর ৬টা সেশন-পেজ সবগুলোতে এখন `deleted` চিহ্ন। মূল পেজ fetch করলে "This page is blank and has no content"। মূল পেজের last edit: **2026-12-01 03:06 UTC**।
- child পেজগুলো এখনো id দিয়ে পড়া যায় (কনটেন্ট অপরিবর্তিত), কিন্তু Notion Trash স্থায়ী নয়। **Quran Majeed-এর ১২৫টা বাগের একমাত্র টেকসই কপি এখন `data/bugs.json`** (আর `data/parts/qm.json`)।
- `QURAN MAJEED (1)` database-এ একই স্তরে একটা নামহীন খালি পেজ আছে (2026-11-25); নতুন কোনো BUG TEST পেজ তৈরি হয়নি। ইউজারকে জিজ্ঞেস করার মতো: এটা ইচ্ছাকৃত মুছে ফেলা, নাকি ভুল?

### 2.3 Notion-এ আছে, `bugs.json`-এ নেই (বাগ নয়, কিন্তু টেস্টিং জ্ঞান)

| পেজ | কী | আকার |
|---|---|---|
| DR › `✅ CHECK LIST` | ইংরেজি regression checklist, ৩৩+ সেকশন, 🔴/🟡/🟢 | ১৩৬৪ আইটেম (১৩৫৫ টিক; টিক-ছাড়া ৯টা: Tajweed color ১, Hindi ৪, Urdu ৪) |
| OU › `💯 Critical Check list` | TIER 1 (Release Blocker) / TIER 2 (নতুন feature) / TIER 3 (Regression) | ~৭০ আইটেম, সব খালি |
| OU › `✅ Check List` | ১৯ সেকশন × Critical/High/Low release checklist | ~২৩০ আইটেম |
| OU › `✅ Audit check list` | মডিউল ধরে code/UX audit-এর ফল (Memory, CPU, FPS, UI/UX, Functional Bugs, Reliability, Cache, Architecture, ASO) | ~৪৫০ আইটেম, অনেকগুলো আসল বাগ |
| OU › `🧪 Function Test` | একটা release-এর change তালিকা + P0–P3 টেস্ট টেবিল | ২৩ টেস্ট |
| OU › `27 july` | ৩টা inline comment, প্রতিটায় ১টা ছবি | — |

`Audit check list`-এর "Functional Bugs" আর "UI/UX" অংশে এমন অনেক লাইন আছে যা আসল বাগ-রিপোর্টের সমান (যেমন "Search result-এর 'কপি অনুবাদ' button কাজ করে না", "Repeat Days selection save হলেও alarm scheduling-এ ব্যবহার হয় না; alarm প্রতিদিন বাজে")। এগুলো Notion to-do, কিন্তু বাগ-লাইনের ফরম্যাটে নয়, path/timestamp নেই। বাগ হিসেবে extract করা হবে কিনা সেটা সিদ্ধান্তের বিষয়; §3-এ এগুলো কৌশলের প্রমাণ হিসেবে ব্যবহার করেছি।

### 2.4 এই ৪টা URL-এর বাইরে, কিন্তু একই জায়গায়: Al Hadith-এর বাকি বাগ-পেজ

`25/11/26 after 5%` পেজটা যে database-এ (Al Hadith › `BUG LIST`), সেখানে মোট ২১টা row। bugs.json-এ শুধু ১টা (৫টা বাগ)। বাকি ২০টা:

`CRITICAL CHECK LIST` · `FULL CHECK LIST` · `Check list 23/11/26` · `V6 to V7 Check List` · `V4 - V7 Ui check list` · `Bug test 25/8/26` · `Redesign ` · `Bug test 04/10/26 - 05/10/26` · `Bug test 06/10/26` · `Sufi vai` · `Saif-Sufi bugs (merged)` · `12 OCT` · `12/10/2026 -farhan` · `12/10/26 - before rels ` · `14/10/26 - post release 5%` · `25/10/26 - ios bug test ` · `01/11/26` · `12/11/26` · `16/11/26 - tab bug` · `23/11/26`

নমুনা `25/10/26 - ios bug test`: ১০টা বাগ, সব টিক-ছাড়া, ধরন A, `[**iOS Problem**]` ২ বার; বিষয়: chip/placeholder vertical alignment (iOS), toggle-এ flash বনাম slide animation (২টা), আরবি font-এ বাড়তি দাগ, Qibla loading-এ আটকে থাকা, home widget (৩টা), Flashcards-এ redirect option নেই। এগুলোর কোনোটাই bugs.json-এ নেই। Al Hadith প্রোফাইল (`apps/al-hadith.md`) এখন মাত্র ৫টা বাগের ওপর দাঁড়িয়ে; এই ২০টা পেজ পড়লে সেটা সবচেয়ে বেশি লাভবান হবে।

---

## 3. যে টেস্টিং জ্ঞান আমরা কম ব্যবহার করছি

প্রশ্ন ছিল: টেস্টার **কী করে** বাগটা পেয়েছিল? নিচের প্রতিটা আইটেম T1–T20 আর `taxonomy_rules.json`-এর check-এর সাথে মিলিয়ে দেখা; যেগুলো সেখানে নেই বা শুধু এক লাইনের check হিসেবে আছে (কৌশল হিসেবে নয়) সেগুলোই রাখা হয়েছে। প্রমাণ দুই রকম: **[বাগ]** = bugs.json-এর id; **[চেকলিস্ট]** = §2.3-এর পেজের হুবহু লাইন (bugs.json-এ নেই)।

### 3.1 বাগের লেখা থেকে (id সহ) — নতুন কৌশল হিসেবে যোগ করার মতো

**N1. মেসেজ কি সত্যি বলছে? (ভুল-কারণ / আগাম / মিথ্যা মেসেজ)**
- কী: স্ক্রিন যা বলছে তা আসল অবস্থার সাথে মেলে কিনা। এখন শুধু offline ক্যাটাগরির ভেতরে আছে; আসলে এটা সব ক্যাটাগরিতে ছড়ানো একটা প্যাটার্ন।
- চেক: প্রতিটা Toast/banner/dialog/empty state-এর বাক্য পড়ে জিজ্ঞেস করুন: (১) যে কারণ বলছে সেটাই কি আসল কারণ? (২) যে কাজ করতে বলছে তা করলে কি সমস্যা মেটে? (৩) "সফল" বলার আগে কাজটা কি সত্যিই হয়েছে? পরীক্ষা: মেসেজ যা বলে ঠিক তাই করে দেখুন (Download চাপুন, Settings চাপুন, share বাতিল করুন)।
- প্রমাণ [বাগ]: QM-026 (অফলাইনে শুধু "Download Database" বলে, অথচ সার্চ API-নির্ভর), QM-049/050/051/053 (অফলাইনে "ডাটাবেস নেই", download চাপলে "ইন্টারনেট সংযোগ নেই"), AH-004 (permission দেওয়া থাকা সত্ত্বেও "reminders are unavailable" banner, Settings বাটন কিছু খোলে না), DR-024 (share sheet খোলার আগেই "সফলভাবে শেয়ার হয়েছে"), QM-003 (কারণ ছাড়া "Failed to load tafseer")।
- প্রমাণ [চেকলিস্ট]: "note delete ব্যর্থ হলেও “Note deleted” success message দেখায়" · "no-internet ও server failure একই message দেখায়" · "Collection page loading চলাকালে “কোনো bookmark নেই” দেখায়" · "technical exception সরাসরি user-কে দেখানো হয়"।

**N2. বেরিয়ে আবার ঢোকা (state কি সাথে সাথে বদলায়, নাকি re-entry-তে?)**
- কী: কোনো কাজের ফল যদি তখনই না দেখা যায়, টেস্টার তিন ধাপে ফিরে এসে দেখেছে: অন্য পেজে গিয়ে ফেরা → অ্যাপ minimize করে ফেরা → অ্যাপ kill করে খোলা। কোন ধাপে ঠিক হয় সেটাই বাগের বর্ণনা। T19-এ শুধু banner-X আছে; এই তিন-ধাপের সিঁড়ি কোথাও নেই।
- চেক: কাজ করুন (X চাপা, network ফেরানো, setting বদল, download চাপা) → ৩ সেকেন্ড দেখুন → না বদলালে (ক) অন্য tab/পেজে গিয়ে ফিরুন, (খ) home চেপে ফিরুন, (গ) recent থেকে kill করে খুলুন। প্রতিটার পর অবস্থা লিখুন।
- প্রমাণ [বাগ]: QM-027 ("অন্য পেজে গিয়ে আবার এই পেজে ফিরে আসলে তখন নোটিসটি অদৃশ্য হয়ে যায়"), DR-038 ("অন্য পেজে গিয়ে আবার ব্যাক করে আসলে তখন প্লে হয়"), QM-047 (minimize করলে queue চলে, terminate করলে হারায়), DR-002 (Force Close করে খোলার পরও একই), DR-011 (অ্যাপ নতুন করে খোলার পরও default ON), QM-010।

**N3. একই পেজে একাধিক পথে ঢোকা**
- কী: একই স্ক্রিন/feature-এ যত প্রবেশপথ আছে সবগুলো দিয়ে ঢুকে মেলানো। Notion-এর path-এ এটা `/` দিয়ে লেখা হয়।
- চেক: গন্তব্য স্ক্রিনের সব entry লিখুন (home grid, drawer, bottom nav, notification tap, reading page-এর Quick Tools, Settings, search result, widget)। প্রতিটা দিয়ে ঢুকে মিলান: নাম এক কিনা, কনটেন্ট লোড হয় কিনা, একই setting দুই জায়গা থেকে বদলালে একই ফল কিনা, back কোথায় ফেরে।
- প্রমাণ [বাগ]: DR-002 (`Push Notification (Tap) -> Daily Dua Page / Home -> Sidebar Menu -> Daily Dua`), QM-018 (grid-এ "Salah", drawer-এ "Prayer Times"; duplicate item), QM-079 বনাম QM-104 (Font Settings একবার Drawer -> Settings থেকে, একবার Reading Page -> Quick Tools থেকে), QM-042 (notification দিয়ে ঢুকলে আগে home দেখায়), QM-016/QM-026 (`Home -> Search` আর `Home -> Quran Search`)।
- প্রমাণ [চেকলিস্ট]: "Home card, Bottom navigation ও All Features—সব entry থেকে Quran খোলে" · "Drawer ও Settings থেকে access করা যাবে"।

**N4. setting চালু রেখে অন্য feature (setting × feature)**
- কী: একটা toggle/পছন্দ বদলে তারপর **অন্য** feature চালানো। T14 শুধু default দেখে, T18 শুধু একটা জোড়া (WBW + copy)।
- চেক: reading/detail পেজের প্রতিটা toggle (Word by Word, translation বদল, tafseer বদল, view mode list↔slide, reciter, font) একটা করে চালু করে এই কাজগুলো আবার করুন: শব্দে ট্যাপ, long-press select, copy, share, audio play, scroll, অফলাইনে যাওয়া। আর উল্টোটা: feature চালু অবস্থায় setting বদল।
- প্রমাণ [বাগ]: DR-023 (WBW ON + long-press copy), OU-013 (WBW toggle একবার না করলে শব্দে ট্যাপ dead), OU-016 (WBW ভাষা Urdu করলে নষ্ট/বাংলা কনটেন্ট), QM-022 (অফলাইনে **নতুন** translation সিলেক্ট), QM-025 (অফলাইনে WBW ON বা tafseer-এ switch), QM-032/033 (অফলাইনে ডাউনলোড-করা ক্বারী সিলেক্ট করে play), QM-035 (দুইটা expand control একে অপরকে প্রভাবিত করে)।
- প্রমাণ [চেকলিস্ট]: "play চলাকালে reciter বদলালে কোনো পরিবর্তন বা feedback হয় না" · "audio settings sheet খুললে selected range মুছে যায়" · "“App recommended” toggle manual method change-এর পরও on থাকে" · "View mode switch করলে scroll position sync হয় কিনা"।

**N5. সংখ্যা বাড়ানো: ০ / ১ / অনেক**
- কী: item-এর **সংখ্যা** বদলে দেখা। T9 লম্বা টেক্সট আর বড় অঙ্ক দেখে, সংখ্যা নয়।
- চেক: যে feature-এ ইউজার জিনিস বানায় (plan, folder, bookmark, pin, schedule, download) সেখানে ০টা, ঠিক ১টা, আর ১৫–২০টা বানিয়ে প্রতিবার: entry button কোথায় নেয়, bottom sheet কত বড় হয়, list scroll হয় কিনা, multi-select করলে নিচের action bar কেমন। অনেক বানানোর শর্টকাট না থাকলে সেটাও রিপোর্ট।
- প্রমাণ [বাগ]: QM-058 ("১টি প্ল্যান থাকলে … সরাসরি প্ল্যানের ভেতরে ঢুকে যায়, কিন্তু একাধিক প্ল্যান থাকলে … Bottom Sheet ওপেন হয়। প্ল্যানের সংখ্যা অনেক বেশি হলে এই Bottom Sheet-টি অনেক বড় হয়ে যায়"), QM-061 (Developer Options নেই, তাই "একসাথে অনেক ফোল্ডার তৈরি করা" যায় না), QM-014 (multiple item select করার পর FAB), QM-015 (Select All), QM-031 (১১৪টি সুরা), DR-020 (লম্বা language list)।
- প্রমাণ [চেকলিস্ট]: "Sync with large data set (100+ bookmarks)" · "একই নামে দুই folder থাকলে import crash করে" · "Bookmark a dua that was already bookmarked (idempotent)"।

**N6. পাশের অ্যাপকে মানদণ্ড ধরা (cross-app oracle)**
- কী: টিমের অন্য অ্যাপে (Quran Majeed, Al Hadith, Dua & Ruqyah, One Ummah) একই component কীভাবে আছে তার সাথে মেলানো। T15 একই অ্যাপের ভেতরে, T16 আগের রিলিজের সাথে; অ্যাপ-থেকে-অ্যাপ তুলনা নেই।
- চেক: alphabet scroller, download manager/UI, localization pattern, Developer Options, App Bar action-এর অবস্থান, time picker: এগুলো পেলে অন্য IRD অ্যাপে একই জিনিস খুলে পাশাপাশি দেখুন; fix-এ সেই অ্যাপের নাম লিখুন ("দোয়া অ্যাপের … মতো")।
- প্রমাণ [বাগ]: QM-063 ("দোয়া অ্যাপের Alphabet Scroller-এর মতো … Floating Highlight / Bubble Style"), DR-028 ("হাদিস অ্যাপের মতো App Bar-এর Search আইকনের পাশে"), OU-021 ("আমাদের মূল কোরআন অ্যাপের … স্ট্যান্ডার্ড লোকালিজেশন ও ডাউনলোড ইন্টারফেস ডিজাইন প্যাটার্ন"), QM-061 ("অন্যান্য অ্যাপের মতো … Developer Options"), OU-022 ("বাংলার জন্য যেভাবে 'কালপুরুষ' ফন্ট ডিফল্ট করা হয়েছিল")।

**N7. component-এর ভেতর উপাদান ধরে ধরে দেখা + গৌণ লক্ষণ**
- কী: font/size রিগ্রেশনে টেস্টার একটা component-এর প্রতিটা উপাদান আলাদা করে বিচার করেছে আর **কোনটা ঠিক আছে তাও লিখেছে**; সাথে আকার বদলের পরোক্ষ লক্ষণ খুঁজেছে। T6 স্ক্রিন-ক্রম দেয়, কিন্তু উপাদান-তালিকা আর গৌণ লক্ষণ দেয় না।
- চেক: প্রতিটা card/sheet/list row-তে আলাদা করে দেখুন: Title · Subtitle · বাম পাশের Number/badge · Placeholder · Button text · Icon (back, download) · Section header · Dropdown value · Radio label। প্রতিটার পাশে "ছোট / ঠিক"। তারপর গৌণ লক্ষণ: (ক) আগে যে শব্দ পরের লাইনে নামত এখন প্রথম লাইনে থেকে যাচ্ছে কিনা, (খ) ডান পাশে বাড়তি ফাঁকা জায়গা, (গ) title প্রায় subtitle-এর সমান, (ঘ) item-এর মাঝের gap চাপা, (ঙ) English ভাষায় আরও ছোট কিনা। পার্থক্য আন্দাজ করে লিখুন ("১ বা ২ পিক্সেল")।
- প্রমাণ [বাগ]: QM-073 ("পূর্বের "Reminder" শব্দটি নিচে না নেমে প্রথম লাইনেই … থেকে যাচ্ছে"), QM-076 ("তবে Version টেক্সটের সাইজ ঠিক আছে"), QM-085 ("ডানপাশে অতিরিক্ত ফাঁকা স্পেস"), QM-086 (title ছোট, subtitle তুলনায় বড়), QM-092 (title প্রায় subtitle-এর সমান; description প্রথম লাইনে উঠে আসছে), QM-083 (gap কনজেস্টেড), QM-079/QM-104 (17 সিলেক্ট অথচ ছোট; Arabic ঠিক), QM-098 ("Button text ঠিক আছে"), QM-070 (English-এ আরও ছোট), QM-091/QM-100 (icon-ও ছোট), QM-121…QM-125।

**N8. অ্যাপের বাইরের surface ঘুরে দেখা**
- কী: বাগ শুধু অ্যাপের ভেতরে নয়; টেস্টার OS-এর জায়গাগুলোও দেখেছে। T12/T13/T17-এ টুকরো টুকরো আছে; একসাথে একটা sweep নেই।
- চেক: (১) status bar icon, (২) notification tray-তে icon-এর রঙ/আকৃতি/ভাষা, (৩) lock screen media player (icon, stop বাটনের আকৃতি, "This phone" লেবেল), (৪) home screen widget (ডিজাইন পুরোনো কিনা, অ্যাপের মান sync হয় কিনা), (৫) system share sheet, (৬) অ্যাপের "Settings" বাটন থেকে OS settings খোলে কিনা, (৭) system time picker (ripple, keyboard input switcher, font), (৮) YouTube player-এর নিজস্ব control (subtitle)।
- প্রমাণ [বাগ]: DR-010, DR-013, DR-009, DR-012, OU-004, DR-018, DR-024, AH-004, OU-026, OU-027, QM-066, QM-067।
- প্রমাণ [চেকলিস্ট]: "audio notification-এ cover image নেই" · "notification/lock-screen text ইংরেজিতে এবং “Surah $id” number দেখায়" · sibling AH পেজে widget নিয়ে ৩টা বাগ।

**N9. ডিভাইসের system setting বদলে দেখা**
- কী: ফোনের নিজের setting বদলে অ্যাপ খোলা। bugs.json-এ প্রমাণ একটা (১২/২৪ ঘণ্টা), কিন্তু তিনটা checklist-ই এটাকে বারবার চেয়েছে; playbook-এ কৌশল হিসেবে নেই।
- চেক: (ক) ঘড়ি 12h ↔ 24h, (খ) system font scale বড় (200%) ও display size ছোট/বড়, (গ) Dark mode, (ঘ) ডিভাইসের ভাষা অ্যাপের ভাষা থেকে আলাদা, (ঙ) timezone বদল, (চ) তারিখ/সময় হাতে বদল ও মধ্যরাত পার। প্রতিটার পর Prayer Times, Calendar, Home banner, notification time, reading page দেখুন।
- প্রমাণ [বাগ]: QM-069 ("user-এর device-এর clock ২৪-ঘণ্টা format-এ থাকলে ২৪-ঘণ্টা এবং ১২-ঘণ্টা format-এ থাকলে ১২-ঘণ্টা")।
- প্রমাণ [চেকলিস্ট]: "Device time, date বা timezone বদলে App খুললে সঠিকভাবে কাজ করে" · "Large font-এ critical button ও dialog ব্যবহার করা যায়" · "system font scaling app-এ কাজ করে না" · "Device font scale at 200%" · "Device locale different from app language setting" · "Tajweed color শুধু light theme-এর জন্য ঠিক; dark theme-এ কিছু color অদৃশ্য হয়" · "event ও Ramadan color hard-coded; dark mode-এ contrast কম" · Function Test P2 #13 "Dark mode overall"।

**N10. permission-এর সব অবস্থা (শুধু notification নয়, location-ও)**
- কী: T13 notification permission-এর allow/deny দেখে। Location permission-এর পুরো প্রবাহ (যেখানে Dua-তে ৬টা বাগ) কৌশল হিসেবে নেই।
- চেক: fresh install → Prayer/Salah/Qibla/Calendar খুলুন → permission gate-এ toggle আর Continue আলাদা করে চাপুন → Allow (while-in-use) / Deny একবার / Deny চিরতরে ("Don't ask again") / OS settings থেকে ফিরে আসা / GPS বন্ধ / ব্যবহারের মাঝে permission কেড়ে নেওয়া। প্রতিটায়: কী দেখায়, allow-এর পরের loading skeleton আসল layout-এর মতো কিনা, button-এর style অন্য পেজের সাথে মেলে কিনা, location chip কী লেখে।
- প্রমাণ [বাগ]: DR-001 (toggle আর Continue দুটোই পরের স্ক্রিনে নেয়), DR-015 (location enable-এর পর skeleton বেমানান), DR-036 (Calendar বনাম Namaz পেজে permission button আলাদা), DR-004 (location chip), AH-004।
- প্রমাণ [চেকলিস্ট]: "Notification ও Location permission Allow, Deny এবং permanently Deny—সব অবস্থায় flow আটকে যায় না" · "Deny forever provides a route to app settings where implemented" · "Returning from OS settings refreshes permission state" · "Permission revoked mid-use handled gracefully" · "GPS বন্ধ বা Compass sensor না থাকলে crash না করে useful fallback দেখায়"।

**N11. animation / transition-এর ধরন মেলানো**
- কী: একই ধরনের নড়াচড়া সব জায়গায় একই animation কিনা। এখন একটা check আছে (QM-057), কৌশল নেই; নমুনা sibling পেজে আরও দুইবার এসেছে, তাই এটা পুনরাবৃত্ত প্যাটার্ন।
- চেক: পেজ খোলা, tab/segment toggle (Week/Month, Arabic/Word by word, Surah/Juz), expand/collapse: স্ক্রিন রেকর্ড করে দেখুন slide নাকি flash/fade; অ্যাপের বাকি জায়গার সাথে মেলান। সাথে tab বদলের সময় label কাঁপে কিনা, loader-এর ওপর ripple আছে কিনা।
- প্রমাণ [বাগ]: QM-057 (Flash বনাম Sliding), OU-010 (tab jitter), AH-001 (banner animation-এ দেরি), OU-011 (header লাফ), QM-038, DR-031।
- প্রমাণ (bugs.json-এর বাইরে, AH sibling): "[Arabic / Word by Word Toggle Animation] … smooth sliding animation না হয়ে একটি flash টাইপের অ্যানিমেশন হচ্ছে" · "[Week / Month Toggle Animation] … স্লাইডিং অ্যানিমেশন না হয়ে ফ্ল্যাশ করে পরিবর্তন হচ্ছে"।

**N12. developer যা ফিরিয়ে দিয়েছে (false-positive এড়ানো)**
- কী: কোন ধরনের রিপোর্ট টিম "বাগ নয়" বলেছে বা বাদ দিয়েছে। `bug-taxonomy.md`-তে dropped তিনটা আছে, কিন্তু "রিপোর্ট করার আগে এটা ভাবুন" নিয়ম হিসেবে কোথাও নেই।
- চেক / নিয়ম: নিচের ধরনগুলো পেলে নিশ্চিত বাগ হিসেবে নয়, "verify করতে হবে" ভঙ্গিতে লিখুন বা নিশ্চয়তা কমান: (১) নতুন feature ডিফল্টে ON (ইচ্ছাকৃত হতে পারে), (২) OS যা নিয়ন্ত্রণ করে (notification tray-র icon রঙ), (৩) icon-এর দিক/অর্থ নিয়ে মতভেদ, (৪) system component-এর স্বাভাবিক অংশ সরানোর প্রস্তাব, (৫) বড় নতুন ক্ষমতা চাওয়া (background download, offline fallback), (৬) ছোট টেক্সট সরানোর প্রস্তাব।
- প্রমাণ [বাগ]: DR-011 (by design), DR-012 ("রিকমেন্ডেশন ছিল"), DR-013 ("অ্যান্ড্রয়েড নেটিভ থেকে হ্যান্ডেল"), DR-014 ("যেটা আছে এটাই ঠিক"), QM-071 ("eta thak"), QM-031/032/033 (strikethrough)। লক্ষ্য করুন `bug list 28/09/26`-এর Video 1-এর ৮টার মধ্যে ৪টায় developer আপত্তি করেছে।

### 3.2 checklist পেজ থেকে — playbook-এ একেবারে নেই এমন এলাকা

এগুলোর প্রমাণ bugs.json-এ নেই বা প্রায় নেই; প্রমাণ হলো টিমের নিজের লেখা checklist-এর হুবহু লাইন।

**C1. তারিখ / মধ্যরাত / timezone (টিম নিজেই "User reported — Critical" বলেছে)**
- চেক: ডিভাইসের Gregorian তারিখ বনাম অ্যাপের Home banner, Calendar, Prayer পেজ: একদিন আগে/পরে কিনা। অ্যাপ খোলা রেখে মধ্যরাত পার করুন: তারিখ, "আজ" highlight, next prayer নিজে বদলায় কিনা। timezone বদলে খুলুন। অন্য শহর বেছে alarm-এর সময় মিলান। DST On/Off করে সময় ১ ঘণ্টা সরে কিনা।
- প্রমাণ: OU Critical "📅 Date Bug (User reported — Critical)": "Device-এর Gregorian date App, Calendar ও Home banner-এ একই থাকে—একদিন এগিয়ে বা পিছিয়ে যায় না" · "Midnight পার হলে App-এর date ও day নিজে থেকে update হয়" · Audit: "displayed prayer time selected city timezone-এ, কিন্তু alarm phone timezone-এ schedule হয়" · "DST “On” করলে timezone system-এর ওপর আরও ১ ঘণ্টা যোগ হয়" · "screen রাত ১২টা পার করলেও “আজ” highlight update হয় না" · "past/future date-এ banner আজকের “current prayer” দেখায়" · "Hijri month length আনুমানিক alternating ৩০/২৯ rule-এ হিসাব হয়"।

**C2. notification-এর স্থায়িত্ব (T13-এর বাইরের অংশ)**
- চেক: (ক) ফোন restart করে পরের notification আসে কিনা, (খ) battery optimization চালু রেখে, (গ) **release build-এ** (debug-এ চললেও), (ঘ) অ্যাপ কয়েকদিন না খুলে, (ঙ) অ্যাপ বারবার restart করে duplicate আসে কিনা, (চ) recurring reminder পরের দিনও আসে কিনা, (ছ) setting OFF করলে থামে কিনা, plan খালি করলে থামে কিনা, (জ) Repeat Days বেছে শুধু সেই দিনে আসে কিনা, (ঝ) notification-এর Dismiss/Snooze action।
- প্রমাণ: Function Test P0: "Phone restart করার পর notification আসে কিনা (BootReceiver)" · "`--release` build এ notifications কাজ করে কিনা (ProGuard issue ছিলো!)" · "Battery optimization on থাকলেও alarm আসে কিনা" · Audit: "Schedule reminder একবারই বাজে; recurring/daily reminder পরের দিন চলে না" · "app ১৪ দিন না খুললে Daily Ayah notification বন্ধ হয়ে যায়" · "Repeat Days selection save হলেও alarm scheduling-এ ব্যবহার হয় না; alarm প্রতিদিন বাজে" · "Plan খালি করলেও reminder বাজতে থাকে" · "Memorization reminder date-এ ৭ দিন বেশি যোগ হয়" · DR: "Scheduled notifications do not duplicate after repeated app restarts"। (bugs.json-এ কাছাকাছি: AH-003।)

**C3. upgrade (পুরোনো version → নতুন)**
- চেক: আগের release ইনস্টল করে ডেটা বানান (bookmark, note, pin, memorization plan, reminder, last read, prayer settings, location, ভাষা, theme, login) → নতুন build ওপরে ইনস্টল → সবগুলো আছে কিনা, onboarding আবার আসে কিনা, crash হয় কিনা। একাধিক version টপকে আপডেটও।
- প্রমাণ: OU Critical: "পুরোনো version থেকে upgrade করলে Prayer settings, Location, Tracker ও Announcement state ঠিক থাকে" · DR §33 "Update preserves all bookmarks / memorization progress / scheduled reminders / last read position" · "Update from very old version (skipping multiple versions)"। Al Hadith-এ এ নিয়ে আলাদা পেজই আছে (`V6 to V7 Check List`, `V4 - V7 Ui check list`; পড়া হয়নি)।

**C4. Login / Sync merge (টিমের হুবহু recipe আছে)**
- চেক (OU `Check List` §15 থেকে হুবহু): "1. লগ-ইন অবস্থায় একটি ফোল্ডার (যেমন: "My Hadith") তৈরি করে তাতে একটি ডেটা (যেমন: হাদিস ১) সেভ করা এবং সিঙ্ক হতে দেওয়া। 2. অ্যাপ ক্লিয়ার ডেটা (Clear Data) বা আনইনস্টল করে রিইনস্টল করা। 3. অ্যাপ লগ-আউট (অফলাইন) অবস্থায় ওপেন হলে, **একই নামের** ফোল্ডার তৈরি করে তাতে **ভিন্ন একটি ডেটা** (যেমন: হাদিস ৫) সেভ করা। 4. এবার আগের অ্যাকাউন্টে পুনরায় লগ-ইন করা এবং চেক করা যে ডেটাগুলো ঠিকভাবে **Merge** হচ্ছে কিনা (অর্থাৎ, ফোল্ডারে ১ ও ৫ নম্বর হাদিস দুটোই থাকছে, ডেটা ওভাররাইট বা লস হচ্ছে না)।" সাথে: logout অবস্থায় delete করে login; logout অবস্থায় নতুন item যোগ করে login; অন্য ডিভাইসে একই account; sign-in cancel করলে আগের স্ক্রিন নিরাপদ থাকে কিনা; logout অবস্থায় gated action-এ prompt।
- প্রমাণ: উপরের লাইন + Audit: "cloud sync Future handle না হওয়ায় bookmark/note/pin নীরবে sync না-ও হতে পারে" · "imported Bookmark data cloud-এ যায় না" · "offline bookmark cloud-এ তৎক্ষণাৎ sync হয় না" · "bookmark cloud ID-তে chapter number না থাকায় দুই book-এর Hadith conflict করতে পারে"। bugs.json-এ sync নিয়ে শুধু banner-এর X (QM-010, QM-027)।

**C5. Create / Edit / Delete ত্রয়ী (Bookmark, Note, Pin, Memorization, Schedule)**
- চেক: প্রতিটার জন্য আলাদা করে Create → Edit → Delete; delete-এর পর তালিকায় **ঠিক সেই** item গেল কিনা (মাঝের item মুছে দেখুন); folder থেকে deselect করে save করলে সরে কিনা; একই নামে দুইটা folder; delete-এর পর success মেসেজ সত্যি কিনা; sort (A to Z / Created Date / Last Update) ঠিক ক্রমে কিনা; import/export।
- প্রমাণ: OU Check List §8–§10 ("Bookmark, Note, Pin ও Memorization … Create / Edit / Delete") · Audit: "Bookmark list ও Ayah list-এর index mismatch হলে user যে bookmark বাছেননি সেটি delete হতে পারে" · "Pin folder deselect করে save করলেও pin remove হয় না" · "bookmark-এর `createdAt` পড়ার সময় `DateTime.now()` হওয়ায় date sort ভুল" · "একই নামে দুই folder থাকলে import crash করে" · "Bookmark export-এ সব language মিশে যায়"। bugs.json-এ Collection-এর বাগ প্রায় সবই typography/UI (QM-116…QM-119, AH-005); কার্যকারিতা প্রায় টেস্টই হয়নি।

**C6. Search গভীরভাবে**
- চেক: বিশেষ চিহ্ন (`।`, `,`, `!`), emoji, ৫০০+ অক্ষর, কোনো ফল নেই এমন শব্দ, খুব দ্রুত টাইপ (পুরোনো ফল নতুনকে ঢেকে দেয় কিনা), ফলের সংখ্যা সত্যি কিনা, search result-এর card থেকে copy/share/bookmark, filter dialog-এ Cancel, search করে ভেতরে গিয়ে ফিরে এলে search থাকে/মোছে কিনা, highlight কাজ করে কিনা, একই item দুইবার আসে কিনা।
- প্রমাণ: OU Critical: "Search সাধারণ text এবং `।`, `,`, `!`এর মতো special character gracefulভাবে handle করে" · Audit Hadith 🔴: "Search result-এর “কপি অনুবাদ” button কাজ করে না" · "Search result-এর “কপি আরবি” button কাজ করে না" · "Search filter dialog-এ Cancel চাপলে সব book unselect হয়ে search ভেঙে যায়" · "Search result ১,০০০-এ cap হলেও displayed total count প্রকৃত total দেখায় না" · "পুরনো slow search নতুন search result overwrite করতে পারে" · "search highlight কাজ করে না" · "Search result-এ একই Dua দুইবার আসতে পারে" · "Video search করলে topic icon বদলে যায়"। bugs.json-এ search নিয়ে শুধু offline dialog আর font (QM-016, QM-026, QM-090)।

**C7. Audio player-এর কার্যকারিতা (T12 শুধু background/rotate দেখে)**
- চেক: Play/Pause/Resume/Next/Previous/Repeat/Speed প্রতিটা; বাজতে থাকা card আবার ট্যাপ করলে pause হয় কিনা; বাজার সময় reciter বদল; **পেজ ছাড়লে অডিও থামে কিনা**; call/screen lock-এর পর অবস্থা; speed/repeat setting অ্যাপ restart-এর পর থাকে কিনা; progress bar অবস্থানের সাথে তাল মেলে কিনা; ডাউনলোড বাতিল করলে আধা ফাইল থেকে যায় কিনা; cache clear করলে downloaded badge যায় কিনা; reading-এর সময় screen নিভে যায় কিনা।
- প্রমাণ: Audit 🔴: "অডিও প্লেয়ার পেজ ছাড়লেও থামে না" · "reader/auto-scroll-এ wakelock নেই; তিলাওয়াতের মাঝেও screen নিভে যায়" · "audio speed, repeat ও streaming setting restart-এর পর reset হয়" · "playing audio card tap করলে pause হয় না" · "progress bar playback position-এর পেছনে থাকে" · "Hifz player-এর timer ও repeat button কাজ করে না" · OU Check List: "Quran, Ruqyah বা Live screen ছাড়ার পর audio/video চলতে থাকে না" · DR: "Cancelled download cleans partial file" · "Clear cache makes downloaded badges disappear"।

**C8. download-এর ভাঙা অবস্থা (T11-এর সাথে যোগ)**
- চেক: বড় download (Mushaf, Hadith book) মাঝপথে বাতিল/kill/network বন্ধ → আবার খুলে: আধা-ডাউনলোড কি "ডাউনলোড হয়েছে" দেখায় বা active হয়ে যায়? আগের চালু কনটেন্ট নষ্ট হয় কিনা। download শেষে (extract-এর সময়) অ্যাপ জমে যায় কিনা। percentage/MB/আগাম size দেখায় কিনা। কম storage-এ।
- প্রমাণ: Audit 🔴: "Mushaf download ব্যর্থ হলেও incomplete Mushaf active হয়ে যায়" · "১০০ MB ZIP মূল thread-এ extract হওয়ায় download শেষে app freeze হয়" · "book download-এ percentage, downloaded/total MB ও pre-download size নেই" · "failed download-এর partial file থেকে যায়" · OU Check List §6: "Failed বা corrupt download থেকে recover করা যায়; আগের working content নষ্ট হয় না" · "Progress হঠাৎ উল্টো দিকে যায় না"।

**C9. release build-এ যা থাকার কথা নয়**
- চেক: release build-এ Developer mode/section, debug page, demo page, Notification Dashboard, hidden feature (Text Mushaf, পুরোনো Qibla), raw localization key, stack trace/technical exception খুঁজুন; deep link বা button দিয়ে hidden route খোলে কিনা। (T16-এ release build শুধু form/API স্ক্রিনের জন্য।)
- প্রমাণ: OU Check List §19 "Release App-এ Developer mode, demo page বা internal/debug/database tool খোলা যায় না" · "Hidden Widget Settings, standalone Ramadan, Quran Text Mushaf ও old Qibla screen দেখা বা খোলা যায় না" · Audit: "production-এ debug UI/code আছে" · "technical exception সরাসরি user-কে দেখানো হয়"। উল্টো দিক: QM-061 debug-এ Developer Options **চায়**; তাই চেক হলো "debug-এ আছে, release-এ নেই"।

**C10. Dark theme, tablet/landscape, বড় font, touch target, TalkBack**
- চেক: Dark mode-এ পুরো ঘোরা (card background, search bar, input field, tab indicator, Tajweed রঙ, event রঙ, dialog); tablet ও landscape-এ list আর খালি জায়গা; ৩-dot menu ও ছোট action button-এর tap area; icon-only button-এ label।
- প্রমাণ: Function Test P2 #13–#14, #20 · Audit: "৩-dot menu ও কয়েকটি action button ৩১–৩৪ px; touch target ছোট" · "Auto-scroll, Tafsir close ও note option-এর tap target খুব ছোট" · "tablet/landscape-এ two-page spread নেই; screen-এর বড় অংশ খালি থাকে" · "A–Z letter list-এর font ৭ px পর্যন্ত ছোট হতে পারে" · OU Check List §17। bugs.json-এ dark mode বা tablet নিয়ে একটাও বাগ নেই, অর্থাৎ এ পর্যন্ত টেস্টই হয়নি।

**C11. ভাষা বদলের পরের বাসি ডেটা (T5-এর সাথে যোগ)**
- চেক: ভাষা বদলে **একই সেশনে** (restart ছাড়া) দেখুন: পুরোনো ভাষার টেক্সট থেকে যায় কিনা; grade/label cache পুরোনো ভাষায় কিনা; prayer icon ভুল হয় কিনা (Arabic, Urdu, Hindi, Turkish, German, Indonesian-এ); calculation method নাম, location নাম, adhan sound option ইংরেজিতে কিনা; ভাষা বদলের সময় ডেটা ডাউনলোডের progress দেখায় কিনা; RTL ভাষার translation জোর করে LTR কিনা।
- প্রমাণ: Audit: "language change-এর পর পুরনো ভাষার text থেকে যায়" · "Hadith grade cache key-তে language নেই; language বদলালে পুরনো ভাষার grade থাকতে পারে" · "Prayer icon stable type-এর বদলে Bangla/English prayer name string মিলিয়ে বাছা হয়" · "Arabic, Urdu, Hindi, Turkish, German ও Indonesian locale-এ ভুল icon দেখাতে পারে" · "Urdu/Arabic/Persian translation text জোর করে LTR দেখানো হয়" · "language data background-এ download হলেও user progress/notice পান না" · "বাংলা app-এ ৩০+ English message দেখায়"। DR CHECK LIST-এ টিক-ছাড়া ৯টার ৮টাই Hindi ও Urdu: এই দুই ভাষা এখনো যাচাই হয়নি।

**C12. sensor / বাইরের অ্যাপ-নির্ভর feature**
- চেক: Qibla: sensor নেই এমন ডিভাইস/এমুলেটর, GPS বন্ধ, calibration নির্দেশনা দেখায় কিনা, ঢাকায় দিক আনুমানিক 277° NW, needle কাঁপে কিনা, low accuracy জানায় কিনা, অন্য অ্যাপ থেকে ফিরে স্থির থাকে কিনা। Mosque/Halal finder, Donate, Rate, Share, Website: বাইরের অ্যাপ (Maps/Browser/Store) না থাকলে কী হয়; ফিরে এলে আগের অবস্থা থাকে কিনা। Live stream: back করলে থামে কিনা।
- প্রমাণ: OU Critical "🧭 Qibla Compass": "Dhaka-তে Qibla direction আনুমানিক 277° NW দেখায়" · Audit: "Compass needle jitter করে" · "low compass accuracy user-কে না জানিয়ে ভুল Qibla direction দেখাতে পারে" · OU Check List §14: "Browser বা Maps না থাকলেও external feature crash না করে fallback দেখায়" · "Live page থেকে Back করলে playback বন্ধ হয়"। bugs.json-এ কাছাকাছি: OU-024, OU-025; AH sibling-এ Qibla loading-এ আটকে থাকা (iOS)।

**C13. দীর্ঘ ব্যবহার ও বারবার খোলা-বন্ধ**
- চেক: টানা ~৩০ মিনিট মূল মডিউল ঘোরা; একই পেজ/media স্ক্রিন ১০ বার খুলে বন্ধ (ধীর হয় কিনা, duplicate player/alarm হয় কিনা); reader-এর ভেতর থেকে আবার reader; font slider টেনে jank; audio চলাকালে scroll।
- প্রমাণ: OU Check List §18: "অন্তত ৩০ মিনিট Home, Quran, Hadith, Dua, Salah, Calendar ও Settings ঘুরে App crash করে না" · "Media screen বারবার খুললে duplicate player তৈরি হয় না" · Audit: "রিডারের ভেতর থেকে আবার রিডার খুললে presenter/controller-এর “ভূত” কপি মেমোরিতে জমে" · "duplicate Home presenter/listener জমে prayer alarm বহুবার schedule করতে পারে" · "font-size slider টানলে প্রতি pixel-এ Hive save ও পুরো reader rebuild হয়" · "audio চললে সব Ayah card বারবার rebuild হয়"।

**C14. setting কি সত্যিই কাজ করে আর টিকে থাকে?**
- চেক: Settings-এর প্রতিটা option: (১) বদলালে আচরণ বদলায় কিনা, (২) অ্যাপ kill করে খুললে মান থাকে কিনা, (৩) বাটন আছে কিন্তু কিছু করে না এমন আছে কিনা, (৪) দ্রুত কয়েকবার toggle করলে শেষ মান ঠিক থাকে কিনা।
- প্রমাণ: Audit Settings: "“Clear audio cache” function খালি" · "“Download all audio” function খালি" · "“Pause on background” শুধু state বদলায়; save বা apply হয় না" · "“Show references” setting persist হয় না" · "Imsak setting save হয় কিন্তু calculation/display-এ ব্যবহার হয় না" · "DST “Off” option কার্যত কিছু করে না" · "High Latitude rule একবার enable হলে app restart ছাড়া disable হয় না" · "Qibla settings bottom sheet তৈরি কিন্তু কোনো button থেকে খোলে না"।

### 3.3 Mode A (কোড পড়া)-র জন্য: `Audit check list` একটা তৈরি code-smell উৎস

`code-smells.md` ১৯৫টা বাগ থেকে অনুমান করে বানানো; `Audit check list` হলো টিমের আসল কোড audit-এর ফল (One Ummah, যার ভেতরে Quran/Hadith/Dua/Prayer মডিউল আছে, তাই অন্য অ্যাপেও প্রযোজ্য হওয়ার সম্ভাবনা)। user-চোখে পড়ে এমন smell যেগুলো এখনকার তালিকায় দুর্বল:

- **localized string দিয়ে logic:** "Prayer icon … Bangla/English prayer name string মিলিয়ে বাছা হয়" · "Friday শনাক্ত করতে localized text compare করা হয়" · "time থেকে `AM`/`PM` string replace করে কাটা হয়"।
- **cache key-তে language/context নেই:** "Hadith grade cache key-তে language নেই"।
- **list index দিয়ে item চেনা:** "Bookmark list ও Ayah list-এর index mismatch হলে … delete হতে পারে" (DR-025-এর ভুল-দোয়া-কপির সাথে একই পরিবার)।
- **পড়ার সময় `DateTime.now()`:** bookmark `createdAt`।
- **error গিলে `[]` ফেরানো / catch-এ কিছু না করা:** "database error `[]` হিসেবে গিলে empty Quran দেখানো হয়" · "৪০+ জায়গায় error নীরবে গিলে ফেলা হয়" · "audio ও search error তৈরি হলেও user তা দেখেন না"।
- **success মেসেজ await-এর আগে:** "note delete ব্যর্থ হলেও “Note deleted”" (DR-024-এর পরিবার)।
- **`copyWith`-এ nullable clear করা যায় না:** পুরোনো announcement/error state থেকে যায়; "Daily Ayah-তে error এলে Retry-এর পরও error clear হয় না"।
- **`build()`-এর ভেতরে presenter/controller তৈরি; dispose নেই; timer/stream বন্ধ হয় না।**
- **hard-coded English:** notification title/body, adhan sound option, `SETUP`, calculation method নাম (QM-066/067-এর পরিবার)।
- **debounce নেই / পুরোনো request বাতিল হয় না** (search, location search)।
- **internet check `google.com` DNS lookup, timeout ছাড়া।**
- **hard-coded রঙ** (dark mode-এ অদৃশ্য), **fixed height** (keyboard এলে overflow: "Jump-to-Hadith dialog fixed height")।
- **manifest:** `SCHEDULE_EXACT_ALARM` ও `USE_EXACT_ALARM` দুটোই; hard-coded app label (অনূদিত নাম কাজ করে না)।

### 3.4 প্রতি অ্যাপে যে এলাকায় বাগ বেশি, অথচ playbook নাম ধরে বলে না

`apps/*.md`-এ এলাকা-সূচি আছে, কিন্তু `test-playbook.md` কৌশল-কেন্দ্রিক; নিচের এলাকাগুলোর জন্য "এখানে গেলে এই কৌশলগুলো চালান" ধরনের কিছু নেই।

**Quran Majeed (125)**
- **Surah Detail / Reading Page আর তার sheet-গুলো** (Quick Tools, Audio Settings, Copy Ayah, Word by Word sheet, Word Details → "Click for More", Tafseer, Translation): প্রায় ৩০টা। QM-008, 021, 022, 023, 024, 025, 032, 033, 035, 038, 043 + font-size পেজের ১৩টা (QM-103…QM-115)।
- **Download-নির্ভর "ডাটাবেস নেই" পেজের পরিবার** (Tafseer, Quranic Duas, শানে নুযূল, Quran Info, Translation download): একই বাগ ৪–৫ স্ক্রিনে হুবহু পুনরাবৃত্ত। QM-019, 047, 048, 049, 050, 051, 053, 054। শিক্ষা: একটা পেজে পেলে বাকি সব download-gated পেজে একই চেক।
- **Download Manager (+ Audio Download Manager)**: QM-012, 013, 014, 015, 030, 031, 040, 054, 081।
- **Prayer Times + Monthly Calendar**: QM-004, 006, 011, 029, 036, 068, 069 (৫টা আলাদা সেশনে বারবার; সবচেয়ে "বারবার ফিরে আসা" এলাকা)।
- **Profile / Activity / Memorization**: QM-002, 037, 039, 044, 045, 057, 058, 059, 060 + QM-120…QM-125।
- **Subjectwise Quran (Topics)**: QM-034, 062, 063 + font ২টা।
- **Drawer-এর static/তালিকা পেজ** (Tafseer List, Translation List, Our Project, Privacy Policy, Report a Bug, About): font-size পেজের ~১৫টা।

**Dua & Ruqyah (38)**
- **Salah / Prayer + Location permission**: DR-001, 004, 015, 016, 017, 036 (৬টা; N10 দেখুন)।
- **Audio: "সব ডাউনলোড করুন" + Ruqyah player**: DR-005, 010, 029, 030, 031, 032, 038 (৭টা)।
- **Language selection (Onboarding + Settings দুই জায়গায়)**: DR-003, 006, 007, 008, 020 (৫টা; একই বাগ দুই প্রবেশপথে, N3-এর উদাহরণ)।
- **Dua Details: copy / share / select / options**: DR-014, 023, 024, 025 (এই অ্যাপের সবচেয়ে গুরুতর logic বাগগুলো এখানে)।
- **প্রথমবার অফলাইন + Books**: DR-026, 033, 034, 035, 037।
- **Time picker / Scheduler / notification**: DR-009, 012, 013।

**One Ummah (27)**
- **Quran Surah Detail** ৯টা, তার ৪টা Word-by-Word নিয়ে: OU-013, 015, 016 (+ OU-011, 012, 014)।
- **Urdu ভাষা**: OU-016, 020, 022 (font ভাঙা, letter-spacing, menu কাটা); DR CHECK LIST-এও Urdu/Hindi টিক-ছাড়া। Urdu = এই টিমের সবচেয়ে কম-টেস্টেড ও সবচেয়ে ভঙ্গুর locale।
- **Settings (General + Notification)**: OU-001, 002, 003, 004।
- **Home widget ↔ Hijri adjust**: OU-026, 027 (+ AH sibling-এ widget ৩টা)।
- **Download Manager (Tafsir)**: OU-021, 023।
- **Qibla Compass**: OU-024, 025 (+ Audit-এ ১৫টার বেশি লাইন)।
- checklist বলে এই অ্যাপের release-blocker এলাকা হলো **Date/Hijri, Prayer alarm, Sync merge**; এগুলোর একটাও bugs.json-এ নেই।

**Al Hadith (5)**
- ৫টার ৩টাই **reminder / notification / permission** (AH-002, 003, 004); বাকি দুইটা Home banner আর Import dialog। নমুনা sibling পেজ বলছে আরও এলাকা আছে: Search chips, Hadith Details toggle, Hadith Feed, Salah Tracking, Bookmarks, Qibla, Home Widgets, Flashcards। প্রোফাইলটা আসলে খুবই অসম্পূর্ণ (§2.4)।

### 3.5 ছোট কিন্তু কাজের পর্যবেক্ষণ

- **একই বাগ পরের সেশনে আবার লেখা হয়** (fix যাচাইয়ে ব্যর্থ হলে নতুন লাইন, পুরোনোটা টিক-ছাড়াই থাকে): QM-010 (`3/10`, "অনেক ডিলে করছে") → QM-027 (`09/11`, "ডিসমিস হয় না, ফিরে এলে যায়"); QM-003/QM-009 → QM-025; QM-004/QM-011 → QM-036; QM-006 → QM-029; DR-003/DR-006 (flag নেই) → DR-007/DR-008 (flag-এ border নেই)। শিক্ষা: পুরোনো খোলা বাগ আবার টেস্ট করার সময় বর্ণনা নতুন করে লিখতে হয়, কারণ লক্ষণ বদলায়।
- **রিগ্রেশনের উৎস জানা থাকলে পুরো অ্যাপ ঝাড়া হয়:** `25/11/26 - font size bug` একটা global font পরিবর্তনের পর ৩টা ভিডিওতে ৫৪টা লাইন, Onboarding থেকে শুরু করে drawer-এর প্রতিটা sub-page পর্যন্ত। T6-এর ক্রমের সাথে যোগ করার মতো: **Onboarding ও Loading screen দিয়ে শুরু** (fresh install লাগে), তারপর Drawer-এর প্রতিটা item, তারপর bottom nav-এর প্রতিটা tab, তারপর reading page-এর প্রতিটা sheet।
- **টেস্ট-সেশনের ধরন পেজের নামেই বলা:** `after 5%` / `post release 5%` (staged rollout-এর পর production build), `before rels` (release-এর আগে), `ios bug test` (শুধু iOS), `tab bug` (tablet), `full big test`। Mode B-র checklist বানানোর সময় সেশনের ধরন জিজ্ঞেস করা যায়।
- **টেস্টার অ্যাপ বাংলায় রেখে পুরো সেশন চালায়** (`19/11/26 - 22/11/26`-এর Video 1–3), German-এ (`Typography bug`, DR-002-এর "Keine Dua verfügbar"), Urdu-তে (`27 july`)। T5-এর ভাষা-ক্রম ঠিকই আছে; যোগ করার মতো: path আর heading-ও তখন সেই ভাষায় লেখা হয়।
- **যা এখনো টেস্টই হয়নি** (bugs.json-এ শূন্য বাগ, অথচ checklist-এ Critical): Dark mode, tablet/landscape, upgrade, login/sync, date/timezone, reboot-পরবর্তী notification, CRUD কার্যকারিতা, search-এর কার্যকারিতা, accessibility। এগুলোতে নতুন বাগ পাওয়ার সম্ভাবনা সবচেয়ে বেশি।
