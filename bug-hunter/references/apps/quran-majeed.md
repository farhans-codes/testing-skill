# Quran Majeed

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-09, 450টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

বাগ: **125** (fixed 111, open 11, dropped 3)

## ক্যাটাগরি অনুযায়ী

| ক্যাটাগরি | বাগ | open |
|---|---|---|
| Typography / Font | 57 | 1 |
| UI consistency / Layout | 21 | 4 |
| Offline / Empty state | 17 | 2 |
| Localization | 8 | 0 |
| Content / Copy / Product UX | 6 | 3 |
| Navigation / Scroll | 6 | 0 |
| State / Logic / Interaction | 5 | 1 |
| Audio / Video / Download | 4 | 0 |
| Loading / Performance | 1 | 0 |

## এই অ্যাপে যে প্যাটার্ন দেখা গেছে

**Typography / Font**

- একটা গ্লোবাল পরিবর্তনের পর পুরো অ্যাপ জুড়ে font ছোট হয়ে যায় (App Bar title, search placeholder, bottom sheet, card title, empty state সব একসাথে)। ২০২৬-১১-২৫-এর এক ব্যাচেই ৫৪টা বাগ। (QM-072…QM-125)
- Font setting-এ যে মান সিলেক্ট করা (17pt), আসল টেক্সট তার চেয়ে ছোট রেন্ডার হয়। (QM-079, QM-104)
- Title আর subtitle-এর hierarchy উল্টে যায়: title ছোট, subtitle সমান বা বড়। (QM-086, QM-092)
- একই ধরনের কনটেন্টে ভিন্ন font size বা weight (এক সূরা ছোট, আরেকটা বড়; শেষ লাইন বেশি bold)। (QM-055, QM-056)
- English locale-এ টেক্সট অন্য ভাষার চেয়েও ছোট দেখায়। (QM-070)
- টেক্সট এত ছোট যে পড়া যায় না ("আরও দেখুন", morphological description)। (QM-114)

**UI consistency / Layout**

- একই component স্ক্রিনভেদে আলাদা ডিজাইনে (download icon/progress/delete dialog, button shape, icon style, header card)। (QM-012, QM-017, QM-040, QM-041)
- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (QM-013)
- FAB, dropdown menu বা selected card-এ অতিরিক্ত shadow। (QM-014, QM-039)
- টেক্সট overflow, clipping বা অনাকাঙ্ক্ষিত ellipsis (লম্বা নাম, তারিখ, button label, footnote, zoom করা কনটেন্ট)। (QM-020, QM-060)
- ছোট স্ক্রিনে layout ভাঙে। (QM-036)
- grid/card-এর alignment, কলাম সংখ্যা বা height অসঙ্গত; label গায়ে গায়ে লেগে থাকে। (QM-011, QM-037, QM-045, QM-052, QM-068)
- dialog/bottom sheet অগোছালো: spacing, অপ্রয়োজনীয় তথ্য বা বার। (QM-006, QM-016, QM-029)
- স্থির মাপের badge-এ বড় সংখ্যা ফিট হয় না; badge আগের ডিজাইনের চেয়ে বড়/ছোট। (QM-008)
- স্পর্শ করলে কী সিলেক্ট হচ্ছে তার ভিজুয়াল feedback নেই। (QM-063)

**Offline / Empty state**

- অফলাইনে শুধু generic "Failed to load / Could not load" + Retry; কারণ (ইন্টারনেট নেই) বলা হয় না, illustration নেই। (QM-003, QM-009, QM-028, QM-034)
- লিস্টের প্রতিটা item-এ (প্রতি আয়াতে) একই error + Retry বারবার দেখায়। (QM-022, QM-025, QM-034)
- ভুল কারণ দেখায়: আসলে ইন্টারনেট দরকার, কিন্তু মেসেজ বলে "ডাটাবেস নেই" বা শুধু ডেটাবেজ ডাউনলোডের কথা। (QM-026, QM-049…QM-051, QM-053)
- Empty/download-required state খালি বা খারাপ icon সহ, illustration ছাড়া। (QM-019, QM-048, QM-050, QM-051, QM-053)
- ক্যাশ বা ডাউনলোড করা ডেটা থাকা সত্ত্বেও অফলাইনে ব্যবহার হয় না (লিস্ট খালি, online preview-তে আটকে)। (QM-023)
- অফলাইন error দেখানোর মাধ্যম স্ক্রিনভেদে আলাদা (কোথাও Toast, কোথাও inline লাল টেক্সট, কোথাও আলাদা error স্ক্রিনে নিয়ে যায়)। (QM-054)
- অফলাইনে download দিলে চুপচাপ queue-তে থেকে loader ঘোরে, অ্যাপ বন্ধ করলে queue হারায়। (QM-047)
- Bottom sheet/ছোট জায়গায় offline warning টেক্সট ছোট আর Retry অনেক নিচে। (QM-021)

