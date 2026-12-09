# টেস্ট প্লেবুক (Mode B)

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-09, 450টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

প্রথম অংশ: **কৌশল** (কীভাবে টেস্ট করলে বাগ বেরোয়)। দ্বিতীয় অংশ: ক্যাটাগরি → কোন কৌশল। স্ক্রিন-নির্দিষ্ট চেকলিস্ট বানাতে কৌশলগুলো থেকে প্রাসঙ্গিকগুলো নিন, তারপর `bug-taxonomy.md`-এর চেক আইটেম দিয়ে ভরুন।

> বেশিরভাগ কৌশলের নিচে বাগ id আছে (প্রমাণ)। যেগুলোতে "উৎস: টিমের checklist/audit" লেখা সেগুলোর এখনো কোনো বাগ নেই: ওই এলাকা ভালো করে টেস্ট হয়নি, তাই নতুন বাগ পাওয়ার সম্ভাবনা বেশি। Mode C-তে নিজে চালানোর উপায়: `device-testing.md`।

## কৌশল

### T1. প্রথমবার অফলাইনে খোলা

অ্যাপ uninstall → airplane mode চালু → install করে খোলা। home আর প্রতিটা মূল tab/মডিউলে যাওয়া।

ধরে: Offline / Empty state · আসল বাগ: DR-035, DR-037, QM-019

### T2. প্রতিটা ডেটা-স্ক্রিন অফলাইনে

ইন্টারনেট বন্ধ করে API-নির্ভর প্রতিটা স্ক্রিন খোলা (tafseer, translation, word by word, search, daily content, topic detail)। মেসেজের কথা, কারণ, illustration আর Retry-এর সংখ্যা নোট করা।

ধরে: Offline / Empty state · আসল বাগ: QM-003, QM-009, QM-022, QM-025, QM-026, QM-028, QM-034, QM-049, AH-162, AH-184, AH-216

### T3. মাঝপথে নেটওয়ার্ক বদল

অনলাইনে স্ক্রিনে ঢুকে ইন্টারনেট বন্ধ করা (ক্যাশ থাকে কিনা); আবার অফলাইনে error পেয়ে পেজ না ছেড়ে ইন্টারনেট চালু করে একই কাজ আবার করা। download চলাকালেও মাঝপথে নেট বন্ধ করে ৩০ সেকেন্ড অপেক্ষা করুন: Toast-এ exception-এর নাম (`DioException`) আসে কিনা।

ধরে: Offline / Empty state, Audio / Video / Download · আসল বাগ: DR-033, DR-038, AH-245

### T4. ডাউনলোড করা কনটেন্ট অফলাইনে

কিছু ডাউনলোড করে (mushaf, audio, ক্বারী) airplane mode-এ সেটা ব্যবহার/সিলেক্ট/play করা।

ধরে: Offline / Empty state, Audio / Video / Download · আসল বাগ: QM-023, QM-032, QM-033

### T5. ভাষা বদলে পুরো ঘোরা

অ্যাপের ভাষা বাংলা, তারপর German (লম্বা শব্দ), তারপর উর্দু (RTL, আলাদা font) করে একই পথে ঘোরা। Toast, notification, chart label, ডেটার নাম, bottom nav, button আলাদা করে দেখা। Al Hadith-এ Arabic, Urdu আর Indonesian দিয়ে একই পথে ঘুরে এক সেশনেই অনেক বাগ পাওয়া গেছে: ডেটা থেকে আসা নাম/badge ইংরেজিতে, কিছু ভাষায় title ফাঁকা, Indonesian-এ dialog button কাটা, উর্দুতে line height।

ধরে: Localization, Typography / Font · আসল বাগ: QM-001, QM-002, QM-044, QM-064…QM-066, OU-020, OU-022, AH-009, AH-011, AH-021, AH-022, AH-036…AH-038

### T6. Typography হাঁটা

font বা theme-এ কোনো গ্লোবাল পরিবর্তনের পর প্রতিটা স্ক্রিনে এই ক্রমে দেখা: App Bar title → search placeholder → list/card title ও subtitle → bottom sheet → dialog → empty state। আগের রিলিজের স্ক্রিনশটের সাথে পাশাপাশি মেলানো।

ধরে: Typography / Font · আসল বাগ: QM-072…QM-125

### T7. Font setting বনাম আসল টেক্সট

Font Settings-এ একটা মান বেছে preview আর reading page মেলানো; সর্বনিম্ন থেকে সর্বোচ্চ পর্যন্ত বদলে wrap ও layout দেখা।

ধরে: Typography / Font · আসল বাগ: QM-079, QM-104

### T8. ছোট স্ক্রিনের ডিভাইস

সবচেয়ে ছোট স্ক্রিনের ডিভাইস/এমুলেটরে calendar, prayer time কার্ড, তারিখ, লম্বা label দেখা।

