# Dua & Ruqyah

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-09, 450টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

বাগ: **38** (fixed 22, open 16)

## ক্যাটাগরি অনুযায়ী

| ক্যাটাগরি | বাগ | open |
|---|---|---|
| UI consistency / Layout | 13 | 4 |
| Audio / Video / Download | 7 | 1 |
| State / Logic / Interaction | 6 | 5 |
| Offline / Empty state | 4 | 3 |
| Content / Copy / Product UX | 3 | 1 |
| Loading / Performance | 2 | 0 |
| Navigation / Scroll | 2 | 2 |
| Notification / Reminder / Widget | 1 | 0 |

## এই অ্যাপে যে প্যাটার্ন দেখা গেছে

**UI consistency / Layout**

- একই component স্ক্রিনভেদে আলাদা ডিজাইনে (download icon/progress/delete dialog, button shape, icon style, header card)। (DR-021, DR-036)
- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (DR-009, DR-031)
- FAB, dropdown menu বা selected card-এ অতিরিক্ত shadow। (DR-007)
- টেক্সট overflow, clipping বা অনাকাঙ্ক্ষিত ellipsis (লম্বা নাম, তারিখ, button label, footnote, zoom করা কনটেন্ট)। (DR-016, DR-022, DR-029)
- ছোট স্ক্রিনে layout ভাঙে। (DR-016)
- ভিজুয়াল asset নেই বা ব্যাকগ্রাউন্ডে মিশে যায় (flag নেই, সাদা flag-এ border নেই)। (DR-003, DR-006…DR-008)
- platform-এর default widget-এর অব্যবহৃত অংশ বা ভুল দিকের icon থেকে যায়। (DR-012, DR-014)

**Audio / Video / Download**

- অডিও চলে না, generic "Unable to play audio"; ইন্টারনেট ফিরলেও পেজ না ছাড়া পর্যন্ত চলে না। (DR-005, DR-038)
- rotate/fullscreen করলে ভিডিও pause হয়ে শুরু থেকে চলে; subtitle জোর করে চালু। (DR-018, DR-019)
- download অগ্রগতি: শুধু spinner (শতাংশ/pause নেই), বা indicator অত্যন্ত ছোট। (DR-030)
- সব ডাউনলোড শেষ হওয়ার পরও download বাটন আবার কাজ করে। (DR-032)
- background player-এর notification/lock screen UI: icon ফাঁকা, stop বাটন অর্থহীন, বাড়তি label। (DR-010)

**State / Logic / Interaction**

- feature-এর default অবস্থা ভুল: প্রথমে কাজ করে না, setting একবার toggle করলে করে; বা অকারণে চালু থাকে। (DR-011)
- ভুল item-এর ডেটা: কপি করলে অন্য দোয়ার টেক্সট; ভাষা সিলেক্ট হয় না বা ভুল কনটেন্ট দেখায়। (DR-025)
- কাজ শেষ হওয়ার আগেই success Toast। (DR-024)
- একই কাজের দুটো control দুটোই navigate করায়; একসাথে দুটো popup। (DR-001)
- online থাকা সত্ত্বেও কনটেন্ট লোড হয় না, empty state দেখায়; release mode-এ স্ক্রিন পুরো ফাঁকা। (DR-002)
- জটিল layout-এ (Word by Word) টেক্সট সিলেক্ট/কপি এলোমেলো। (DR-023)

**Offline / Empty state**

- Empty/download-required state খালি বা খারাপ icon সহ, illustration ছাড়া। (DR-035)
- ইন্টারনেট ছাড়া প্রথমবার অ্যাপ খুললে home বা মূল মডিউল ফাঁকা। (DR-035, DR-037)
- ক্যাশ বা ডাউনলোড করা ডেটা থাকা সত্ত্বেও অফলাইনে ব্যবহার হয় না (লিস্ট খালি, online preview-তে আটকে)। (DR-033)
- অফলাইন error দেখানোর মাধ্যম স্ক্রিনভেদে আলাদা (কোথাও Toast, কোথাও inline লাল টেক্সট, কোথাও আলাদা error স্ক্রিনে নিয়ে যায়)। (DR-026)