**Localization**

- অ-ইংরেজি মোডে কিছু লেখা English-এ থেকে যায়: Toast, push notification, chart-এর মাসের নাম, ডেটা থেকে আসা নাম (translator)। (QM-044, QM-064…QM-067)
- লম্বা অনুবাদে layout ভাঙে: German শব্দ tab/button-এ overflow, বাংলা সপ্তাহের নামে line break। (QM-001, QM-002)
- সময় ডিভাইসের সেটিং না মেনে ২৪-ঘণ্টা ফরম্যাটে। (QM-069)

**Navigation / Scroll**

- অ্যাপ terminated অবস্থায় notification ট্যাপ করলে আগে home লোড হয়, তারপর redirect। (QM-042)
- বড় লিস্টে scroller লাফায়; alphabet scroller ভুল জায়গায় থামে, heading কাটে। (QM-043, QM-062)
- double-back-to-exit-এর সময়সীমা Toast-এর দৃশ্যমানতার সাথে মেলে না। (QM-046)
- page transition অন্য পেজগুলোর সাথে অসঙ্গত (Flash বনাম Slide)। (QM-057)
- সরাসরি পেজে না নিয়ে মাঝখানে বড় bottom sheet। (QM-058)

**Content / Copy / Product UX**

- ডেটাবেজের কনটেন্টে বানান/শব্দ ভুল। (QM-024)
- লেখার যতিচিহ্ন/spacing: Toast-এর শেষে বাড়তি ডট, ড্যাশ আর উৎসের মাঝে space নেই। (QM-007)
- একই ফিচারের নাম দুই জায়গায় দুই রকম, ফিচার duplicate। (QM-018)
- অপ্রয়োজনীয় উপাদান: footer টেক্সট, সাধারণ ফিচারে tutorial overlay। (QM-071)
- ফাঁকা জায়গা বা ফিচারের ভুল অবস্থান; টেস্টিং-এর জন্য developer options নেই। (QM-005, QM-061)

**State / Logic / Interaction**

- দুটো আলাদা UI state একে অপরকে প্রভাবিত করে (See More আর Tap to expand)। (QM-035)
- dismiss/close সাথে সাথে কাজ করে না, পেজ ঘুরে এলে তবে অদৃশ্য। (QM-010, QM-027)
- input validation নেই (নামের character limit)। (QM-059)
- Select All সব কিছু সিলেক্ট করে না, বিভ্রান্তিকর। (QM-015)

**Audio / Video / Download**

- কিছু item-এর download ব্যর্থ হয়, শুধু Toast দেখায়। (QM-030)
- পেজ বা অ্যাপ ছাড়লে bulk download থেমে যায়। (dropped: আপাতত করা হবে না) (QM-031)
- ডাউনলোড করা অডিও অফলাইনে চলে না, ডাউনলোড করা ক্বারীতে fallback নেই। (dropped) (QM-032, QM-033)

**Loading / Performance**

- দেরিতে আসা কনটেন্ট (translation, header image) ঝাঁকুনি দিয়ে layout সরায়। (QM-038)

## স্ক্রিন/এলাকা অনুযায়ী বাগ

Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।

