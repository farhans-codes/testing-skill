# One Ummah

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-23, 490টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

বাগ: **74** (fixed 51, open 23)

## ক্যাটাগরি অনুযায়ী

| ক্যাটাগরি | বাগ | open |
|---|---|---|
| UI consistency / Layout | 32 | 12 |
| Typography / Font | 11 | 3 |
| State / Logic / Interaction | 7 | 3 |
| Notification / Reminder / Widget | 7 | 3 |
| Content / Copy / Product UX | 5 | 0 |
| Loading / Performance | 5 | 0 |
| Localization | 4 | 1 |
| Navigation / Scroll | 2 | 0 |
| Audio / Video / Download | 1 | 1 |

## এই অ্যাপে যে প্যাটার্ন দেখা গেছে

**UI consistency / Layout**

- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (OU-006)
- grid/card-এর alignment, কলাম সংখ্যা বা height অসঙ্গত; label গায়ে গায়ে লেগে থাকে। (OU-015, OU-049)
- dialog/bottom sheet অগোছালো: spacing, অপ্রয়োজনীয় তথ্য বা বার। (OU-025)
- স্থির মাপের badge-এ বড় সংখ্যা ফিট হয় না; badge আগের ডিজাইনের চেয়ে বড়/ছোট। (OU-017)
- icon-এর পাশের টেক্সট বা chip/pill/tab/button/toast-এর ভেতরের টেক্সট vertically center নয়, নিচে নেমে বা উপরে উঠে থাকে; আরবি ভাষায় আর iOS-এ বেশি। (OU-058)
- স্ক্রিনটা কাজ করে, কিন্তু তার চেহারা অ্যাপের বাকি স্ক্রিনের মতো নয়: card-এ বাড়তি shadow/border, পেজের background আলাদা, sheet-এর রং আর button-এর কোনা আলাদা, banner-এর চওড়া নিচের card-এর সমান নয়। (OU-028, OU-029, OU-034, OU-039, OU-040)
- Tablet-এ ফোনের layout-ই টেনে দেওয়া: onboarding অগোছালো, banner/ad card পুরো চওড়া নয় বা পাশের card-এর সমান নয়। (OU-065, OU-068, OU-071)
- iOS-এ নিচের home indicator / system bar এলাকার রং অ্যাপের background-এর সাথে মেলে না (সাদা পট্টি), Android-এ ঠিক। (OU-064)
- প্রম্পট দেখালে বা সরালে পেছনের ছবির অবস্থান বদলে যায়। (OU-041)
- পিলের দুই পাশে ফাঁক অসম, অথবা পাশাপাশি icon-এর দৃশ্যমান মাপ ও label-এর অবস্থান ভিন্ন। (OU-043, OU-044, OU-059)
- Counter-এর পটভূমি অতিরিক্ত গাঢ় অথবা action icon এত হালকা যে চেনা কঠিন। (OU-045, OU-051)
- স্ক্রল শেষে শেষ সারি অনেকটা ওপরে থামে, নিচে অস্বাভাবিক ফাঁক থাকে। (OU-047, OU-062)
- Banner, তালিকা বা খালি অবস্থার উপাদানগুলোর মাঝে ফাঁক অসম, অথবা card-এর menu কিনারার খুব কাছে। (OU-050, OU-060, OU-061, OU-063)

**Typography / Font**

- Title আর subtitle-এর hierarchy উল্টে যায়: title ছোট, subtitle সমান বা বড়। (OU-005)
- ভাষা অনুযায়ী ভুল font family: English সংখ্যা/AM-PM বাংলা font-এ, বাংলা মোডে English অপশন ভাঙা, উর্দু font apply হয় না বা অক্ষর আলাদা হয়ে যায়। (OU-001, OU-004, OU-020, OU-022)
- একই ধরনের কনটেন্টে ভিন্ন font size বা weight (এক সূরা ছোট, আরেকটা বড়; শেষ লাইন বেশি bold)। (OU-056)
- টেক্সট এত ছোট যে পড়া যায় না ("আরও দেখুন", morphological description)। (OU-014)
- জায়গা থাকা সত্ত্বেও ছোট লেখা (তারিখ, নাম) জোর করে দুই লাইনে ভাঙে, বিশেষ করে tablet-এ। (OU-067)
- তারিখের একাধিক অংশ এক লাইনে চেপে যায়, আবার grid-এর subtitle মোড়ালে অক্ষরের নিচটা কেটে যায়। (OU-042, OU-046)