ধরে: UI consistency / Layout, Localization · আসল বাগ: QM-036, DR-016, OU-019

### T9. চরম ইনপুট

নামের ঘরে খুব লম্বা টেক্সট; ৩-৪ অঙ্কের সংখ্যাওয়ালা item; সবচেয়ে লম্বা কনটেন্টের card/slider। ব্যতিক্রমী item ("ভূমিকা" অধ্যায়) আর চরম অনুপাতও (8/2607 → 0%) চালান।

ধরে: UI consistency / Layout, State / Logic / Interaction · আসল বাগ: QM-059, QM-060, OU-017, DR-022, AH-209, AH-242, AH-163

### T10. দ্রুত বারবার ট্যাপ

list item-এ দ্রুত ৩-৪ বার ট্যাপ করে back গোনা; কাজ শেষ হওয়া বাটনে (download all) আবার চাপা। Toast দেখানো বাটনে ১০ বার spam ট্যাপ করে Toast কয়টা জমে গুনুন; reader-এর Next দ্রুত চেপে lag দেখুন।

ধরে: Navigation / Scroll, Audio / Video / Download · আসল বাগ: DR-034, DR-032, AH-217, AH-120

### T11. Download চাপ পরীক্ষা

"সব ডাউনলোড" চালিয়ে: শেষ পর্যন্ত অপেক্ষা; মাঝপথে পেজ ছাড়া; অ্যাপ background-এ নেওয়া; অফলাইনে শুরু করা; অ্যাপ kill করে আবার খোলা। অগ্রগতি, pause/stop আর ব্যর্থ item দেখা। queue-তে কয়েকটা রেখে একটা cancel করুন: বাকিগুলো চলতে থাকে কিনা।

ধরে: Audio / Video / Download, Offline / Empty state · আসল বাগ: QM-030, QM-031, QM-047, DR-030, AH-092, AH-123

### T12. মিডিয়া চলাকালে বিঘ্ন

ভিডিও চলাকালে rotate ও fullscreen; অডিও চালিয়ে অ্যাপ background-এ নিয়ে notification tray ও lock screen দেখা; subtitle নিয়ন্ত্রণ খোঁজা।

ধরে: Audio / Video / Download · আসল বাগ: DR-019, DR-010, DR-018

### T13. Notification সময় ধরে পরীক্ষা

২-৩ মিনিট পরের সময় সেট করে অপেক্ষা (background ও kill দুই অবস্থায়); permission allow ও deny দুই অবস্থায় reminder পেজ; অ্যাপ kill করে notification ট্যাপ করে কোথায় নামে দেখা; অ-ইংরেজি ভাষায় notification-এর ভাষা। tap-এর পর back গুনুন তিন অবস্থায় (foreground, background, terminated): একবারে ফেরা উচিত; গন্তব্যের আগে Home ঝলকায় কিনা; একসাথে আসা কয়েকটার একটায় ট্যাপ করলে tray-র বাকিগুলো থাকে কিনা।

ধরে: Notification / Reminder / Widget, Navigation / Scroll, Localization · আসল বাগ: AH-002…AH-004, QM-042, QM-066, AH-040, AH-048…AH-050, OU-033

### T14. Fresh install-এর default

fresh install করে কোনো setting না ছুঁয়ে feature ব্যবহার (word tap, word by word); তারপর অ্যাপ বন্ধ করে খুলে default আবার দেখা; কনটেন্ট ডাউনলোড ছাড়া settings খোলা।

ধরে: State / Logic / Interaction · আসল বাগ: OU-013, DR-011, OU-002

### T15. একই component পাশাপাশি তুলনা

একই ধরনের component যত স্ক্রিনে আছে সবগুলোর স্ক্রিনশট নিয়ে পাশাপাশি রাখা: download UI, permission button, empty state, error দেখানোর মাধ্যম, drawer icon।

ধরে: UI consistency / Layout, Offline / Empty state · আসল বাগ: QM-012, DR-036, QM-054, QM-040, QM-048, AH-192, AH-182, AH-169, AH-109

### T16. Release build ও আগের রিলিজের সাথে তুলনা

release build-এ form/API স্ক্রিন খোলা; আগের রিলিজ পাশে রেখে লোডের গতি, scroll-এ App Bar, badge/font-এর মাপ মেলানো। update-এর পর list-এর ক্রম আর animation আগের version-এর মতো কিনা।

ধরে: State / Logic / Interaction, Loading / Performance, Navigation / Scroll, UI consistency / Layout · আসল বাগ: OU-018, OU-009, OU-012, QM-008, AH-086, AH-241

### T17. অ্যাপ বনাম home widget

অ্যাপে widget-এ দেখানো কোনো মান বদলে (হিজরি তারিখ adjust) সাথে সাথে widget দেখা। widget picker-এর preview আর বসানো widget পাশাপাশি মেলান (background artwork, নিচের label); অ্যাপের "Add to home screen" বাটন সত্যিই widget বসায় কিনা।