| এলাকা | বাগ | ক্যাটাগরি | id |
|---|---|---|---|
| Surah | 27 | Typography, Offline, Audio | QM-003, QM-008, QM-009, QM-021…QM-025, QM-032, QM-033, QM-035, QM-038, QM-047…QM-049, QM-096, QM-103…QM-110, QM-113…QM-115 |
| Drawer | 17 | Typography | QM-076…QM-081, QM-084…QM-089, QM-091…QM-095 |
| Bottom Navigation | 10 | Typography | QM-116…QM-125 |
| Quran | 9 | Offline, Typography, Content | QM-021…QM-025, QM-043, QM-113…QM-115 |
| Profile | 8 | Typography, UI consistency | QM-037, QM-039, QM-120…QM-125 |
| Surah Reading Page | 8 | Typography | QM-103…QM-110 |
| Download Manager | 7 | UI consistency, Audio, State | QM-012…QM-015, QM-030, QM-031, QM-081 |
| Main Menu | 7 | Localization, Audio, Offline | QM-028…QM-031, QM-064…QM-066 |
| Side Menu | 6 | UI consistency, State, Content | QM-006, QM-012…QM-015, QM-018 |
| Collection | 6 | Typography, State | QM-010, QM-027, QM-116…QM-119 |
| Detail Page | 6 | Offline, Content, Loading | QM-021…QM-025, QM-038 |
| Settings | 5 | Localization, Typography | QM-064…QM-066, QM-078, QM-079 |
| Tafseer | 4 | Offline, Typography | QM-003, QM-009, QM-108, QM-109 |
| Home | 4 | Content, UI consistency, Navigation | QM-005, QM-017, QM-046, QM-070 |
| Bookmark | 4 | Typography, State | QM-010, QM-116…QM-118 |
| Word Details Bottom Sheet | 4 | Typography, Offline | QM-021, QM-113…QM-115 |
| Onboarding | 4 | Typography | QM-072…QM-075 |
| Tafseer List | 4 | Typography | QM-084…QM-087 |
| Prayer Times | 3 | UI consistency, Localization | QM-006, QM-029, QM-069 |
| Monthly Calendar | 3 | UI consistency | QM-011, QM-036, QM-068 |
| Quick Tools | 3 | Typography, Offline | QM-025, QM-104, QM-106 |
| Daily Ayah | 3 | Typography, Offline | QM-028, QM-082, QM-083 |
| Audio Settings | 3 | Audio, Typography | QM-032, QM-033, QM-105 |
| Topics | 3 | Typography, Offline | QM-034, QM-111, QM-112 |
| কাজের ডিটেইলস | 3 | Localization, UI consistency, Navigation | QM-044, QM-045, QM-057 |
| Click for More | 3 | Typography | QM-113…QM-115 |
| Calendar | 2 | UI consistency | QM-004, QM-011 |
| Quranic Duas | 2 | Offline, Typography | QM-019, QM-099 |
| Mushaf View | 2 | UI consistency, Offline | QM-020, QM-023 |
| Translation | 2 | Offline, Localization | QM-022, QM-064 |
| Quran Search | 2 | Offline, Typography | QM-026, QM-090 |
| Audio Download Manager | 2 | Audio | QM-030, QM-031 |
| Surah Detail | 2 | Audio | QM-032, QM-033 |
| Side Drawer | 2 | UI consistency | QM-040, QM-041 |
| তাফসীর | 2 | Offline | QM-048, QM-049 |
| নুযূল | 2 | Offline, UI consistency | QM-051, QM-052 |
| টেক্সট মুসহাফ | 2 | Typography | QM-055, QM-056 |
| প্রোফাইল | 2 | Navigation | QM-057, QM-058 |
| মুখস্থ করুন | 2 | State, UI consistency | QM-059, QM-060 |
| বিষয় | 2 | Navigation, UI consistency | QM-062, QM-063 |
| বিষয়ভিত্তিক কুরআন | 2 | Navigation, UI consistency | QM-062, QM-063 |
| Notification Settings | 2 | Localization | QM-065, QM-066 |
| Font Settings | 2 | Typography | QM-079, QM-104 |
| Translation List | 2 | Typography | QM-088, QM-089 |
| Our Project | 2 | Typography | QM-091, QM-092 |
| Info | 2 | Typography | QM-100, QM-101 |
| Bottom Navigation Bar | 1 | Localization | QM-001 |
| Profil | 1 | Localization | QM-002 |
| Surah List | 1 | Content | QM-007 |
| Search | 1 | UI consistency | QM-016 |
| Mushaf | 1 | UI consistency | QM-020 |
| Drawer Menu | 1 | UI consistency | QM-036 |
| System Notification | 1 | Navigation | QM-042 |
| দোয়াসমূহ | 1 | Offline | QM-050 |
| তথ্য | 1 | Offline | QM-053 |
| ডাউনলোড ম্যানেজার | 1 | Offline | QM-054 |
| Navigation Drawer | 1 | Content | QM-061 |
| Notification Panel | 1 | Localization | QM-067 |
| Last Read | 1 | Content | QM-071 |
| Hafezi | 1 | Typography | QM-097 |
| Jump | 1 | Typography | QM-098 |
| Duas | 1 | Typography | QM-099 |
| Quick Access (+ Icon) | 1 | Typography | QM-102 |

