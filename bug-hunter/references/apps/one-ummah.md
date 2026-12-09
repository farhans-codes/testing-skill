# One Ummah

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-09, 450টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

বাগ: **40** (fixed 21, open 19)

## ক্যাটাগরি অনুযায়ী

| ক্যাটাগরি | বাগ | open |
|---|---|---|
| UI consistency / Layout | 14 | 11 |
| Typography / Font | 7 | 3 |
| State / Logic / Interaction | 4 | 0 |
| Loading / Performance | 4 | 1 |
| Notification / Reminder / Widget | 4 | 2 |
| Localization | 3 | 1 |
| Content / Copy / Product UX | 2 | 0 |
| Navigation / Scroll | 1 | 0 |
| Audio / Video / Download | 1 | 1 |

## এই অ্যাপে যে প্যাটার্ন দেখা গেছে

**UI consistency / Layout**

- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (OU-006)
- grid/card-এর alignment, কলাম সংখ্যা বা height অসঙ্গত; label গায়ে গায়ে লেগে থাকে। (OU-015)
- dialog/bottom sheet অগোছালো: spacing, অপ্রয়োজনীয় তথ্য বা বার। (OU-025)
- স্থির মাপের badge-এ বড় সংখ্যা ফিট হয় না; badge আগের ডিজাইনের চেয়ে বড়/ছোট। (OU-017)
- স্ক্রিনটা কাজ করে, কিন্তু তার চেহারা অ্যাপের বাকি স্ক্রিনের মতো নয়: card-এ বাড়তি shadow/border, পেজের background আলাদা, sheet-এর রং আর button-এর কোনা আলাদা, banner-এর চওড়া নিচের card-এর সমান নয়। (OU-028, OU-029, OU-034, OU-039, OU-040)

**Typography / Font**

- Title আর subtitle-এর hierarchy উল্টে যায়: title ছোট, subtitle সমান বা বড়। (OU-005)
- ভাষা অনুযায়ী ভুল font family: English সংখ্যা/AM-PM বাংলা font-এ, বাংলা মোডে English অপশন ভাঙা, উর্দু font apply হয় না বা অক্ষর আলাদা হয়ে যায়। (OU-001, OU-004, OU-020, OU-022)
- টেক্সট এত ছোট যে পড়া যায় না ("আরও দেখুন", morphological description)। (OU-014)

**Loading / Performance**

- দেরিতে আসা কনটেন্ট (translation, header image) ঝাঁকুনি দিয়ে layout সরায়। (OU-011)
- আগের রিলিজের চেয়ে পেজ লোড ধীর, দীর্ঘক্ষণ skeleton। (OU-009)
- tab বদলালে font weight পাল্টে label/indicator কাঁপে। (OU-010)

**Notification / Reminder / Widget**

- home screen widget পুরনো ডিজাইনে; অ্যাপে setting বদলালে widget আপডেট হয় না। (OU-026, OU-027)

**State / Logic / Interaction**

- feature-এর default অবস্থা ভুল: প্রথমে কাজ করে না, setting একবার toggle করলে করে; বা অকারণে চালু থাকে। (OU-013)
- ভুল item-এর ডেটা: কপি করলে অন্য দোয়ার টেক্সট; ভাষা সিলেক্ট হয় না বা ভুল কনটেন্ট দেখায়। (OU-016)
- একই কাজের দুটো control দুটোই navigate করায়; একসাথে দুটো popup। (OU-002)
- online থাকা সত্ত্বেও কনটেন্ট লোড হয় না, empty state দেখায়; release mode-এ স্ক্রিন পুরো ফাঁকা। (OU-018)

**Localization**

- লম্বা অনুবাদে layout ভাঙে: German শব্দ tab/button-এ overflow, বাংলা সপ্তাহের নামে line break। (OU-007)
- একই জিনিসের label স্ক্রিনভেদে আলাদা শব্দে, আর লম্বা label ছোট স্ক্রিনে ঝুঁকি। (OU-019)
- পুরো একটা সেকেন্ডারি পেজ (download manager) localize করা হয়নি। (OU-021)