ধরে: Notification / Reminder / Widget · আসল বাগ: OU-027, OU-026, AH-204…AH-206

### T18. Copy / Share যাচাই

লিস্টের মাঝের card থেকে প্রতিটা copy অপশন চালিয়ে paste মেলানো; share চেপে sheet বাতিল করা; word-by-word চালু রেখে long-press সিলেক্ট। display setting-এ কিছু বন্ধ রেখে (আরবি) copy ও share করুন; share image-এ অ্যাপের overlay icon ধরা পড়ে কিনা।

ধরে: State / Logic / Interaction · আসল বাগ: DR-025, DR-024, DR-023, AH-167, AH-171, AH-172, AH-119

### T19. Back ও dismiss আচরণ

home-এ back → Toast চলে যাওয়া পর্যন্ত অপেক্ষা → আবার back; banner-এর X একবার চেপে সাথে সাথে যায় কিনা। প্রতিটা bottom sheet বাইরে ট্যাপ করে আর sign-in prompt বাতিল করে দেখুন; onboarding-এর প্রথম স্ক্রিনে system back।

ধরে: Navigation / Scroll, State / Logic / Interaction · আসল বাগ: QM-046, QM-010, QM-027, AH-116, AH-117, AH-074

### T20. বড় কনটেন্টে scroll ও zoom

সবচেয়ে বড় সূরা/লিস্টে scrollbar টানা ও ট্যাপ; alphabet scroller-এর প্রতিটা অক্ষর; mushaf-এ zoom করে App Bar-এর দিকে টানা। fast-scroll thumb ধরে রেখে দেখুন লোড থাকা কনটেন্ট shimmer হয়ে যায় কিনা, bubble লেখা ঢাকে কিনা; নিচে scroll করে নতুন ডেটা এলে পেজ লাফায় কিনা।

ধরে: Navigation / Scroll, UI consistency / Layout · আসল বাগ: QM-043, QM-062, QM-020, AH-054, AH-081, AH-140, AH-088

### T21. মেসেজ কি সত্যি বলছে?

প্রতিটা toast, banner, dialog আর empty state-এর বাক্য পড়ে তিনটা প্রশ্ন: যে কারণ বলছে সেটাই কি আসল কারণ? যা করতে বলছে তা করলে কি সমস্যা মেটে? "সফল" বলার আগে কাজটা কি সত্যিই হয়েছে? পরীক্ষা: মেসেজ যা বলে ঠিক তাই করুন (Download চাপুন, Settings চাপুন, share বাতিল করুন, delete ব্যর্থ করান)। loading চলাকালে "কিছু নেই" দেখালেও বাগ।

ধরে: Offline / Empty state, Content / Copy / Product UX, State / Logic / Interaction · আসল বাগ: QM-026, QM-049…QM-051, QM-053, AH-004, DR-024, QM-003, AH-122, AH-065, AH-245, AH-026

### T22. বেরিয়ে আবার ঢোকা (৩ ধাপ)

কোনো কাজের ফল (X চাপা, নেট ফেরানো, setting বদল, download) ৩ সেকেন্ডে না দেখা গেলে ধাপে ধাপে ফিরুন: (ক) অন্য tab/পেজে গিয়ে ফেরা, (খ) home চেপে minimize করে ফেরা, (গ) recent থেকে kill করে খোলা। কোন ধাপে ঠিক হয় সেটাই বাগের বর্ণনায় লিখুন।

ধরে: State / Logic / Interaction, Offline / Empty state, Audio / Video / Download · আসল বাগ: QM-027, DR-038, QM-047, DR-002, DR-011, QM-010

### T23. একই পেজে সব পথ দিয়ে ঢোকা

গন্তব্য স্ক্রিনের সব প্রবেশপথ লিখুন (home grid, drawer, bottom nav, notification tap, reading page-এর Quick Tools, Settings, search result, widget)। প্রতিটা দিয়ে ঢুকে মেলান: নাম এক কিনা, কনটেন্ট লোড হয় কিনা, একই setting দুই জায়গা থেকে বদলালে একই ফল কিনা, back কোথায় ফেরে। রিপোর্টের Path-এ একাধিক পথ `/` দিয়ে লিখুন। বন্ধ রাখা feature-এর জন্য OS share sheet-এর target আর deep link-ও প্রবেশপথ ধরুন।

ধরে: Navigation / Scroll, UI consistency / Layout, Content / Copy / Product UX · আসল বাগ: DR-002, QM-018, QM-079, QM-104, QM-042, QM-016, QM-026, AH-067

### T24. Setting চালু রেখে অন্য feature

reading/detail পেজের প্রতিটা toggle (Word by Word, translation বদল, tafseer বদল, view mode, reciter, font) একটা করে চালু করে আবার করুন: শব্দে ট্যাপ, long-press select, copy, share, audio play, scroll, অফলাইনে যাওয়া। উল্টোটাও: feature চলাকালে setting বদল (play চলাকালে reciter বদল, sheet খুললে selection থাকে কিনা)।