## এখনো খোলা বাগ (11)

Notion-এ এখনো টিক পড়েনি (তালিকা bugs.json তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে)। ডুপ্লিকেট আর "আগে থেকে জানা" অংশের জন্য; নিয়ম SKILL.md-এ।

- **QM-003** · Offline / Empty state · Offline Error State & Message · Path: Home -> Surah -> Al-Faatiha -> Tafseer
  অফলাইনে শুধু generic "Failed to load tafseer" + Retry, কারণ বোঝানো হচ্ছে না।
- **QM-004** · UI consistency / Layout · Calendar Layout & UI · Path: Home -> Calendar
  Monthly Calendar UI প্রপারলি আসছে না, লেআউট ও কার্ড অর্ডার উল্টাপাল্টা।
- **QM-005** · Content / Copy / Product UX · Empty Grid Slots Utilization · Path: Home
  ফিচার গ্রিডের নিচে দুটি স্লট খালি।
- **QM-006** · UI consistency / Layout · Warning & Details Bottom Sheet UI · Path: Home -> Side Menu -> Prayer Times -> See details
  ওয়ার্নিং সেকশন ও See details Bottom Sheet UI অগোছালো।
- **QM-007** · Content / Copy / Product UX · Offline Toast Message Dot · Path: Home -> Surah List
  অফলাইনে সূরা ট্যাপে Toast ("Turn on the internet to read this section.") শেষে অপ্রয়োজনীয় ডট।
- **QM-008** · UI consistency / Layout · Ayah Number Badge Size · Path: Home -> Surah -> Surah Detail Page
  আয়াত circular badge/number আগের চেয়ে বড়।
- **QM-009** · Offline / Empty state · Offline Tafseer Empty State / Redirection · Path: Home -> Surah -> Ayah -> Tafseer
  অফলাইনে unstyled Failed to load/Retry broken UI।
- **QM-010** · State / Logic / Interaction · Sync Banner Close Button Unresponsive · Path: Home -> Collection -> Bookmark
  Sync With Google ব্যানারের X ট্যাপে সাথে সাথে dismiss হয় না, ডিলে।
- **QM-011** · UI consistency / Layout · Prayer Times Grid Inconsistency · Path: Home -> Calendar -> Monthly Calendar
  Prayer time card ও time slot-এ খালি/অসমঞ্জস সেল, লেআউট inconsistent।
- **QM-056** · Typography / Font · Last Line Congestion & Boldness · Path: টেক্সট মুসহাফ
  প্রতি পেজের শেষ লাইন congested ও বেশি bold।
- **QM-071** · Content / Copy / Product UX · No More Ayah Footer Text · Path: Home -> Last Read
  "No More Ayah" টেক্সট দৃষ্টিকটু। (note: eta thak)

## fixed বাগ, রিগ্রেশন চেকের জন্য (111)

নতুন পাওয়া বাগ এগুলোর কোনোটার সাথে মিললে সেটা সম্ভাব্য রিগ্রেশন (`রিগ্রেশন?: <id>`)। এক লাইনে title আর Path।