**Content / Copy / Product UX**

- লেখার যতিচিহ্ন/spacing: Toast-এর শেষে বাড়তি ডট, ড্যাশ আর উৎসের মাঝে space নেই। (OU-003)
- অপ্রয়োজনীয় উপাদান: footer টেক্সট, সাধারণ ফিচারে tutorial overlay। (OU-008)

**Audio / Video / Download**

- download অগ্রগতি: শুধু spinner (শতাংশ/pause নেই), বা indicator অত্যন্ত ছোট। (OU-023)

**Navigation / Scroll**

- লম্বা লিস্টে scroll indicator নেই; scroll-এ App Bar hide হওয়া বন্ধ (রিগ্রেশন)। (OU-012)

## স্ক্রিন/এলাকা অনুযায়ী বাগ

Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।

| এলাকা | বাগ | ক্যাটাগরি | id |
|---|---|---|---|
| Quran | 14 | Typography, UI consistency, Loading | OU-010…OU-016, OU-020…OU-022, OU-037…OU-040 |
| Surah Detail | 9 | Typography, State, Loading | OU-011…OU-016, OU-020…OU-022 |
| Main Menu | 7 | Typography, UI consistency, State | OU-001…OU-006, OU-028 |
| Settings | 7 | Typography, UI consistency, State | OU-001…OU-004, OU-025, OU-028, OU-033 |
| Tafsir | 3 | Typography, Localization, Audio | OU-020, OU-021, OU-023 |
| Salah | 3 | UI consistency, Notification | OU-030…OU-032 |
| Notification Center | 3 | UI consistency, Notification | OU-033…OU-035 |
| General Settings | 2 | Typography, State | OU-001, OU-002 |
| Notification Settings | 2 | Content, Typography | OU-003, OU-004 |
| Feedback | 2 | Typography, UI consistency | OU-005, OU-006 |
| Hadith | 2 | UI consistency, State | OU-017, OU-018 |
| Qibla Compass | 2 | UI consistency | OU-024, OU-025 |
| Home Screen Widget | 2 | Notification | OU-026, OU-027 |
| History | 2 | UI consistency | OU-034, OU-035 |
| Calendar | 1 | Localization | OU-007 |
| Any inner module | 1 | Loading | OU-009 |
| Hadith (Language: Bengali) | 1 | Localization | OU-019 |
| Prayer Times Bar | 1 | Notification | OU-027 |
| Features | 1 | UI consistency | OU-029 |
| Hijri Date Card | 1 | Loading | OU-036 |

## এখনো খোলা বাগ (19)

Notion-এ এখনো টিক পড়েনি (তালিকা bugs.json তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে)। ডুপ্লিকেট আর "আগে থেকে জানা" অংশের জন্য; নিয়ম SKILL.md-এ।

- **OU-020** · Typography / Font · Urdu Tafsir Font · Path: Home -> Quran -> Surah Detail -> Tafsir -> Urdu Tafsir
  উর্দু ফন্ট ঠিকমতো রেন্ডার হয় না, অক্ষর আলাদা ও অতিরিক্ত letter-spacing।
- **OU-021** · Localization · Tafsir Download Manager Localization & UI · Path: Home -> Quran -> Surah Detail -> Tafsir -> Manage/Download
  ডাউনলোড পেজের localization ও UI অগোছালো।
- **OU-022** · Typography / Font · Urdu Font & Menu Truncation · Path: Home -> Quran -> Surah Detail -> Verse Card -> Option Menu
  উর্দু ল্যাঙ্গুয়েজে উর্দু ফন্ট অ্যাপ্লাই হয় না; মেনু নাম ভেঙে 'ن', 'نو' দেখায়।
- **OU-023** · Audio / Video / Download · Circular Progress Indicator too small · Path: Home -> Tafsir -> Download Manager
  'Download All Tafsir'-এর পাশে Circular Progress Indicator অত্যন্ত ছোট।