ধরে: State / Logic / Interaction, Offline / Empty state, Audio / Video / Download · আসল বাগ: DR-023, OU-013, OU-016, QM-022, QM-025, QM-032, QM-033, QM-035, AH-167, AH-172, AH-190

### T25. সংখ্যা বদল: ০ / ১ / অনেক

যেখানে ইউজার জিনিস বানায় (plan, folder, bookmark, pin, schedule, download) সেখানে ০টা, ঠিক ১টা, আর ১৫-২০টা বানিয়ে প্রতিবার দেখুন: entry button কোথায় নেয়, bottom sheet কত বড় হয়, list scroll হয় কিনা, multi-select/Select All করলে নিচের action bar কেমন। একই জিনিস দুবার যোগ, একই নামে দুটো folder।

ধরে: UI consistency / Layout, State / Logic / Interaction, Navigation / Scroll · আসল বাগ: QM-058, QM-061, QM-014, QM-015, QM-031, DR-020, AH-219, AH-161

### T26. পাশের অ্যাপকে মানদণ্ড ধরা

alphabet scroller, download manager, ভাষা বাছাই, App Bar action-এর জায়গা, time picker, Developer Options পেলে টিমের অন্য অ্যাপে (Quran Majeed, Al Hadith, Dua & Ruqyah, One Ummah) একই জিনিস খুলে পাশাপাশি দেখুন। অমিল হলে fix-এ সেই অ্যাপের নাম লিখুন ("দোয়া অ্যাপের Alphabet Scroller-এর মতো")।

ধরে: UI consistency / Layout, Localization · আসল বাগ: QM-063, DR-028, OU-021, QM-061, OU-022

### T27. Component-এর উপাদান ধরে ধরে + গৌণ লক্ষণ

প্রতিটা card/sheet/list row-তে আলাদা করে বিচার করুন: Title, Subtitle, বাঁ পাশের Number/badge, Placeholder, Button text, Icon, Section header, Dropdown value, Radio label; কোনটা ঠিক আছে তাও লিখুন। তারপর আকার বদলের গৌণ লক্ষণ: আগে যে শব্দ পরের লাইনে নামত এখন প্রথম লাইনে, ডানে বাড়তি ফাঁকা, title প্রায় subtitle-এর সমান, item-এর gap চাপা, English-এ আরও ছোট। global font/theme বদলের পর ক্রম: Onboarding ও Loading (fresh install) → Drawer-এর প্রতিটা item → bottom nav-এর প্রতিটা tab → reading page-এর প্রতিটা sheet।

ধরে: Typography / Font, UI consistency / Layout · আসল বাগ: QM-073, QM-076, QM-085, QM-086, QM-092, QM-083, QM-079, QM-104, QM-098, QM-070, QM-091, QM-100, AH-076, AH-077, AH-084

### T28. অ্যাপের বাইরের surface ঘুরে দেখা

এক দফায় OS-এর জায়গাগুলো: status bar icon, notification tray (icon-এর রঙ/আকৃতি, ভাষা), lock screen media player, home screen widget (ডিজাইন, অ্যাপের মান sync), system share sheet, অ্যাপের "Settings" বাটন থেকে OS settings খোলে কিনা, system time picker, YouTube player-এর নিজস্ব control।

ধরে: Notification / Reminder / Widget, Audio / Video / Download, UI consistency / Layout, Localization · আসল বাগ: DR-010, DR-013, DR-009, DR-012, OU-004, DR-018, DR-024, AH-004, OU-026, OU-027, QM-066, QM-067, AH-204, AH-205, AH-067, AH-050

### T29. ডিভাইসের system setting বদল

ফোনের নিজের setting বদলে অ্যাপ খুলুন: ঘড়ি 12h ↔ 24h, system font scale 200% ও display size, Dark mode, ডিভাইসের ভাষা অ্যাপের ভাষা থেকে আলাদা, timezone বদল, তারিখ/সময় হাতে বদল। প্রতিটার পর Prayer Times, Calendar, Home banner, notification time, reading page দেখুন। Dark mode-এ card, search bar, input, dialog আর hard-coded রঙ (Tajweed, event) আলাদা করে।

ধরে: UI consistency / Layout, Typography / Font, Content / Copy / Product UX · আসল বাগ: QM-069, AH-033, AH-156, AH-183

### T30. Permission-এর সব অবস্থা (location সহ)