**Content / Copy / Product UX**

- label অকারণে লম্বা। (DR-004, DR-017)
- ফাঁকা জায়গা বা ফিচারের ভুল অবস্থান; টেস্টিং-এর জন্য developer options নেই। (DR-028)

**Loading / Performance**

- shimmer-এর বদলে default spinner/টেক্সট loader; skeleton আসল layout-এর সাথে মেলে না। (DR-027, DR-015)

**Navigation / Scroll**

- দ্রুত একাধিক ট্যাপে একই পেজ stack-এ একাধিকবার push হয়। (DR-034)
- লম্বা লিস্টে scroll indicator নেই; scroll-এ App Bar hide হওয়া বন্ধ (রিগ্রেশন)। (DR-020)

**Notification / Reminder / Widget**

- notification tray-তে অ্যাপ icon ভুল রঙে। (DR-013)

## স্ক্রিন/এলাকা অনুযায়ী বাগ

Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।

| এলাকা | বাগ | ক্যাটাগরি | id |
|---|---|---|---|
| Dua | 9 | State, UI consistency, Audio | DR-011…DR-014, DR-018, DR-019, DR-023…DR-025 |
| Salah | 4 | Content, Loading, UI consistency | DR-004, DR-015…DR-017 |
| Settings | 4 | UI consistency, State | DR-006, DR-008, DR-009, DR-023 |
| অডিও | 4 | UI consistency, Audio | DR-029…DR-032 |
| সকাল-সন্ধ্যার জিকর | 4 | UI consistency, Audio | DR-029…DR-032 |
| Onboarding | 3 | UI consistency, Navigation | DR-003, DR-007, DR-020 |
| Dua & Ruqyah | 3 | Audio, Offline | DR-010, DR-037, DR-038 |
| Download All | 3 | Audio, UI consistency | DR-030…DR-032 |
| Prayer | 2 | State, Loading | DR-001, DR-015 |
| Location Permission | 2 | State, UI consistency | DR-001, DR-036 |
| Language Selection | 2 | UI consistency, Navigation | DR-003, DR-020 |
| Ruqyah | 2 | Audio | DR-005, DR-038 |
| Ruqyah Audio | 2 | Audio | DR-005, DR-010 |
| App Language | 2 | UI consistency | DR-006, DR-008 |
| Set Notification Time | 2 | UI consistency | DR-009, DR-012 |
| Dua Details | 2 | UI consistency | DR-012, DR-014 |
| Options | 2 | UI consistency | DR-012, DR-014 |
| Scheduler | 2 | UI consistency, Notification | DR-012, DR-013 |
| Dua Video | 2 | Audio | DR-018, DR-019 |
| Video Details | 2 | Audio | DR-018, DR-019 |
| Chapter List | 2 | Offline | DR-026, DR-033 |
| বই | 2 | Offline, Navigation | DR-033, DR-034 |
| Push Notification (Tap) | 1 | State | DR-002 |
| Drawer Menu | 1 | UI consistency | DR-021 |
| Daily Dua Slider | 1 | UI consistency | DR-022 |
| দোয়ার গুরুত্ব | 1 | Offline | DR-026 |
| সব দোয়া | 1 | Loading | DR-027 |
| Drawer | 1 | Content | DR-028 |
| Home Screen | 1 | Offline | DR-035 |
| ক্যালেন্ডার | 1 | UI consistency | DR-036 |

## এখনো খোলা বাগ (16)

Notion-এ এখনো টিক পড়েনি (তালিকা bugs.json তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে)। ডুপ্লিকেট আর "আগে থেকে জানা" অংশের জন্য; নিয়ম SKILL.md-এ।