- **OU-024** · UI consistency / Layout · Calibration Badge · Path: Home -> Qibla Compass
  'Low' accuracy badge-এর ডিজাইন কম্পাস UI-এর সাথে অসামঞ্জস্যপূর্ণ।
- **OU-025** · UI consistency / Layout · Qibla Settings Bottom Sheet · Path: Home -> Qibla Compass -> Settings
  Bottom sheet-এ margin/padding অসামঞ্জস্য, অপ্রয়োজনীয় বার।
- **OU-028** · UI consistency / Layout · Ad Card Spacing & Width · Path: Home -> Main Menu -> Settings
  Settings পেজের অ্যাডভার্টাইজমেন্ট কার্ডের নিচের স্পেসিং অনেক বেশি কিন্তু উপরের দিকে সমপরিমাণ গ্যাপ নেই, ফলে কার্ডগুলোর মধ্যবর্তী গ্যাপ ও অ্যাপবারের সাথে মার্জিন ইউনিফাইড মনে হচ্ছে না; এছাড়া নিচের অপশনগুলোর সাথে কার্ডটির উইডথ মিলছে না।
- **OU-029** · UI consistency / Layout · Card Border & Shadow · Path: Home -> Features -> Apps
  Our Apps সেকশনের প্রতিটি কার্ডে স্পষ্ট বর্ডার ও শ্যাডো দেখা যাচ্ছে, যা অ্যাপের অন্যান্য জায়গার ক্লিন ডিজাইনের সাথে মিলছে না।
- **OU-030** · UI consistency / Layout · Top Chips Text Overflow & Layout Breaking · Path: Home -> Salah
  সালাহ পেজের টপবারে মেথড
- **OU-031** · UI consistency / Layout · Week & Month Switcher Component · Path: Home -> Salah
  Salah Tracking Progress-এ "Week" এবং "Month" অপশন দুটি আলাদা আলাদা বাটনের মতো হয়ে আছে।
- **OU-032** · Notification / Reminder / Widget · Notification Status Sync Issue · Path: Home -> Salah
  অনবোর্ডিংয়ে পারমিশন দেওয়ার পরও নোটিফিকেশন এনেবল না হয়ে ওয়ার্নিং দেখাচ্ছে, অথচ সালাহ স্ক্রিনের লিস্টে সব প্রেয়ারের নোটিফিকেশন আইকন অন হয়ে আছে।
- **OU-033** · Notification / Reminder / Widget · Daily Reminder Not Triggering · Path: Home -> Notification Center -> Settings
  ডেইলি রিমাইন্ডার ১১:৩০-এ সেট করা থাকা সত্ত্বেও নির্ধারিত সময় পার হয়ে যাওয়ার পর কোনো নোটিফিকেশন আসছে না।
- **OU-034** · UI consistency / Layout · Details Screen Background & Shadow · Path: Home -> Notification Center -> History -> Notification details
  নোটিফিকেশন ডিটেইলস পেজের ব্যাকগ্রাউন্ড কালার অ্যাপের স্ট্যান্ডার্ড ব্যাকগ্রাউন্ড কালারের সাথে মিলছে না এবং অপ্রয়োজনীয় শ্যাডো দেখা যাচ্ছে।
- **OU-035** · UI consistency / Layout · History Empty State Design · Path: Home -> Notification Center -> History
  নোটিফিকেশন হিস্ট্রির এম্পটি স্টেট ইউআই দেখতে অসম্পূর্ণ ও ড্রাফট মনে হচ্ছে।
- **OU-036** · Loading / Performance · Modal Transition & Animation Flow · Path: Home -> Hijri Date Card -> Adjust
  হিজরি ডেট অ্যাডজাস্ট করার ডায়ালগ ওপেন হওয়ার সময় আগের ডায়ালগ বা ব্যাকগ্রাউন্ড ট্রানজিশন ঠিকমতো হ্যান্ডেল হচ্ছে না; একটি পুরোপুরি বন্ধ হওয়ার আগেই আরেকটি ওভারল্যাপ হয়ে যাচ্ছে।