fresh install → Prayer/Salah/Qibla/Calendar খুলুন → permission gate-এ toggle আর Continue আলাদা করে চাপুন → Allow / Deny একবার / চিরতরে Deny / OS settings থেকে ফিরে আসা / GPS বন্ধ / ব্যবহারের মাঝে permission কেড়ে নেওয়া। প্রতিটায়: কী দেখায়, flow আটকে যায় কিনা, allow-এর পরের skeleton আসল layout-এর মতো কিনা, button-এর style অন্য পেজের সাথে মেলে কিনা। allow দেওয়ার পরের transition-এ Home ঝলকায় কিনা, আর gate পেজের font অন্য পেজের সমান কিনা।

ধরে: State / Logic / Interaction, UI consistency / Layout, Loading / Performance, Notification / Reminder / Widget · আসল বাগ: DR-001, DR-015, DR-036, DR-004, AH-004, AH-165, AH-052, AH-075

### T31. Animation / transition মেলানো

পেজ খোলা, tab/segment toggle (Week/Month, Arabic/Word by Word, Surah/Juz), expand/collapse: slide নাকি flash/fade, অ্যাপের বাকি জায়গার সাথে মেলে কিনা; tab বদলের সময় label কাঁপে বা header লাফায় কিনা; banner দেরিতে আসে কিনা।

ধরে: UI consistency / Layout, Loading / Performance, Navigation / Scroll · আসল বাগ: QM-057, OU-010, AH-001, OU-011, QM-038, DR-031, AH-199, AH-201, AH-042, AH-068, AH-039, AH-047, OU-036

### T32. তারিখ / মধ্যরাত / timezone

ডিভাইসের তারিখ বনাম Home banner, Calendar, Prayer পেজ: একদিন আগে/পরে কিনা (Hijri-ও)। অ্যাপ খোলা রেখে মধ্যরাত পার করুন: তারিখ, "আজ" highlight, next prayer নিজে বদলায় কিনা। timezone বদলে খুলুন; অন্য শহর বেছে alarm-এর সময় মেলান; DST On/Off-এ সময় ১ ঘণ্টা সরে কিনা। টিম এটাকে "User reported, Critical" বলেছে।

ধরে: Content / Copy / Product UX, State / Logic / Interaction, Notification / Reminder / Widget · আসল বাগ: উৎস: টিমের checklist/audit পেজ, বাগ তালিকা থেকে নয়

### T33. Notification-এর স্থায়িত্ব

ফোন restart-এর পর notification আসে কিনা; battery optimization চালু রেখে; release build-এ (debug-এ চললেও, ProGuard-এ আগে ভেঙেছে); অ্যাপ কয়েকদিন না খুলে; বারবার restart করে duplicate; recurring reminder পরের দিনও আসে কিনা; setting OFF বা plan খালি করলে থামে কিনা; Repeat Days-এ শুধু সেই দিনে; Dismiss/Snooze action। নতুন ধরনের reminder অন্তত একটা Oppo/Vivo/Xiaomi ডিভাইসে দেখুন: Oppo F19s-এ daily notification এসেছে কিন্তু Sadaqa reminder আসেনি।

ধরে: Notification / Reminder / Widget, State / Logic / Interaction · আসল বাগ: AH-222

### T34. Upgrade (পুরোনো version → নতুন)

আগের release ইনস্টল করে ডেটা বানান (bookmark, note, pin, memorization plan, reminder, last read, prayer settings, location, ভাষা, theme, login) → নতুন build ওপরে ইনস্টল → সব আছে কিনা, onboarding আবার আসে কিনা, crash হয় কিনা। কয়েক version টপকে আপডেটও। update-এর পর list-এর ক্রম (Latest) আগের মতো কিনা; নতুন feature-এর tutorial fresh install ও upgrade দুই ক্ষেত্রেই আসে কিনা।

ধরে: State / Logic / Interaction · আসল বাগ: AH-241, AH-247

### T35. Login / Sync merge

টিমের recipe: (১) login অবস্থায় একটা folder ("My Hadith") বানিয়ে একটা item সেভ করে sync হতে দিন; (২) Clear Data বা reinstall; (৩) logout অবস্থায় একই নামের folder বানিয়ে ভিন্ন item সেভ; (৪) আগের account-এ login করে দেখুন দুটো item-ই আছে কিনা (overwrite বা loss নয়)। সাথে: logout অবস্থায় delete করে login, sign-in cancel, অন্য ডিভাইসে একই account, logout অবস্থায় gated action-এ prompt।

ধরে: State / Logic / Interaction · আসল বাগ: উৎস: টিমের checklist/audit পেজ, বাগ তালিকা থেকে নয়

### T36. Create / Edit / Delete ত্রয়ী

Bookmark, Note, Pin, Memorization, Schedule প্রতিটায় Create → Edit → Delete। delete-এর পর তালিকার ঠিক সেই item গেল কিনা (মাঝের item মুছে দেখুন); folder deselect করে save করলে সরে কিনা; success মেসেজ সত্যি কিনা; sort (A to Z / Created Date / Last Update) ঠিক ক্রমে কিনা; import/export। delete, sort আর import/export-এর কার্যকারিতা এখনো প্রায় টেস্ট হয়নি। note যোগের পর card-এ indicator আসে কিনা; শিরোনাম খালি রেখে save করলে field-এ error state; body খালি note-এ list-এ ফাঁকা লাইন থাকে কিনা।