- **DR-001** · State / Logic / Interaction · Android - Onboarding Screen/Bottom Sheet · Path: Home -> Prayer -> Location Permission
  'Location' Toggle এবং 'Continue' Button উভয়টিতে ক্লিক করলেই অটোমেটিকভাবে পরবর্তী স্ক্রিনে (Next Page) চলে যাচ্ছে, যা লজিক্যাল নয়।
- **DR-002** · State / Logic / Interaction · Android - Content Loading/Empty State · Path: Push Notification (Tap) -> Daily Dua Page / Home -> Sidebar Menu -> Daily Dua
  Daily Notification-এ ক্লিক করে বা মেন্যু থেকে Daily Dua পেজে গেলে কোনো দুয়া লোড হচ্ছে না; শুধু Empty State ("Keine Dua verfügbar") শো করছে। Force Close করে পুনরায় ওপেন করার পরও একই সমস্যা।
- **DR-003** · UI consistency / Layout · Language Flags Missing · Path: Onboarding -> Language Selection
  অনেকগুলো Language অ্যাড করা থাকলেও শুধুমাত্র English এবং Bangla-র জন্য Flag শো করছে।
- **DR-004** · Content / Copy / Product UX · Location Chip Text · Path: Home -> Salah
  Location Chip-এ "Dhaka, Bangladesh" শো করছে।
- **DR-005** · Audio / Video / Download · Audio Playback Issue · Path: Home -> Ruqyah -> Ruqyah Audio
  Ruqyah-র Audio প্লে হচ্ছে না এবং "Unable to play audio. Please try again." এরর শো করছে।
- **DR-006** · UI consistency / Layout · Language Flags Missing · Path: Home -> Settings -> App Language
  Settings-এর Language Selection পেজেও English ও Bangla ছাড়া অন্য কোনো Language-এর পাশে Flag শো করছে না।
- **DR-020** · Navigation / Scroll · Scrollbar / Scroll Indicator Missing · Path: Onboarding -> Language Selection
  বড় লিস্টে নিচে আরও ল্যাঙ্গুয়েজ আছে তা বোঝার কোনো ভিজ্যুয়াল উপায় নেই।
- **DR-021** · UI consistency / Layout · Top Section Header Card Styling · Path: Home -> Drawer Menu -> Feedback
  হেডার সেকশনের ডিজাইন বাকি পেজগুলোর (Card স্টাইল) সাথে কনসিস্টেন্ট না।
- **DR-022** · UI consistency / Layout · Dua Slider Footnote Missing / Clipping · Path: Home -> Daily Dua Slider
  কিছু দোয়ার টেক্সট সাইজের কারণে Footnote/Reference শো করছে না বা কেটে যাচ্ছে।
- **DR-023** · State / Logic / Interaction · Word by Word Text Selection & Copy Formatting Issue · Path: Home -> Settings -> Dua -> Grave / Funeral
  Word by Word অন থাকা অবস্থায় টেক্সট সিলেক্ট/কপি করলে এলোমেলো সিলেক্ট হয় এবং পেস্টে আরবি ও অনুবাদের ফরম্যাটিং উল্টাপাল্টা।
- **DR-024** · State / Logic / Interaction · Share Success Toast Displayed Prematurely · Path: Home -> Dua -> Dhikr -> Details
  Share বাটনে ট্যাপ করার সাথে সাথেই শেয়ার শিট ওপেনের আগেই 'সফলভাবে শেয়ার হয়েছে' Toast চলে আসে।
- **DR-025** · State / Logic / Interaction · Incorrect Content Copied from Dua Card · Path: Home -> Dua -> Sleep -> Before Sleep
  কপি মেনু থেকে 'শুধুমাত্র আরবি'/'শুধুমাত্র অনুবাদ'/'সম্পূর্ণ কপি' সিলেক্ট করলে সম্পূর্ণ ভিন্ন দোয়ার টেক্সট কপি হয়; বাংলা ও ইংরেজি উভয়েই।
- **DR-033** · Offline / Empty state · Cached Data Visibility in Offline · Path: Home -> বই -> যেকোনো বই -> Chapter List
  বইয়ে প্রবেশের পর ইন্টারনেট বন্ধ করলে ক্যাশ থাকা সত্ত্বেও পুরো লিস্ট খালি দেখায়।