- **OU-037** · UI consistency / Layout · Jump Card Content Alignment · Path: Home -> Quran
  টপ কুইক এক্সেস সেকশনে "Jump" কার্ডটির আইকন ও টেক্সটের নিচে অতিরিক্ত ফাঁকা জায়গা
- **OU-038** · Typography / Font · Button Typography Inconsistency · Path: Home -> Quran -> Jump
  জাম্প বটম শীটের নিচের "Jump to Tafseer" এবং "Jump to Ayah" বাটন দুটির টেক্সট সাইজ সমান নয়।
- **OU-039** · UI consistency / Layout · Mushaf Bottom Sheet Styling · Path: Home -> Quran -> Mushaf
  মুসহাফ ভিউ বটম শীটটির কালার প্যাটার্ন এবং সার্বিক স্টাইলিং অ্যাপের অন্যান্য স্ট্যান্ডার্ড বটম শীটের ডিজাইনের সাথে মিলছে না।
- **OU-040** · UI consistency / Layout · Button Shape Inconsistency · Path: Home -> Quran
  অ্যাপের বিভিন্ন ডায়ালগ ও বটম শীটে বাটনের শেপে অসঙ্গতি রয়েছে; কোথাও রাউন্ডেড বাটন

## fixed বাগ, রিগ্রেশন চেকের জন্য (21)

নতুন পাওয়া বাগ এগুলোর কোনোটার সাথে মিললে সেটা সম্ভাব্য রিগ্রেশন (`রিগ্রেশন?: <id>`)। এক লাইনে title আর Path।

- OU-001 · Language List · Path: Home -> Main Menu -> Settings -> General Settings
- OU-002 · Alert Dialog · Path: Home -> Main Menu -> Settings -> General Settings
- OU-003 · Bottom Card / Quote UI · Path: Home -> Main Menu -> Settings -> Notification Settings
- OU-004 · Time Picker / Typography · Path: Home -> Main Menu -> Settings -> Notification Settings -> Set Time
- OU-005 · Grid Card / Typography · Path: Home -> Main Menu -> Feedback
- OU-006 · Button Interaction · Path: Home -> Main Menu -> Feedback
- OU-007 · Hijri Calendar weekday line break · Path: Calendar -> Hijri Calendar
- OU-008 · App Intro / Tutorial Overlay · Path: Home
- OU-009 · Loading State · Path: Home -> Any inner module
- OU-010 · Tab Bar / Indicator jitter · Path: Home -> Quran -> Tabs (Surah, Hizb, Para)
- OU-011 · Image Loader / Top Header · Path: Home -> Quran -> Surah Detail
- OU-012 · App Bar / Scroll Behavior · Path: Home -> Quran -> Surah Detail
- OU-013 · Word by Word default dead · Path: Home -> Quran -> Surah Detail
- OU-014 · See More text too small · Path: Home -> Quran -> Surah Detail
- OU-015 · Word Info List Alignment · Path: Home -> Quran -> Surah Detail -> Word Click -> Word Info -> হুবহু শব্দ Tab
- OU-016 · WBW Language List Sorting & State · Path: Home -> Quran -> Surah Detail -> View Settings -> শব্দে শব্দে Language
- OU-017 · Hexagon Number Badge · Path: Home -> Hadith -> Supplication -> Chapters on Supplication
- OU-018 · Report Issue Blank Screen · Path: Home -> Hadith -> Hadith Book Detail -> Hadith Card -> Three-dot Menu -> Report Issue
- OU-019 · Hadith Count Label · Path: Home -> Hadith (Language: Bengali)
- OU-026 · Widget UI Update · Path: Home Screen Widget
- OU-027 · Hijri Date Syncing to Widget · Path: Home -> Prayer Times Bar -> Adjust Hijri Date -> Home Screen Widget