ধরে: State / Logic / Interaction, Content / Copy / Product UX · আসল বাগ: AH-114, AH-149, AH-157

### T37. Search গভীরভাবে

বিশেষ চিহ্ন (`।`, `,`, `!`), emoji, ৫০০+ অক্ষর, ফল নেই এমন শব্দ, খুব দ্রুত টাইপ (পুরোনো ফল নতুনকে ঢেকে দেয় কিনা), ফলের সংখ্যা সত্যি কিনা (হেডারের count সহ), result card থেকে copy/share/bookmark, filter dialog-এ Cancel, ভেতরে গিয়ে ফিরলে search থাকে কিনা, highlight, একই item দুবার। Popular Search/suggestion-এর প্রতিটা chip ট্যাপ করে ফল আসে কিনা; এক বই বেছে filter-এর প্রতিটা grade ওই বইতে আছে কিনা; ভাষা বদলে history কোন ভাষায়।

ধরে: State / Logic / Interaction, Content / Copy / Product UX, UI consistency / Layout · আসল বাগ: AH-006, AH-112, AH-058, AH-210, AH-013, AH-225, AH-007

### T38. Audio player-এর কার্যকারিতা

Play/Pause/Resume/Next/Previous/Repeat/Speed প্রতিটা; বাজতে থাকা card আবার ট্যাপ করলে pause; বাজার সময় reciter বদল; পেজ ছাড়লে অডিও থামে কিনা; call/screen lock-এর পর; speed/repeat অ্যাপ restart-এর পর থাকে কিনা; progress bar তাল মেলায় কিনা; reading-এর সময় screen নিভে যায় কিনা।

ধরে: Audio / Video / Download, State / Logic / Interaction · আসল বাগ: উৎস: টিমের checklist/audit পেজ, বাগ তালিকা থেকে নয়

### T39. Download-এর ভাঙা অবস্থা

বড় download (Mushaf, Hadith book, tafseer) মাঝপথে বাতিল / kill / নেট বন্ধ → আবার খুলে: আধা-download কি "ডাউনলোড হয়েছে" দেখায় বা active হয়ে যায়? আগের চালু কনটেন্ট নষ্ট হয় কিনা; শেষে extract-এর সময় অ্যাপ জমে কিনা; percentage/MB দেখায় কিনা, উল্টো দিকে যায় কিনা; cache clear-এর পর downloaded badge।

ধরে: Audio / Video / Download, Offline / Empty state, Loading / Performance · আসল বাগ: AH-092, AH-123, AH-245

### T40. Release build-এ যা থাকার কথা নয়

release build-এ খুঁজুন: Developer mode/section, debug বা demo page, Notification Dashboard, লুকানো feature, raw localization key, stack trace বা technical exception। debug build-এ Developer Options থাকবে, release-এ নয়।

ধরে: Content / Copy / Product UX, UI consistency / Layout · আসল বাগ: AH-026, AH-245

### T41. Dark theme, tablet/landscape, touch target

Dark mode-এ পুরো ঘোরা; tablet ও landscape-এ list আর খালি জায়গা; ৩-dot menu ও ছোট action button-এর tap area (চেপে লাগে কিনা); icon-only button। Al Hadith-এ tablet session-এ এক দফায় ১২টা পেজে বাগ (Sadaqa, Waqt, Calendar, Feed, Quiz, Flashcard, Plan, Tahkik, Subject-wise, Qibla, Profile, Search) আর dark mode-এ ৫টা পাওয়া গেছে; tablet-এ প্রতিটা পেজ portrait ও landscape দুটোতেই খুলুন, skeleton-এর item সংখ্যাও দেখুন।

ধরে: UI consistency / Layout, Typography / Font · আসল বাগ: AH-228…AH-239, AH-033, AH-156, AH-158, AH-180, AH-183, AH-244

### T42. ভাষা বদলের পর বাসি ডেটা

ভাষা বদলে একই সেশনে (restart ছাড়া) দেখুন: পুরোনো ভাষার লেখা থেকে যায় কিনা, cache করা label/grade পুরোনো ভাষায় কিনা, icon ভুল হয় কিনা, calculation method/location/adhan option ইংরেজিতে কিনা, ভাষার ডেটা download-এর progress দেখায় কিনা, RTL ভাষার লেখা জোর করে LTR কিনা। Urdu আর Hindi টিমের সবচেয়ে কম যাচাই হওয়া ভাষা।

ধরে: Localization, State / Logic / Interaction · আসল বাগ: AH-007, AH-009

### T43. Sensor ও বাইরের অ্যাপ-নির্ভর feature