**Notification / Reminder / Widget**

- home screen widget পুরনো ডিজাইনে; অ্যাপে setting বদলালে widget আপডেট হয় না। (OU-026, OU-027)
- নির্ধারিত সময়ে notification আসে না। One Ummah-তে Android-এ Fajr আর iOS-এ Daily Reminder নিয়ে আলাদা রিপোর্ট ছিল। (OU-070, OU-072)
- Notification চাপলে শুধু অ্যাপ খোলে, সংশ্লিষ্ট পেজে যায় না। (OU-073)

**State / Logic / Interaction**

- feature-এর default অবস্থা ভুল: প্রথমে কাজ করে না, setting একবার toggle করলে করে; বা অকারণে চালু থাকে। (OU-013)
- ভুল item-এর ডেটা: কপি করলে অন্য দোয়ার টেক্সট; ভাষা সিলেক্ট হয় না বা ভুল কনটেন্ট দেখায়। (OU-016)
- একই কাজের দুটো control দুটোই navigate করায়; একসাথে দুটো popup। (OU-002)
- online থাকা সত্ত্বেও কনটেন্ট লোড হয় না, empty state দেখায়; release mode-এ স্ক্রিন পুরো ফাঁকা। (OU-018)
- পুরো card চাপলেই অবস্থা বদলায় (mark/unmark), তাই scroll করতে গিয়ে ভুল ছোঁয়ায় ডেটা বদলে যায়। (OU-069)
- একই setting-এর switch দুই স্ক্রিনে দুই অবস্থা দেখায় (তালিকায় On, Manage-এ Off), switch Off থাকলেও কাজ চলে, বারবার toggle করলে error। (OU-074)
- Onboarding-এর সব ধাপ portrait-এ আটকে থাকে, বিশেষ করে tablet-এ। (OU-066)

**Loading / Performance**

- দেরিতে আসা কনটেন্ট (translation, header image) ঝাঁকুনি দিয়ে layout সরায়। (OU-011)
- আগের রিলিজের চেয়ে পেজ লোড ধীর, দীর্ঘক্ষণ skeleton। (OU-009)
- tab বদলালে font weight পাল্টে label/indicator কাঁপে। (OU-010)
- পেজ খুলেও কনটেন্ট, খালি অবস্থার বার্তা বা error কিছুই আসে না, ধূসর স্ক্রিনে আটকে থাকে। (OU-052)

**Content / Copy / Product UX**

- লেখার যতিচিহ্ন/spacing: Toast-এর শেষে বাড়তি ডট, ড্যাশ আর উৎসের মাঝে space নেই। (OU-003)
- label অকারণে লম্বা। (OU-048)
- অপ্রয়োজনীয় উপাদান: footer টেক্সট, সাধারণ ফিচারে tutorial overlay। (OU-008)
- একই সময়ের পাশে অপ্রয়োজনীয় AM/PM একাধিক card ও widget-এ থেকে যায়। (OU-054, OU-055)

**Localization**

- লম্বা অনুবাদে layout ভাঙে: German শব্দ tab/button-এ overflow, বাংলা সপ্তাহের নামে line break। (OU-007)
- একই জিনিসের label স্ক্রিনভেদে আলাদা শব্দে, আর লম্বা label ছোট স্ক্রিনে ঝুঁকি। (OU-019)
- পুরো একটা সেকেন্ডারি পেজ (download manager) localize করা হয়নি। (OU-021)
- ইংরেজি ইন্টারফেসে একসঙ্গে একাধিক পঞ্জিকার তারিখ দেখানো নিয়ে নকশার প্রশ্ন ওঠে। (OU-042, OU-057)

**Navigation / Scroll**