- QM-001 · Memorization Tab Label Text Overflow · Path: Home -> Bottom Navigation Bar
- QM-002 · Details Action Button Overflow · Path: Home -> Profil
- QM-012 · UI Inconsistency in Download Components · Path: Home -> Side Menu -> Download Manager
- QM-013 · Unwanted Ripple Effect · Path: Home -> Side Menu -> Download Manager
- QM-014 · Excessive Shadow on Download FAB · Path: Home -> Side Menu -> Download Manager
- QM-015 · Confusing Select All Action · Path: Home -> Side Menu -> Download Manager
- QM-016 · Download Database Dialog UI · Path: Home -> Search
- QM-017 · Inconsistent Icon Style · Path: Home
- QM-018 · Duplicate Items & Inconsistent Naming · Path: Home -> Side Menu / Home Grid
- QM-019 · Empty Download State UI & Illustration · Path: Home -> Quranic Duas
- QM-020 · Zoom Content Overflow into App Bar · Path: Home -> Mushaf -> 15 Line Hafezi Quran -> Mushaf View
- QM-021 · Word Meaning Bottom Sheet Offline Error State · Path: Home -> Quran -> Surah -> Detail Page -> Word Details Bottom Sheet
- QM-022 · Translation Offline Warning UI · Path: Home -> Quran -> Surah -> Detail Page -> Translation
- QM-023 · Mushaf Offline Loading Freeze · Path: Home -> Quran -> Surah -> Detail Page -> Mushaf View
- QM-024 · Surah Al-A'raaf Verse 1 Bangla Spelling Error · Path: Home -> Quran -> Surah -> Detail Page
- QM-025 · Word by Word & Tafseer Offline Error Presentation · Path: Home -> Quran -> Surah -> Detail Page -> Quick Tools
- QM-026 · Database Download Pop-up Message · Path: Home -> Quran Search
- QM-027 · Sync With Google Notice Dismiss Bug · Path: Home -> Collection
- QM-028 · Daily Ayah Offline Display State · Path: Home -> Main Menu -> Daily Ayah
- QM-029 · Prayer Times Detailed Timing Modal UI · Path: Home -> Main Menu -> Prayer Times -> See Details
- QM-030 · Audio Download Failure Issue · Path: Home -> Main Menu -> Download Manager -> Audio Download Manager
- QM-034 · Offline Error State & Retry UI · Path: Home -> Topics / Subjectwise Quran -> Subject Detail
- QM-035 · Independent Expand/Collapse Behavior · Path: Home -> Surah -> Grammar Page
- QM-036 · Small Screen UI & Text Adaptiveness · Path: Home -> Drawer Menu -> Monthly Calendar
- QM-037 · Progress Metric Cards Grid Alignment · Path: Home -> Profile
- QM-038 · Translation Loading & Rendering Optimization · Path: Home -> Surah -> Detail Page
- QM-039 · Dropdown Menu Shadow · Path: Home -> Profile -> Top-right Menu
- QM-040 · Download Manager Icon Inconsistency · Path: Home -> Side Drawer
- QM-041 · Footer Social Icon Style Mismatch · Path: Home -> Side Drawer
- QM-042 · Cold Start Notification Redirection Flow · Path: System Notification -> Daily Ayah Page
- QM-043 · Page Scroller Jumping Issue · Path: Home -> Quran -> Surah Details
- QM-044 · Yearly Overview Month Labels Localization · Path: Home -> কাজের ডিটেইলস
- QM-045 · Month Labels Spacing & Overlap · Path: Home -> কাজের ডিটেইলস
- QM-046 · Double Back Press Exit Logic · Path: Home
- QM-047 · Offline Download Queue / Stack Behavior · Path: Home -> Surah -> অনুবাদ
- QM-048 · Empty State Icon · Path: Home -> Surah -> তাফসীর
- QM-049 · Offline / Missing Database Message · Path: Home -> Surah -> তাফসীর
- QM-050 · Empty State Icon & Offline Message · Path: Home -> দোয়াসমূহ -> কুরআনিক দোয়া
- QM-051 · Empty State Icon & Offline Message · Path: Home -> নুযূল -> শানে নুযূল
- QM-052 · Top Card Height · Path: Home -> নুযূল -> ইয়াসীন -> আয়াত ১২
- QM-053 · Empty State Icon & Offline Message · Path: Home -> তথ্য -> কুরআনের তথ্য
- QM-054 · Offline Download Error Indicator · Path: ডাউনলোড ম্যানেজার
- QM-055 · Font Size Inconsistency · Path: টেক্সট মুসহাফ
- QM-057 · Page Transition Animation · Path: প্রোফাইল -> বিস্তারিত দেখুন -> কাজের ডিটেইলস
- QM-058 · Memorization Progress Navigation & Bottom Sheet · Path: প্রোফাইল -> মুখস্থের প্রগ্রেস -> মুখস্থের প্রগ্রেস দেখুন
- QM-059 · Plan Name Character Limit · Path: মুখস্থ করুন -> + (মেমোরাইজেশন প্ল্যানার Bottom Sheet)
- QM-060 · Long Plan Name UI Overflow · Path: মুখস্থ করুন -> মেমোরাইজেশন
- QM-061 · Missing Developer Options · Path: হোম -> Navigation Drawer
- QM-062 · Alphabet Scroller State & Heading Clipping · Path: বিষয় -> বিষয়ভিত্তিক কুরআন
- QM-063 · Alphabet Scroller Touch Highlight Style · Path: বিষয় -> বিষয়ভিত্তিক কুরআন
- QM-064 · Translator Names & Subtitles Localization · Path: Main Menu -> Settings -> General Settings -> Translation
- QM-065 · Notification Enabled Toast Localization · Path: Main Menu -> Settings -> Notification Settings
- QM-066 · Daily Notification Localization · Path: Main Menu -> Settings -> Notification Settings -> Daily Notification
- QM-067 · Memorization Reminder Notification Localization · Path: Notification Panel -> Memorization Reminder
- QM-068 · Current Month & Current Year Pill Placement · Path: Monthly Calendar -> Select Month / Select Year
- QM-069 · Prayer Times 24-Hour Format Display · Path: Prayer Times
- QM-070 · App Bar Title & Slider Text Font Size · Path: Home
- QM-072 · Typography / Font Size - Onboarding Screen 1 · Path: Onboarding -> Step 1
- QM-073 · Typography / Font Size - Notification Permission Screen · Path: Onboarding -> Step 2
- QM-074 · Typography / Font Size - Language Selection Screen · Path: Onboarding -> Step 3 (Select Language)
- QM-075 · Typography / Font Size - App Optimization Screen · Path: Onboarding -> Loading Screen
- QM-076 · Header Title Font Size · Path: Home -> Drawer
- QM-077 · Menu Item Typography · Path: Home -> Drawer
- QM-078 · App Bar Title & List Typography · Path: Home -> Drawer -> Settings
- QM-079 · Translation Preview Font Size · Path: Home -> Drawer -> Settings -> Font Settings
- QM-080 · App Bar Title Font Size · Path: Home -> Drawer -> Sadaqah Jariah
- QM-081 · App Bar Title Font Size · Path: Home -> Drawer -> Download Manager
- QM-082 · App Bar Title Font Size · Path: Home -> Daily Ayah
- QM-083 · Bottom Sheet Typography & Spacing · Path: Home -> Daily Ayah -> More Options (Bottom Sheet)
- QM-084 · App Bar Title & Search Placeholder Size · Path: Home -> Drawer -> Tafseer List
- QM-085 · Downloaded Card Title Typography · Path: Home -> Drawer -> Tafseer List
- QM-086 · Tafseer Card Title vs Subtitle Hierarchy · Path: Home -> Drawer -> Tafseer List
- QM-087 · Language Section Header Typography · Path: Home -> Drawer -> Tafseer List
- QM-088 · App Bar & Search Placeholder Font Size · Path: Home -> Drawer -> Translation List
- QM-089 · Translation Item Typography · Path: Home -> Drawer -> Translation List
- QM-090 · Search Dialog Typography · Path: Home -> Quran Search
- QM-091 · App Bar Title & Icon Size · Path: Home -> Drawer -> Our Project
- QM-092 · Project Card Typography Hierarchy · Path: Home -> Drawer -> Our Project
- QM-093 · Overall Typography Size · Path: Home -> Drawer -> Privacy Policy
- QM-094 · App Bar & Body Typography · Path: Home -> Drawer -> Report a Bug
- QM-095 · Sub-pages Typography Inconsistency · Path: Home -> Drawer -> About Us / About Tafseer
- QM-096 · Surah List Font Size · Path: Home -> Surah
- QM-097 · Mushaf Bottom Sheet Font Size · Path: Home -> Hafezi / Nurani
- QM-098 · Jump To Ayah Font Scaling · Path: Home -> Jump
- QM-099 · Quranic Duas Text Size · Path: Home -> Duas -> Quranic Duas
- QM-100 · Download Icon Size · Path: Home -> Info
- QM-101 · Quran Info List Font Size · Path: Home -> Info
- QM-102 · Select For Quick Access Text Size · Path: Home -> Quick Access (+ Icon)
- QM-103 · Surah View Header Text Size · Path: Home -> Surah -> Surah Reading Page
- QM-104 · Translation Font Scaling Inconsistency · Path: Home -> Surah -> Surah Reading Page -> Quick Tools -> Font Settings
- QM-105 · Audio Settings Bottom Sheet Font Size · Path: Home -> Surah -> Surah Reading Page -> Audio Settings
- QM-106 · Quick Tools Drawer Text Size · Path: Home -> Surah -> Surah Reading Page -> Quick Tools
- QM-107 · Copy Ayah Bottom Sheet Font Size · Path: Home -> Surah -> Surah Reading Page -> Copy Ayah
- QM-108 · Tafseer Detail Text Size · Path: Home -> Surah -> Surah Reading Page -> Tafseer
- QM-109 · Tafseer Selection Page Font Size · Path: Home -> Surah -> Surah Reading Page -> Tafseer -> Add More
- QM-110 · Word By Word Bottom Sheet Font Size · Path: Home -> Surah -> Surah Reading Page -> Word by Word
- QM-111 · Subjectwise Quran List Font Size · Path: Home -> Topics
- QM-112 · Topic Detail App Bar Title Size · Path: Home -> Topics -> Topic Detail Page
- QM-113 · App Bar Font Size · Path: Home -> Quran -> Surah -> Word Details Bottom Sheet -> Click for More
- QM-114 · Morphological Description Text Size · Path: Home -> Quran -> Surah -> Word Details Bottom Sheet -> Click for More
- QM-115 · Root Word List Typography · Path: Home -> Quran -> Surah -> Word Details Bottom Sheet -> Click for More
- QM-116 · App Bar & Search Input Typography · Path: Home -> Bottom Navigation -> Collection -> Bookmark
- QM-117 · Sort Bottom Sheet Typography · Path: Home -> Bottom Navigation -> Collection -> Bookmark -> Sort Button
- QM-118 · Import/Export Bottom Sheet Typography · Path: Home -> Bottom Navigation -> Collection -> Bookmark -> Import/Export Button
- QM-119 · Empty State Typography in Pin & Note · Path: Home -> Bottom Navigation -> Collection -> Pin / Note
- QM-120 · App Bar Font Size · Path: Home -> Bottom Navigation -> Profile
- QM-121 · Login Card Typography · Path: Home -> Bottom Navigation -> Profile
- QM-122 · Top-right Menu Typography · Path: Home -> Bottom Navigation -> Profile -> Three-dot Menu
- QM-123 · Lifetime Activity Header Size · Path: Home -> Bottom Navigation -> Profile
- QM-124 · Average Stats Typography & Action Alignment · Path: Home -> Bottom Navigation -> Profile
- QM-125 · Memorization Progress Card Typography · Path: Home -> Bottom Navigation -> Profile

## বাদ দেওয়া (3)

টিম সিদ্ধান্ত নিয়ে এগুলো আপাতত করছে না। পেলে বাগ হিসেবে নয়, "জানা সীমাবদ্ধতা" হিসেবে উল্লেখ করুন।

- QM-031 · Audio Download Interruption on Background / Page Exit
- QM-032 · Downloaded Audio Offline Playback Issue
- QM-033 · Default Reciter Fallback in Offline