Qibla: GPS বন্ধ, sensor নেই, calibration নির্দেশনা, ঢাকায় দিক আনুমানিক 277° NW, needle কাঁপে কিনা, low accuracy জানায় কিনা। Mosque finder, Donate, Rate, Share, Website: বাইরের অ্যাপ না থাকলে কী হয়, ফিরে এলে আগের অবস্থা থাকে কিনা। Live stream: back করলে থামে কিনা। iOS-এ compass আলাদা করে দেখুন; বাইরের web page অ্যাপের ভাষায় খোলে কিনা।

ধরে: State / Logic / Interaction, Navigation / Scroll, Audio / Video / Download · আসল বাগ: AH-203, AH-188

### T44. দীর্ঘ ব্যবহার ও বারবার খোলা-বন্ধ

টানা ~৩০ মিনিট মূল মডিউল ঘোরা; একই পেজ বা media স্ক্রিন ১০ বার খুলে বন্ধ (ধীর হয় কিনা, duplicate player/alarm); reader-এর ভেতর থেকে আবার reader; font slider টেনে jank; audio চলাকালে scroll।

ধরে: Loading / Performance, State / Logic / Interaction, Audio / Video / Download · আসল বাগ: AH-085, AH-126, AH-120

### T45. Setting কি সত্যিই কাজ করে আর টিকে থাকে?

Settings-এর প্রতিটা option: বদলালে আচরণ বদলায় কিনা; অ্যাপ kill করে খুললে মান থাকে কিনা; বাটন আছে কিন্তু কিছু করে না এমন আছে কিনা ("Clear cache", "Download all"); দ্রুত কয়েকবার toggle করলে শেষ মান ঠিক থাকে কিনা।

ধরে: State / Logic / Interaction · আসল বাগ: উৎস: টিমের checklist/audit পেজ, বাগ তালিকা থেকে নয়

### T46. iOS-এ আলাদা pass

Android-এ ঠিক থাকা স্ক্রিনগুলো iPhone-এ আবার খুলুন, এই চারটা জিনিস ধরে: chip/pill আর search placeholder-এর টেক্সট vertically মাঝখানে কিনা; segment toggle (Arabic/Word by Word, Week/Month) slide করে নাকি flash; আরবি টেক্সটে বাড়তি দাগ; sensor-নির্ভর পেজ (Qibla compass) ডেটা পায় কিনা। রিপোর্টের title-এ `[iOS Problem]` লিখুন, আর Android-এ একই জিনিস আছে কিনা জানান।

ধরে: UI consistency / Layout, Typography / Font, State / Logic / Interaction · আসল বাগ: AH-198, AH-202, AH-199, AH-201, AH-200, AH-203

### T47. Share image-কে আলাদা স্ক্রিন ধরা

যেখানে ছবি হিসেবে share হয় (Calendar share card, হাদিস screenshot share) সেখানে share চেপে তৈরি হওয়া ছবিটা gallery-তে খুলে zoom করে দেখুন: কোণার radius, row-এর vertical alignment, কলামের gap, লেখা গায়ে গায়ে কিনা, branding (প্রতিষ্ঠানের নাম) আছে কিনা, অ্যাপের bookmark/action icon ছবিতে ধরা পড়েছে কিনা। T18 শুধু টেক্সট দেখে; এটা ছবির layout।

ধরে: UI consistency / Layout, Content / Copy / Product UX · আসল বাগ: AH-060…AH-064, AH-091, AH-119

### T48. Skeleton বনাম আসল কার্ড (frame ধরে)

ধীর নেটে বা প্রথমবার পেজ খোলার সময় স্ক্রিন রেকর্ড করে shimmer-এর শেষ frame আর কনটেন্টের প্রথম frame পাশাপাশি রাখুন: আকৃতি (গোল/লাইন বনাম capsule), item-এর উচ্চতা ও সংখ্যা, কনটেন্ট এসে জায়গা সরে কিনা। একই রেকর্ডিং-এ দেখুন কনটেন্টের আগে empty state ঝলকায় কিনা। Subject-wise, Feed, Hadith Details, Collection আর tablet-এ আলাদা করে।

ধরে: Loading / Performance · আসল বাগ: AH-031, AH-089, AH-106, AH-136, AH-152, AH-236, AH-124

### T49. Redesign-এর পর parity sweep

কোনো পেজ বা component redesign হলে (১) পুরোনো version-এ সেখানে যা যা করা যেত তার তালিকা বানিয়ে নতুনটায় একটা একটা করে মেলান; (২) বদলানো icon/component যত পেজে আছে সব খুলুন, কোথাও পুরোনোটা রয়ে গেছে কিনা; (৩) পাশের popup/dialog/dropdown পুরোনো ধাঁচে পড়ে আছে কিনা; (৪) আগের animation হারিয়েছে কিনা। রিপোর্টে লিখুন এটা ইচ্ছাকৃত redesign নাকি accidental regression, আর fix-এ কোনটার মতো হবে ("শব্দে শব্দে info popup-এর মতো")।