- লম্বা লিস্টে scroll indicator নেই; scroll-এ App Bar hide হওয়া বন্ধ (রিগ্রেশন)। (OU-012)
- একাধিক প্রবেশপথ থেকে একই ফিচার খুললে গন্তব্যের বদলে SQLite-এর টেবিল না পাওয়ার ত্রুটি দেখা যায়। (OU-053)

**Audio / Video / Download**

- download অগ্রগতি: শুধু spinner (শতাংশ/pause নেই), বা indicator অত্যন্ত ছোট। (OU-023)

## স্ক্রিন/এলাকা অনুযায়ী বাগ

Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।

| এলাকা | বাগ | ক্যাটাগরি | id |
|---|---|---|---|
| Quran | 17 | UI consistency, Typography, Loading | OU-010…OU-016, OU-020…OU-022, OU-037…OU-040, OU-049, OU-053, OU-062 |
| Settings | 9 | UI consistency, Typography, State | OU-001…OU-004, OU-025, OU-028, OU-033, OU-050, OU-071 |
| Surah Detail | 9 | Typography, State, Loading | OU-011…OU-016, OU-020…OU-022 |
| Main Menu | 8 | Typography, UI consistency, State | OU-001…OU-006, OU-028, OU-071 |
| Home | 7 | UI consistency, Content, Typography | OU-008, OU-054, OU-058, OU-059, OU-064, OU-067, OU-068 |
| Notification Center | 7 | Notification, UI consistency, Content | OU-033…OU-035, OU-048, OU-070, OU-072, OU-074 |
| Hadith | 5 | UI consistency, State, Navigation | OU-017, OU-018, OU-049, OU-053, OU-063 |
| Salah | 5 | UI consistency, Notification, Loading | OU-030…OU-032, OU-052, OU-069 |
| Calendar | 4 | Localization, Content, Typography | OU-007, OU-055…OU-057 |
| Tafsir | 3 | Typography, Localization, Audio | OU-020, OU-021, OU-023 |
| Features | 3 | UI consistency, Loading | OU-029, OU-051, OU-052 |
| Islamic Calendar | 3 | Content, Typography, Localization | OU-055…OU-057 |
| General Settings | 2 | Typography, State | OU-001, OU-002 |
| Notification Settings | 2 | Content, Typography | OU-003, OU-004 |
| Feedback | 2 | Typography, UI consistency | OU-005, OU-006 |
| Manage | 2 | Localization, State | OU-021, OU-074 |
| Qibla Compass | 2 | UI consistency | OU-024, OU-025 |
| Home Screen Widget | 2 | Notification | OU-026, OU-027 |
| Apps | 2 | UI consistency | OU-029, OU-051 |
| History | 2 | UI consistency | OU-034, OU-035 |
| Top Card | 2 | UI consistency, Typography | OU-041, OU-042 |
| App Bar | 2 | UI consistency | OU-043, OU-044 |
| Location Pill | 2 | UI consistency | OU-043, OU-044 |
| Dua | 2 | UI consistency, Navigation | OU-049, OU-053 |
| App Launch | 2 | UI consistency, State | OU-065, OU-066 |
| Onboarding | 2 | UI consistency, State | OU-065, OU-066 |
| Prayer & reminders | 2 | Notification, State | OU-070, OU-074 |
| Any inner module | 1 | Loading | OU-009 |
| Hadith (Language: Bengali) | 1 | Localization | OU-019 |
| Prayer Times Bar | 1 | Notification | OU-027 |
| Hijri Date Card | 1 | Loading | OU-036 |
| Ramadan Countdown | 1 | UI consistency | OU-045 |
| Features Grid | 1 | Typography | OU-046 |
| Salah Tracker | 1 | UI consistency | OU-047 |
| More | 1 | UI consistency | OU-060 |
| Daily Ayah | 1 | UI consistency | OU-061 |
| Device Notification Shade | 1 | Notification | OU-073 |