- **DR-034** · Navigation / Scroll · Multiple Tap Navigation Stack Push · Path: Home -> বই -> আল-হিসনুল ওয়াকী -> Chapter / Dua Page
  দ্রুত মাল্টিপল ট্যাপে একই পেইজ Navigation Stack-এ একাধিকবার পুশ হয়।
- **DR-035** · Offline / Empty state · Offline Empty State Design · Path: Home Screen
  ইন্টারনেট ছাড়া প্রথমবার অ্যাপ ওপেন করলে হোমের Empty State UI দৃষ্টিকটু।
- **DR-037** · Offline / Empty state · First-time Offline Empty State · Path: Home -> Dua & Ruqyah
  ইন্টারনেট ছাড়া প্রথমবার ঢুকলে Dua/Ruqyah-তে কোনো ডাটা নেই, ব্ল্যাঙ্ক 'You're offline' স্ক্রিন।

## fixed বাগ, রিগ্রেশন চেকের জন্য (22)

নতুন পাওয়া বাগ এগুলোর কোনোটার সাথে মিললে সেটা সম্ভাব্য রিগ্রেশন (`রিগ্রেশন?: <id>`)। এক লাইনে title আর Path।

- DR-007 · Selected Language Card & Flag Border · Path: Onboarding -> Select Language
- DR-008 · Flag Border Visibility · Path: Home -> Settings -> General Settings -> App Language
- DR-009 · Clock Dial Ripple Effect · Path: Home -> Settings -> Notification -> Set Notification Time
- DR-010 · Notification Tray & Lock Screen Player UI · Path: Home -> Dua & Ruqyah -> Ruqyah Audio -> Background Player
- DR-011 · Default State of Word by Word Feature · Path: Home -> Dua -> Dua's Importance -> Quick Tools
- DR-012 · Time Picker Input Switcher · Path: Home -> Dua -> Dua Details -> Options -> Memorize / Scheduler -> Set Notification Time
- DR-013 · Notification Tray Icon Color · Path: Home -> Dua -> Scheduler -> Push Notification
- DR-014 · Go to Main Page Icon Direction · Path: Home -> Dua -> Dua Details -> Options
- DR-015 · Loading State UI Design & Alignment · Path: Home -> Prayer -> Salah
- DR-016 · Date Text Truncation / Ellipsis · Path: Home -> Salah
- DR-017 · Action Button Label Length · Path: Home -> Salah
- DR-018 · YouTube Subtitle Toggle Missing · Path: Home -> Dua -> Dua Video -> Video Details
- DR-019 · Video Auto-Pause & Restart on Rotation · Path: Home -> Dua -> Dua Video -> Video Details
- DR-026 · Offline Toast Alert on Dua Click · Path: Home -> দোয়ার গুরুত্ব -> Chapter List
- DR-027 · Shimmer Loading Implementation · Path: Home -> সব দোয়া -> Dua Detail Page
- DR-028 · Download Manager Placement · Path: Home -> Drawer / App Bar
- DR-029 · Download Button Label Clipping · Path: Home -> অডিও -> সকাল-সন্ধ্যার জিকর
- DR-030 · Circular Progress & Pause/Stop Control · Path: Home -> অডিও -> সকাল-সন্ধ্যার জিকর -> Download All
- DR-031 · Download Loader Ripple Effect · Path: Home -> অডিও -> সকাল-সন্ধ্যার জিকর -> Download All
- DR-032 · Redundant Download Trigger · Path: Home -> অডিও -> সকাল-সন্ধ্যার জিকর -> Download All
- DR-036 · Button Shape & Style Inconsistency · Path: Home -> ক্যালেন্ডার / নামাজ -> Location Permission
- DR-038 · Network Reconnection Playback Failure · Path: Home -> Dua & Ruqyah -> Ruqyah -> Listen Ruqyah Audio