ধরে: UI consistency / Layout, Content / Copy / Product UX, State / Logic / Interaction · আসল বাগ: AH-160, AH-053, AH-086, AH-137, AH-150, AH-132, AH-241

### T50. Input field sweep

প্রতিটা TextField-এ (folder নাম, note শিরোনাম, plan নাম, হাদিস নম্বর, search) পাঁচটা জিনিস: hint-এ "উদাহরণ:"/"যেমন," prefix আছে কিনা; placeholder হালকা আর টাইপ করা লেখা গাঢ় কিনা; placeholder box-এর মাঝখানে কিনা; খালি রেখে save করলে Toast-এর সাথে field-এ লাল error state আসে কিনা; keyboard খুললে আর "no result" অবস্থায় নিচের বাটন জায়গায় থাকে কিনা। শেষে sheet-এর বাটনের নিচের ফাঁকা জায়গা।

ধরে: UI consistency / Layout, Content / Copy / Product UX, State / Logic / Interaction · আসল বাগ: AH-145, AH-148, AH-151, AH-084, AH-202, AH-149, AH-073, AH-144, AH-147

### T51. RTL ভাষায় (আরবি) চার জিনিস

অ্যাপের ভাষা Arabic করে প্রতিটা পেজে: (১) অনূদিত না হওয়া ইংরেজি লেখা কোন দিকে সারিবদ্ধ, পেজে অকারণ indent আছে কিনা; (২) দুই-তিন লাইনের title-এ leading icon ঠিক জায়গায় কিনা; (৩) tab, button, chip আর Toast-এ আরবি লেখা নিচে নেমে আছে কিনা; (৪) সংখ্যাওয়ালা field-এ (Note, Create Plan) সংখ্যার font। সাথে: যে feature আরবিতে প্রযোজ্য নয় (Word by Word) তার option দেখায় কিনা।

ধরে: Localization, UI consistency / Layout, Typography / Font, Content / Copy / Product UX · আসল বাগ: AH-010, AH-020, AH-023, AH-018, AH-019, AH-024, AH-025, AH-226, AH-227, AH-014

### T52. Action-এর পর feedback আছে কিনা

প্রতিটা নীরব action (bookmark, pin, note save, plan Pause/Continue, popup থেকে sign-in) করে ৩ সেকেন্ড স্ক্রিন দেখুন: icon-এর অবস্থা বদলাল কিনা, card-এ indicator এল কিনা, Toast এল কিনা। তিনটার একটাও না থাকলে রিপোর্ট করুন। T21 দেখে মেসেজ সত্যি কিনা; এটা দেখে মেসেজ আদৌ আছে কিনা।

ধরে: State / Logic / Interaction, UI consistency / Layout · আসল বাগ: AH-096, AH-113, AH-114, AH-212

### T53. প্রতিটা স্ক্রিন শুধু চেহারার জন্য দেখা

কিছু না চেপে পুরো স্ক্রিন (সবার উপর থেকে শেষ পর্যন্ত), প্রতিটা sheet আর dialog অ্যাপের নমুনা স্ক্রিনের পাশে রেখে দেখা: background, card-এর shadow/border/radius, চওড়া আর দুপাশের margin, উপর-নিচের ফাঁক, icon আর লেখার alignment, button-এর কোনা আর লেখার size, tab/switch-এর ধরন, empty state-এর সাজ।

ধরে: UI consistency / Layout, Typography / Font · আসল বাগ: OU-028, OU-029, OU-031, OU-034, OU-035, OU-037…OU-040

## ক্যাটাগরি → কৌশল

| ক্যাটাগরি | কৌশল |
|---|---|
| Typography / Font | T5, T6, T7, T27, T29, T41, T46, T51, T53 |
| Offline / Empty state | T1, T2, T3, T4, T11, T15, T21, T22, T24, T39 |
| UI consistency / Layout | T8, T9, T15, T16, T20, T23, T25, T26, T27, T28, T29, T30, T31, T37, T40, T41, T46, T47, T49, T50, T51, T52, T53 |
| Localization | T5, T8, T13, T26, T28, T42, T51 |
| Audio / Video / Download | T3, T4, T10, T11, T12, T22, T24, T28, T38, T39, T43, T44 |
| Loading / Performance | T16, T30, T31, T39, T44, T48 |
| Navigation / Scroll | T10, T13, T16, T19, T20, T23, T25, T31, T43 |
| Notification / Reminder / Widget | T13, T17, T28, T30, T32, T33 |
| State / Logic / Interaction | T9, T14, T16, T18, T19, T21, T22, T24, T25, T30, T32, T33, T34, T35, T36, T37, T38, T42, T43, T44, T45, T46, T49, T50, T52 |
| Content / Copy / Product UX | T21, T23, T29, T32, T36, T37, T40, T47, T49, T50, T51 |