## এখনো খোলা বাগ (23)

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
- **OU-058** · UI consistency / Layout · Banner Capsule Button Alignment · Path: Home
  Donation ও অন্যান্য ব্যানার ইমেজের ভেতরে থাকা ক্যাপসুল বাটনের টেক্সট ("Donate", "Learn more") এবং রাইট অ্যারো আইকনটি উল্লম্বভাবে মিডল অ্যালাইনড নয়, কিছুটা ওপরের দিকে শিফটেড মনে হচ্ছে। (ক্যাপসুলের ভেতরের টেক্সট ও আইকন প্রপারলি মিডল অ্যালাইন করতে হবে)।
- **OU-059** · UI consistency / Layout · Bottom Nav Icon & Label Alignment · Path: Home
  বটম নেভিগেশন বারের আইকনগুলোর সাইজ ইউনিফাইড মনে হচ্ছে না; বিশেষ করে "Quran" আইকনটি অন্যগুলোর তুলনায় ভিজ্যুয়ালি ছোট লাগছে এবং এর টেক্সট লেবেলটি বাকিগুলোর সাথে এক লাইনে না থেকে কিছুটা ওপরের দিকে ওঠা মনে হচ্ছে। (সবগুলো আইকনের ভিজ্যুয়াল ব্যালেন্স ও টেক্সট বেসলাইন অ্যালাইনমেন্ট ইউনিফাইড করতে হবে)।
- **OU-060** · UI consistency / Layout · Inconsistent Spacing & Gap · Path: Home -> More -> Collection
  অ্যাপ বার থেকে ব্যানার, ব্যানার থেকে ট্যাব বার, ট্যাব বার থেকে সার্চ বার এবং সার্চ বার থেকে ফোল্ডার লিস্টের মধ্যবর্তী ভার্টিক্যাল গ্যাপগুলো ইউনিফাইড নয়; ব্যানারের নিচের গ্যাপটি তুলনামূলক বেশি এবং ওপরের অংশ কম মনে হচ্ছে। (সব কম্পোনেন্টের মধ্যবর্তী প্যাডিং ও মার্জিন মিলিয়ে ইউনিফাইড স্পেসিং দিতে হবে)।
- **OU-061** · UI consistency / Layout · Three-Dot Menu & Card Padding · Path: Home -> Daily Ayah
  কার্ডের টপ-রাইটে থাকা Three-dot মেনু আইকনটি স্ক্রিনের বেশি কর্নারে চলে গেছে এবং বামের টেক্সট ("Aal-i-Imraan: 157") সহ ওপরের ও দুই পাশের প্যাডিং/গ্যাপ ইউনিফাইড লাগছে না। (Three-dot আইকন ও টেক্সটকে ভেতরের দিকে এনে কার্ডের চারপাশের প্যাডিং ও মার্জিন ইউনিফাইড করতে হবে)।
- **OU-062** · UI consistency / Layout · Excessive Bottom Scroll Spacing · Path: Home -> Quran
  সুরার তালিকা স্ক্রল করে একদম শেষে গেলে বটম নেভিগেশন বার বা Last Read বারের নিচে অতিরিক্ত খালি জায়গা (অস্বাভাবিক গ্যাপ) থেকে যাচ্ছে; একই সমস্যা Surah, Hizb, Juz এবং Page—সবগুলো ট্যাবেই বিদ্যমান। (লিস্টের নিচের অতিরিক্ত বটম প্যাডিং/স্ক্রল গ্যাপ কমিয়ে স্বাভাবিক করতে হবে)।
- **OU-063** · UI consistency / Layout · Empty State Layout & Alignment · Path: Home -> Hadith -> Downloaded
  হাদিসের 'Downloaded' ট্যাবে থাকা এম্পটি স্টেটের ("No downloaded books yet" আইকন, টেক্সট ও বাটন) লেআউট ও পজিশনিং ঠিক নেই। (এম্পটি স্টেটের কম্পোনেন্টগুলোর প্লেসমেন্ট ও স্পেসিং ঠিক করতে হবে)।
- **OU-064** · UI consistency / Layout · System Navigation Bar Background Color · Path: Home
  iOS ডিভাইসে নিচের System Navigation Bar / Home Indicator এরিয়ার ব্যাকগ্রাউন্ড কালার অ্যাপের থিম/কালারের সাথে সিঙ্ক হচ্ছে না (সাদা স্ট্রিপ দেখা যাচ্ছে), যা অ্যান্ড্রয়েডে প্রোপারলি ম্যাচ করছে। (iOS-এ নিচের সিস্টেম ন্যাভ বারের কালার অ্যাপের কালারের সাথে সিঙ্ক করতে হবে)।
- **OU-065** · UI consistency / Layout · Tablet Onboarding Layout · Path: App Launch -> Onboarding
  Tablet ভার্সনে Onboarding স্ক্রিনগুলো ঠিকঠাকভাবে কাজ করছে না এবং প্রোপারলি অপ্টিমাইজ করা হয়নি। (ট্যাবলেট স্ক্রিনের জন্য অনবোর্ডিং পেজগুলো ফিক্স করতে হবে)।
- **OU-066** · State / Logic / Interaction · Screen Auto-Rotation · Path: App Launch -> Onboarding
  Onboarding ফ্লো-এর কোনো পেজেই Auto-rotate কাজ করছে না, স্ক্রিন Portrait মোডে লক হয়ে থাকছে। (অনবোর্ডিং স্ক্রিনে অটো-রোটেশন কাজ করাতে হবে)।
- **OU-067** · Typography / Font · Date Text Line Wrapping · Path: Home
  Prayer Time Top Card-এর Date টেক্সট ("Monday, 4 Rajab") এক লাইনে আসার মতো স্পেস থাকা সত্ত্বেও জোর করে দুই লাইনে ব্রেক হয়ে যাচ্ছে। (Date টেক্সট এক লাইনে রাখতে হবে এবং কার্ডের কম্পোনেন্টগুলো সাইজ অনুযায়ী প্রোপারলি বড় করতে হবে)।
- **OU-068** · UI consistency / Layout · Donation Banner Card Width · Path: Home
  নিচের Donation / Advertisement Card-টির Width স্ক্রিনের অন্যান্য Card-এর সাথে মিলছে না (অন্যান্য কার্ডের তুলনায় উইডথ কম মনে হচ্ছে)। (Donation Card-এর Width বাকি Card-গুলোর সাথে মিলিয়ে Full-width ও প্রোপারলি অ্যালাইন করতে হবে)।
- **OU-069** · State / Logic / Interaction · Prayer Card Tappable Area · Path: Home -> Salah
  সালাহ ট্র্যাকিং লিস্টে পুরো Prayer Card-টিকেই Tappable করে রাখা হয়েছে, যার ফলে ভুলবশত যেকোনো জায়গায় টাচ লাগলেই ওয়াক্ত মার্ক বা আনমার্ক হয়ে যাচ্ছে। (পুরো কার্ড Tappable না রেখে শুধুমাত্র নির্দিষ্ট Radio Button-এ ট্যাপ করলেই যেন মার্ক/অন-অফ হয় সেই ব্যবস্থা করতে হবে)।
- **OU-070** · Notification / Reminder / Widget · Prayer Time Notification Missing · Path: Home -> Notification Center -> Prayer & reminders -> Prayer Alerts
  নির্ধারিত সময়ে সালাতের (Fajr) Prayer Time নোটিফিকেশন ডিভাইসে ট্রিগার হচ্ছে না।
- **OU-071** · UI consistency / Layout · Advertisement Banner Layout & Placement · Path: Home -> Main Menu -> Settings
  ট্যাবলেট স্ক্রিনে টপের Advertisement Banner-টি Full Width জুড়ে নেই, যার ফলে UI দেখতে দৃষ্টিকটু লাগছে। (ব্যানারটি Full Width করা অথবা স্ক্রিনের একদম Top-এ এত বড় ব্যানার না রেখে General Settings-এর উপরে/নিচে সুবিধাজনক পজিশনে relocate করা যেতে পারে)।
- **OU-072** · Notification / Reminder / Widget · Daily Reminder Notification Missing · Path: Home -> Notification Center -> Daily Reminder
  নির্দিষ্ট সময় সেট করে নোটিফিকেশন অন রাখার পরও নির্ধারিত সময়ে ডিভাইসে Daily Reminder নোটিফিকেশন আসছে না।
- **OU-073** · Notification / Reminder / Widget · Daily Reminder Tap Redirection · Path: Device Notification Shade -> Daily Reminder Notification
  Daily Reminder নোটিফিকেশনে ট্যাপ করলে কোনো নির্দিষ্ট পেইজ বা সংশ্লিষ্ট ফিচারে রিডাইরেক্ট না হয়ে শুধুমাত্র অ্যাপ ওপেন হচ্ছে; নোটিফিকেশনের নির্দিষ্ট কোনো Landing Action নেই।
- **OU-074** · State / Logic / Interaction · Durud Reminder Switch State Sync Issue · Path: Home -> Notification Center -> Prayer & reminders -> Durud Reminder -> Manage
  Notification Center লিস্ট স্ক্রিন থেকে Durud Reminder toggle switch অন করার পর 'Manage' স্ক্রিনে ঢুকলে দেখা যায় সুইচটি Off অবস্থায় রয়েছে (State ঠিকমতো Sync হচ্ছে না এবং আপডেট হতে অস্বাভাবিক দেরি হচ্ছে)। আবার Manage স্ক্রিনে switch অফ থাকা সত্ত্বেও ব্যাকগ্রাউন্ডে নোটিফিকেশন চলে আসে এবং বারবার টগল করলে "Could not update notification settings. Please try again" এরর দেখাচ্ছে।

## fixed বাগ, রিগ্রেশন চেকের জন্য (51)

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
- OU-028 · Ad Card Spacing & Width · Path: Home -> Main Menu -> Settings
- OU-029 · Card Border & Shadow · Path: Home -> Features -> Apps
- OU-030 · Top Chips Text Overflow & Layout Breaking · Path: Home -> Salah
- OU-031 · Week & Month Switcher Component · Path: Home -> Salah
- OU-032 · Notification Status Sync Issue · Path: Home -> Salah
- OU-033 · Daily Reminder Not Triggering · Path: Home -> Notification Center -> Settings
- OU-034 · Details Screen Background & Shadow · Path: Home -> Notification Center -> History -> Notification details
- OU-035 · History Empty State Design · Path: Home -> Notification Center -> History
- OU-036 · Modal Transition & Animation Flow · Path: Home -> Hijri Date Card -> Adjust
- OU-037 · Jump Card Content Alignment · Path: Home -> Quran
- OU-038 · Button Typography Inconsistency · Path: Home -> Quran -> Jump
- OU-039 · Mushaf Bottom Sheet Styling · Path: Home -> Quran -> Mushaf
- OU-040 · Button Shape Inconsistency · Path: Home -> Quran
- OU-041 · Mosque Background Image Alignment · Path: Home -> Top Card
- OU-042 · Date Hierarchy and Line Break · Path: Home -> Top Card
- OU-043 · Location Pill Padding and Icon Size · Path: Home -> App Bar -> Location Pill
- OU-044 · Location Pill Height and Uneven Spacing · Path: Home -> App Bar -> Location Pill
- OU-045 · Counter Box Background Color Contrast · Path: Home -> Ramadan Countdown
- OU-046 · Subtitle Multi-line & Text Clipping · Path: Home -> Features Grid
- OU-047 · Scroll Up Overflow / Limit · Path: Home -> Salah Tracker
- OU-048 · Button Text Length · Path: Home -> Notification Center
- OU-049 · Icon and Text Spacing in Grid Cards · Path: Home -> Quran / Hadith / Dua -> Quick Access Grid
- OU-050 · Donation Banner Top and Bottom Margin · Path: Home -> Settings
- OU-051 · Button Icon Contrast Level · Path: Home -> Features -> Apps
- OU-052 · Blank Grey Screen on Salah Page · Path: Home -> Features -> Salah
- OU-053 · SQLite Exception Crash on Navigation · Path: Home -> Quran / Hadith / Dua
- OU-054 · AM/PM in Prayer Time Card · Path: Home
- OU-055 · AM/PM in Prayer Time Card · Path: Home -> Calendar -> Islamic Calendar
- OU-056 · Date Typography & Text Size · Path: Home -> Calendar -> Islamic Calendar
- OU-057 · Bangla Date Inclusion · Path: Home -> Calendar -> Islamic Calendar
