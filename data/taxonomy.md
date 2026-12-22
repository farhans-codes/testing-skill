# বাগ ট্যাক্সোনমি (Phase 3)

> এই ফাইল `data/categorize.py` দিয়ে তৈরি। হাতে এডিট করবেন না; `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট আবার চালান।

মোট বাগ: **490** · fixed 321 · open 138 · dropped 31

## সারাংশ

| # | ক্যাটাগরি | সংখ্যা | ডিজাইনের অনুমান | Al Hadith | Dua & Ruqyah | One Ummah | Quran Majeed | open |
|---|---|---|---|---|---|---|---|---|
| 1 | **Typography / Font** | 84 | ~70 | 16 | 0 | 11 | 57 | 10 |
| 2 | **Offline / Empty state** | 27 | ~28 | 6 | 4 | 0 | 17 | 5 |
| 3 | **UI consistency / Layout** | 170 | ~27 | 104 | 13 | 32 | 21 | 53 |
| 4 | **Localization** | 24 | ~19 | 12 | 0 | 4 | 8 | 12 |
| 5 | **Audio / Video / Download** | 14 | ~11 | 2 | 7 | 1 | 4 | 2 |
| 6 | **Loading / Performance** | 26 | ~8 | 18 | 2 | 5 | 1 | 4 |
| 7 | **Navigation / Scroll** | 25 | ~7 | 15 | 2 | 2 | 6 | 8 |
| 8 | **Notification / Reminder / Widget** | 17 | ~6 | 9 | 1 | 7 | 0 | 6 |
| 9 | **State / Logic / Interaction** | 50 | নতুন | 32 | 6 | 7 | 5 | 17 |
| 10 | **Content / Copy / Product UX** | 53 | নতুন | 39 | 3 | 5 | 6 | 21 |

একটা বাগ একটাই (প্রধান) ক্যাটাগরিতে গোনা হয়েছে। অনেক বাগ দুই ক্যাটাগরি ছোঁয় (যেমন অফলাইন empty state-এর icon), তাই প্যাটার্ন/চেকে একই id অন্য ক্যাটাগরিতেও আসতে পারে।

## 1. Typography / Font (84)

font size ছোট হয়ে যাওয়া, hierarchy উল্টে যাওয়া, ভাষা অনুযায়ী ভুল font।

**বাগ:** QM-055, QM-056, QM-070, QM-072…QM-125, OU-001, OU-004, OU-005, OU-014, OU-020, OU-022, AH-012, AH-016, AH-038, AH-052, AH-075…AH-078, AH-083, AH-135, AH-142, AH-143, AH-195, AH-200, AH-226, AH-227, OU-038, OU-042, OU-046, OU-056, OU-067

### বারবার আসা প্যাটার্ন

- একটা গ্লোবাল পরিবর্তনের পর পুরো অ্যাপ জুড়ে font ছোট হয়ে যায় (App Bar title, search placeholder, bottom sheet, card title, empty state সব একসাথে)। ২০২৬-১১-২৫-এর এক ব্যাচেই ৫৪টা বাগ। (QM-072…QM-125)
- Font setting-এ যে মান সিলেক্ট করা (17pt), আসল টেক্সট তার চেয়ে ছোট রেন্ডার হয়। (QM-079, QM-104)
- Title আর subtitle-এর hierarchy উল্টে যায়: title ছোট, subtitle সমান বা বড়। (QM-086, QM-092, OU-005, AH-076, AH-077, AH-142)
- ভাষা অনুযায়ী ভুল font family: English সংখ্যা/AM-PM বাংলা font-এ, বাংলা মোডে English অপশন ভাঙা, উর্দু font apply হয় না বা অক্ষর আলাদা হয়ে যায়। (OU-001, OU-004, OU-020, OU-022, AH-226, AH-227)
- একই ধরনের কনটেন্টে ভিন্ন font size বা weight (এক সূরা ছোট, আরেকটা বড়; শেষ লাইন বেশি bold)। (QM-055, QM-056, AH-195, OU-056)
- English locale-এ টেক্সট অন্য ভাষার চেয়েও ছোট দেখায়। (QM-070)
- টেক্সট এত ছোট যে পড়া যায় না ("আরও দেখুন", morphological description)। (OU-014, QM-114, AH-012)
- glyph ভাঙা: আরবি লাম-আলিফ (لا) ও কমা ভেঙে যায়, আরবি টেক্সটে বাড়তি দাগ, বাংলা মাত্রা অক্ষরের মাঝে আলাদা হয়ে যায়। (AH-078, AH-135, AH-143, AH-200)
- একটা পেজ বা dialog-এর font বাকি অ্যাপের চেয়ে অস্বাভাবিক বড় (location permission পেজ, "Go to Hadith" popup); global text style লাগেনি। (AH-052, AH-075, AH-083)
- আরবি ভাষায় সংখ্যা ভুল font-এ বা উল্টাপাল্টা রেন্ডার হয় (Note sheet, Create Plan-এর field)। (AH-226, AH-227)
- জায়গা থাকা সত্ত্বেও ছোট লেখা (তারিখ, নাম) জোর করে দুই লাইনে ভাঙে, বিশেষ করে tablet-এ। (OU-067)
- তারিখের একাধিক অংশ এক লাইনে চেপে যায়, আবার grid-এর subtitle মোড়ালে অক্ষরের নিচটা কেটে যায়। (OU-042, OU-046)

### চেক আইটেম

- [ ] প্রতিটা স্ক্রিনের App Bar title-এর size আগের রিলিজ/ডিজাইনের সমান কিনা। (QM-070, QM-080…QM-082, QM-103, QM-112, QM-113, QM-120)
- [ ] Search field-এর placeholder ("Search Here") আর dialog title-এর size। (QM-084, QM-088, QM-090, QM-111, QM-116)
- [ ] প্রতিটা bottom sheet-এর header, list item, radio option আর button-এর টেক্সট। (QM-083, QM-097, QM-105, QM-107, QM-110, QM-117, QM-118)
- [ ] Card/list item-এ title বনাম subtitle hierarchy (title অবশ্যই বড়)। (QM-086, QM-092, QM-096, OU-005, AH-076, AH-077)
- [ ] Onboarding-এর প্রতিটা ধাপে Skip button, title, subtitle; font বদলের পর শব্দ ভুল লাইনে থেকে যায় কিনা। (QM-072…QM-075)
- [ ] Drawer header আর প্রতিটা menu item। (QM-076, QM-077, QM-106)
- [ ] Font Settings-এ সিলেক্ট করা মান আর preview/আসল reading page-এর টেক্সট মেলে কিনা, wrap হয় কিনা। (QM-079, QM-104)
- [ ] Empty state-এর title/subtitle, section header, static পেজ (Privacy Policy, About, Report a Bug) body টেক্সট। (QM-087, QM-093…QM-095, QM-119)
- [ ] টেক্সটের সাথে icon-ও ছোট হয়ে গেছে কিনা (back icon, download icon)। (QM-091, QM-100)
- [ ] প্রতিটা ভাষায় (বাংলা, English, উর্দু) সঠিক font family; time picker-এর সংখ্যা ও AM/PM। (OU-001, OU-004, OU-020, OU-022, AH-226, AH-227)
- [ ] একই ধরনের কনটেন্টে font size মিলিয়ে দেখুন। যেমন দুই সূরা, পেজের শেষ লাইন বা Home, Calendar ও Salah-র তারিখ ও subtitle। (QM-055, QM-056, AH-195, OU-056)
- [ ] reader-এ আরবি টেক্সটে লাম-আলিফ (لا), কমা আর হরকত খুঁটিয়ে দেখা; বাংলা dialog-এ মাত্রা জোড়া লাগে কিনা ("ভুল")। Android ও iOS দুটোতেই। (AH-078, AH-135, AH-143, AH-200)
- [ ] কম খোলা পেজ (permission gate, jump/Go to popup) অন্য পেজের পাশে রেখে heading ও body-র size মেলানো। (AH-052, AH-075, AH-083)
- [ ] আরবি/উর্দু ভাষায় সংখ্যাওয়ালা প্রতিটা field ও counter (তারিখ, হাদিস সংখ্যা, দিন) আর দুই লাইনের banner-এর line height। (AH-226, AH-227, AH-038)
- [ ] ফোন ও tablet-এ তারিখ বা নাম ভেঙে গেলে পাশে কতটা জায়গা আছে দেখুন। ইচ্ছাকৃত line break কি না নকশা বা সমতুল্য card-এর সঙ্গে মিলিয়ে নিন। (OU-067)
- [ ] ফোন ও tablet-এ তারিখের প্রতিটি অংশ পড়া যায় কি? পাশাপাশি card-এর subtitle এক ও দুই লাইনে হলে font size আর শেষ লাইনে g-এর মতো অক্ষরের নিচটা মিলিয়ে দেখুন। (OU-042, OU-046)

## 2. Offline / Empty state (27)

ইন্টারনেট বা ডেটাবেজ না থাকলে অ্যাপ কী দেখায়: ভুল/অস্পষ্ট মেসেজ, খালি স্ক্রিন, ক্যাশ কাজে না লাগা।

**বাগ:** QM-003, QM-009, QM-019, QM-021…QM-023, QM-025, QM-026, QM-028, QM-034, QM-047…QM-051, QM-053, QM-054, DR-026, DR-033, DR-035, DR-037, AH-030, AH-065, AH-122, AH-162, AH-184, AH-245

### বারবার আসা প্যাটার্ন

- অফলাইনে শুধু generic "Failed to load / Could not load" + Retry; কারণ (ইন্টারনেট নেই) বলা হয় না, illustration নেই। (QM-003, QM-009, QM-028, QM-034, AH-162)
- লিস্টের প্রতিটা item-এ (প্রতি আয়াতে) একই error + Retry বারবার দেখায়। (QM-022, QM-025, QM-034)
- ভুল কারণ দেখায়: আসলে ইন্টারনেট দরকার, কিন্তু মেসেজ বলে "ডাটাবেস নেই" বা শুধু ডেটাবেজ ডাউনলোডের কথা। (QM-026, QM-049…QM-051, QM-053, AH-065)
- Empty/download-required state খালি বা খারাপ icon সহ, illustration ছাড়া। (QM-019, QM-048, QM-050, QM-051, QM-053, DR-035)
- ইন্টারনেট ছাড়া প্রথমবার অ্যাপ খুললে home বা মূল মডিউল ফাঁকা। (DR-035, DR-037)
- ক্যাশ বা ডাউনলোড করা ডেটা থাকা সত্ত্বেও অফলাইনে ব্যবহার হয় না (লিস্ট খালি, online preview-তে আটকে)। (DR-033, QM-023)
- অফলাইন error দেখানোর মাধ্যম স্ক্রিনভেদে আলাদা (কোথাও Toast, কোথাও inline লাল টেক্সট, কোথাও আলাদা error স্ক্রিনে নিয়ে যায়)। (QM-054, DR-026, AH-030)
- অফলাইনে download দিলে চুপচাপ queue-তে থেকে loader ঘোরে, অ্যাপ বন্ধ করলে queue হারায়। (QM-047)
- Bottom sheet/ছোট জায়গায় offline warning টেক্সট ছোট আর Retry অনেক নিচে। (QM-021)
- error-এর জায়গায় technical exception সরাসরি Toast-এ (`DioException`, `PlatformException`): download-এর মাঝপথে নেট কাটলে, বা অ্যাপ খোলার সময়। (AH-245, AH-026)

### চেক আইটেম

- [ ] ইন্টারনেট বন্ধ রেখে fresh install-এ প্রথমবার অ্যাপ খোলা: home আর প্রতিটা মূল মডিউল কী দেখায়। (DR-035, DR-037)
- [ ] API-নির্ভর প্রতিটা স্ক্রিন (Tafseer, Translation, Word by Word, Search, Daily Ayah, Topics) অফলাইনে খোলা: মেসেজ কি স্পষ্টভাবে ইন্টারনেট চালু করতে বলে? (QM-003, QM-009, QM-026, QM-028, QM-034, AH-162, AH-216)
- [ ] error কি পুরো স্ক্রিনে একবার দেখায়, নাকি প্রতিটা list item-এ আলাদা Retry? (QM-022, QM-025, QM-034)
- [ ] "ডাটাবেস নেই" মেসেজ কি সঠিক অবস্থায় দেখায়? অফলাইন আর ডেটাবেজ-নেই আলাদা মেসেজ পায় কিনা। (QM-049…QM-051, QM-053, AH-065)
- [ ] প্রতিটা empty/download-required state-এ illustration বা মানানসই icon আছে কিনা। (QM-019, QM-048, DR-035)
- [ ] স্ক্রিনে ঢুকে তারপর ইন্টারনেট বন্ধ করা: ক্যাশ করা লিস্ট কি থেকে যায়? (DR-033)
- [ ] ডাউনলোড করা কনটেন্ট (Mushaf ইত্যাদি) অফলাইনে সিলেক্ট/Apply করা যায় কিনা। (QM-023)
- [ ] অফলাইনে item ট্যাপ করলে কি উৎস পেজেই Toast দেখায়, নাকি আলাদা error স্ক্রিনে নিয়ে যায়? সব স্ক্রিনে একই মাধ্যম কিনা। (DR-026, QM-054, AH-030)
- [ ] অফলাইনে download বাটন চাপা: সাথে সাথে থামে, নাকি অনন্ত loader? অ্যাপ kill করে আবার খুললে কী অবস্থা। (QM-047)
- [ ] Bottom sheet-এর ভেতরে offline state: warning পড়া যায় কিনা, Retry চোখের সামনে কিনা। (QM-021)
- [ ] download শুরু করে মাঝপথে ইন্টারনেট বন্ধ করে ৩০ সেকেন্ড অপেক্ষা: Toast-এর লেখা মানুষের ভাষায়, নাকি exception-এর নাম? (AH-245)
- [ ] ইন্টারনেট চালু রেখেই প্রতিটা API-নির্ভর পেজ খোলা: ভুল করে "No Internet Connection" দেখায় কিনা। (AH-122)

## 3. UI consistency / Layout (170)

একই component-এর ভিন্ন চেহারা, overflow/clipping, alignment, অপ্রয়োজনীয় ripple/shadow, অগোছালো dialog।

**বাগ:** AH-005, QM-004, QM-006, QM-008, QM-011…QM-014, QM-016, QM-017, QM-020, QM-029, QM-036, QM-037, QM-039…QM-041, QM-045, QM-052, QM-060, QM-063, QM-068, DR-003, DR-006…DR-009, DR-012, DR-014, DR-016, DR-021, DR-022, DR-029, DR-031, DR-036, OU-006, OU-015, OU-017, OU-024, OU-025, AH-018, AH-019, AH-024, AH-025, AH-027, AH-033, AH-041…AH-045, AH-053, AH-055, AH-056, AH-060…AH-063, AH-066, AH-068, AH-069, AH-073, AH-079, AH-080, AH-082, AH-084, AH-086, AH-090, AH-091, AH-093, AH-094, AH-097…AH-102, AH-105, AH-109, AH-119, AH-128…AH-132, AH-137, AH-138, AH-140, AH-141, AH-144, AH-146, AH-147, AH-150, AH-153…AH-158, AH-160, AH-161, AH-164, AH-166, AH-170, AH-173, AH-175…AH-183, AH-186, AH-187, AH-192, AH-193, AH-196, AH-198, AH-199, AH-201, AH-202, AH-208, AH-209, AH-211, AH-218, AH-219, AH-223, AH-228…AH-235, AH-237…AH-239, AH-244, OU-028…OU-031, OU-034, OU-035, OU-037, OU-039…OU-041, OU-043…OU-045, OU-047, OU-049…OU-051, OU-058…OU-065, OU-068, OU-071, AH-249, AH-253

### বারবার আসা প্যাটার্ন

- একই component স্ক্রিনভেদে আলাদা ডিজাইনে (download icon/progress/delete dialog, button shape, icon style, header card)। (QM-012, QM-017, QM-040, QM-041, DR-021, DR-036, AH-192, AH-182, AH-109, AH-128)
- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (QM-013, DR-009, DR-031, OU-006, AH-033)
- FAB, dropdown menu বা selected card-এ অতিরিক্ত shadow। (QM-014, QM-039, DR-007, AH-066, AH-187)
- টেক্সট overflow, clipping বা অনাকাঙ্ক্ষিত ellipsis (লম্বা নাম, তারিখ, button label, footnote, zoom করা কনটেন্ট)। (QM-020, QM-060, DR-016, DR-022, DR-029, AH-027, AH-208, AH-209)
- ছোট স্ক্রিনে layout ভাঙে। (QM-036, DR-016)
- grid/card-এর alignment, কলাম সংখ্যা বা height অসঙ্গত; label গায়ে গায়ে লেগে থাকে। (QM-011, QM-037, QM-045, QM-052, QM-068, OU-015, AH-063, AH-153, AH-196, OU-049)
- dialog/bottom sheet অগোছালো: spacing, অপ্রয়োজনীয় তথ্য বা বার। (AH-005, QM-006, QM-016, QM-029, OU-025, AH-094, AH-144, AH-146, AH-147, AH-175)
- ভিজুয়াল asset নেই বা ব্যাকগ্রাউন্ডে মিশে যায় (flag নেই, সাদা flag-এ border নেই)। (DR-003, DR-006…DR-008)
- স্থির মাপের badge-এ বড় সংখ্যা ফিট হয় না; badge আগের ডিজাইনের চেয়ে বড়/ছোট। (OU-017, QM-008)
- platform-এর default widget-এর অব্যবহৃত অংশ বা ভুল দিকের icon থেকে যায়। (DR-012, DR-014, AH-090, AH-102)
- স্পর্শ করলে কী সিলেক্ট হচ্ছে তার ভিজুয়াল feedback নেই। (QM-063)
- icon-এর পাশের টেক্সট বা chip/pill/tab/button/toast-এর ভেতরের টেক্সট vertically center নয়, নিচে নেমে বা উপরে উঠে থাকে; আরবি ভাষায় আর iOS-এ বেশি। (AH-018, AH-019, AH-024, AH-025, AH-198, AH-202, AH-211, AH-179…AH-181, OU-058)
- Tablet-এ পেজ ফোনের layout-ই টেনে দেখায়; landscape-এ পেজ স্ক্রিনের অর্ধেক জুড়ে থাকে। এক session-এ ১২টা পেজে। (AH-228…AH-235, AH-237…AH-239)
- Light mode-এ ঠিক, Dark mode-এ বেমানান: modal-এর button-এর রং, unselected radio-র contrast, tab-এর সবুজ ripple। (AH-033, AH-156, AH-158, AH-183)
- শেয়ার করা ছবির (share image) layout: টেক্সট top-aligned, কলামের gap, গায়ে গায়ে লাগা লেখা, কোণার radius বোঝা যায় না, overlay icon ছবিতে চলে আসে। (AH-060…AH-063, AH-091, AH-119)
- toggle/tab/expand/dismiss-এ animation নেই বা slide-এর বদলে flash: Week/Month, Arabic/Word by Word, accordion, chart, banner বন্ধ হওয়া, list item সরে যাওয়া। (AH-042, AH-068, AH-086, AH-099, AH-199, AH-201)
- redesign-এর পর কিছু জায়গা পুরোনো style-এ থেকে যায়: এক পেজে নতুন icon পাশের পেজে পুরোনো, পুরোনো ধাঁচের popup/dropdown/dialog button। (AH-160, AH-137, AH-150, AH-132, AH-105)
- লম্বা কনটেন্টে action control ভুল জায়গায়: "পড়া হয়েছে" tick কার্ডের মাথায়, আগের/পরের বাটন অনেক নিচে, multi-select-এর action শুধু App Bar-এ। (AH-055, AH-141, AH-161)
- input-এর placeholder টাইপ করা লেখার চেয়ে গাঢ়, বা box-এর ভেতরে নিচে নেমে থাকে; keyboard এলে নিচের বাটন সরে যায়। (AH-084, AH-202, AH-073)
- ভুল বা বিভ্রান্তিকর রং/icon: submit-এর আগেই option সবুজ, Facebook বাটনে Home icon, দুই empty state-এ একই illustration। (AH-043, AH-154, AH-093)
- স্ক্রিনটা কাজ করে, কিন্তু তার চেহারা অ্যাপের বাকি স্ক্রিনের মতো নয়: card-এ বাড়তি shadow/border, পেজের background আলাদা, sheet-এর রং আর button-এর কোনা আলাদা, banner-এর চওড়া নিচের card-এর সমান নয়। (OU-028, OU-029, OU-034, OU-039, OU-040)
- Tablet-এ ফোনের layout-ই টেনে দেওয়া: onboarding অগোছালো, banner/ad card পুরো চওড়া নয় বা পাশের card-এর সমান নয়। (OU-065, OU-068, OU-071)
- iOS-এ নিচের home indicator / system bar এলাকার রং অ্যাপের background-এর সাথে মেলে না (সাদা পট্টি), Android-এ ঠিক। (OU-064)
- প্রম্পট দেখালে বা সরালে পেছনের ছবির অবস্থান বদলে যায়। (OU-041)
- পিলের দুই পাশে ফাঁক অসম, অথবা পাশাপাশি icon-এর দৃশ্যমান মাপ ও label-এর অবস্থান ভিন্ন। (OU-043, OU-044, OU-059)
- Counter-এর পটভূমি অতিরিক্ত গাঢ় অথবা action icon এত হালকা যে চেনা কঠিন। (OU-045, OU-051)
- স্ক্রল শেষে শেষ সারি অনেকটা ওপরে থামে, নিচে অস্বাভাবিক ফাঁক থাকে। (OU-047, OU-062)
- Banner, তালিকা বা খালি অবস্থার উপাদানগুলোর মাঝে ফাঁক অসম, অথবা card-এর menu কিনারার খুব কাছে। (OU-050, OU-060, OU-061, OU-063)
- item যোগ করার পর পেজের কনটেন্ট বাড়ে কিন্তু পেজ scroll হয় না, তাই নিচের অংশ চেপে যায়। (AH-249)
- কম দেখা কাজের button আর confirm dialog (বাতিল, বন্ধ, মোছা) অ্যাপের design-এর বাইরে থেকে যায়। (AH-253)

### চেক আইটেম

- [ ] download icon, progress, delete dialog অ্যাপের সব জায়গায় (Download Manager, Tafseer, Translation, Audio) একই দেখায় কিনা। (QM-012, QM-040)
- [ ] একই কাজের button (permission, continue) সব পেজে একই radius ও style-এ কিনা। (DR-036)
- [ ] drawer/grid/footer-এর icon সব একই style-এ (dual-tone বনাম single-tone) কিনা। (QM-017, QM-040, QM-041, AH-097, AH-101, AH-109, AH-128, AH-170)
- [ ] প্রতিটা ট্যাপযোগ্য icon/loader-এ ট্যাপ করে ripple দেখা; বেমানান হলে রিপোর্ট। (QM-013, DR-009, DR-031, OU-006, AH-033)
- [ ] FAB, popup menu, selected card-এর shadow ডিজাইনের সাথে মেলে কিনা। (QM-014, QM-039, DR-007, AH-066, AH-187)
- [ ] খুব লম্বা নাম/টেক্সট দিলে wrap বা ellipsis হয়, নাকি স্ক্রিনের বাইরে যায়। (QM-060, DR-016, DR-029, AH-208, AH-209)
- [ ] ছোট স্ক্রিনের ডিভাইসে Calendar, Prayer Time কার্ড, তারিখের টেক্সট। (QM-036, DR-016)
- [ ] slider/card-এ লম্বা কনটেন্ট দিলে footnote/reference কাটা পড়ে কিনা। (DR-022, AH-027)
- [ ] zoom করা কনটেন্ট App Bar বা অন্য এলাকায় ঢুকে পড়ে কিনা। (QM-020)
- [ ] stat/metric grid সমান কলামে (2x2) কিনা, card-এর height কনটেন্টের সাথে মানানসই কিনা। (QM-037, QM-052, QM-068, QM-011)
- [ ] chart/axis label-এর মাঝে spacing আছে কিনা। (QM-045)
- [ ] প্রতিটা dialog আর bottom sheet-এর padding, header, অপ্রয়োজনীয় উপাদান। (AH-005, QM-006, QM-016, QM-029, OU-025, AH-094, AH-144, AH-147, AH-175)
- [ ] language list-এ সব ভাষার flag আছে কিনা, সাদা অংশওয়ালা flag-এ border আছে কিনা। (DR-003, DR-006, DR-008)
- [ ] number badge-এ ৩-৪ অঙ্কের সংখ্যা ফিট হয় কিনা। (OU-017)
- [ ] time picker-এ অব্যবহৃত keyboard input switcher আছে কিনা; "Go to…" ধরনের icon-এর দিক ঠিক কিনা। (DR-012, DR-014)
- [ ] RTL আরবি শব্দ আর পাশের LTR টেক্সট/সংখ্যার vertical alignment। (OU-015)
- [ ] chip, pill, tab label, icon+text বাটন আর toast-এ টেক্সট vertically মাঝখানে কিনা; আরবি ভাষায় আর iOS-এ আলাদা করে zoom করে দেখা। (AH-019, AH-024, AH-025, AH-198, AH-211, AH-181, OU-058)
- [ ] Tablet-এ প্রতিটা মূল পেজ portrait ও landscape দুটোতেই খোলা: কনটেন্ট পুরো প্রস্থ ব্যবহার করে কিনা, অর্ধেক স্ক্রিন ফাঁকা থাকে কিনা, কলাম বাড়ে কিনা। (AH-228…AH-235, AH-237…AH-239)
- [ ] Dark mode-এ প্রতিটা modal/bottom sheet খুলে button, radio/checkbox-এর unselected অবস্থা আর tab-এর ripple দেখা। (AH-033, AH-156, AH-158, AH-183)
- [ ] শেয়ার বাটন চেপে তৈরি হওয়া ছবিটা আলাদা স্ক্রিন ধরে দেখা: padding, row-এর vertical alignment, কোণা, branding; অ্যাপের bookmark/action icon ছবিতে আছে কিনা। (AH-060…AH-063, AH-091, AH-119)
- [ ] প্রতিটা segment toggle, accordion, dismiss বাটন আর list থেকে item সরার সময় animation আছে কিনা, অ্যাপের অন্য tab-এর slide-এর সাথে মেলে কিনা। (AH-042, AH-068, AH-086, AH-099, AH-199, AH-201)
- [ ] কোনো icon বা component নতুন ডিজাইনে বদলালে সেটা যত পেজে আছে সব খুলে মেলানো (Details বনাম Feed-এর settings icon)। (AH-160, AH-109, AH-192)
- [ ] সবচেয়ে লম্বা কনটেন্ট খুলে দেখা: শেষে পৌঁছে মূল action (tick, আগের/পরের) হাতের কাছে কিনা, নাকি আবার উপরে scroll করতে হয়। (AH-055, AH-141)
- [ ] প্রতিটা TextField: placeholder হালকা আর টাইপ করা লেখা গাঢ় কিনা, placeholder মাঝখানে কিনা, খালি রেখে save করলে field-এ লাল error state আসে কিনা, keyboard খুললে নিচের বাটন কোথায় যায়। (AH-084, AH-202, AH-149, AH-073)
- [ ] পেজ, sheet আর dialog-এর background, card-এর shadow/border/radius আর button-এর কোনা অ্যাপের বাকি জায়গার মতো? (OU-029, OU-034, OU-039, OU-040)
- [ ] Banner বা ad card-এর চওড়া নিচের card-এর সমান, আর উপরে-নিচে ফাঁক সমান? ছোট card-এর icon আর লেখা মাঝখানে, একপাশে বাড়তি ফাঁকা নেই? (OU-028, OU-037)
- [ ] Tablet মাপে প্রথম launch থেকে (onboarding সহ) প্রতিটা স্ক্রিন দেখুন: banner/ad card বাকি card-এর সমান চওড়া, উপাদানগুলো স্ক্রিনের মাপে বড় হয়েছে? (OU-065, OU-068, OU-071)
- [ ] iOS-এ প্রতিটা মূল স্ক্রিনের একদম নিচে home indicator এলাকা আর উপরে status bar-এর রং অ্যাপের রঙের সাথে মেলে (light ও dark)? (OU-064)
- [ ] প্রম্পট খোলা ও বন্ধ অবস্থায় card-এর কিনারা থেকে ছবির একই বিন্দুর দূরত্ব মাপুন। পুরো card সরেছে, নাকি ভেতরের ছবির অবস্থান বদলেছে? (OU-041)
- [ ] iOS ও Android-এ pill-এর উচ্চতা, চারপাশের ফাঁক ও arrow-এর মাপ দেখুন। Navigation bar-এ প্রতিটি icon-এর দৃশ্যমান মাপ ও label-এর baseline মেলান। (OU-043, OU-044, OU-059)
- [ ] একই থিমে সমতুল্য card-এর সঙ্গে counter-এর পটভূমির গাঢ়ত্ব এবং button-এর পটভূমির সঙ্গে icon-এর contrast আলাদা করে মেলান। (OU-045, OU-051)
- [ ] প্রতিটি tab-এ শেষ পর্যন্ত scroll করে ছাড়ুন। স্থির bar ও safe area বাদ দিয়ে শেষ সারির নিচের ফাঁক সাধারণ margin-এর সঙ্গে মেলান। (OU-047, OU-062)
- [ ] প্রতিটি Quick Access grid-এ এক ও দুই লাইনের label-এর সঙ্গে icon-এর দূরত্ব এবং ওপর-নিচের ফাঁক তুলনা করুন। (OU-049)
- [ ] App bar, banner, tab, search ও তালিকার মধ্যবর্তী ফাঁক মাপুন। Card-এর শিরোনাম ও menu-এর চারপাশের ফাঁক মেলান। খালি অবস্থায় icon, লেখা ও button-এর অবস্থান একই ধরনের স্ক্রিনের সঙ্গে তুলনা করুন। (OU-050, OU-060, OU-061, OU-063)
- [ ] প্রতিটা তালিকা-ওয়ালা পেজ ০, ১ আর অনেক item দিয়ে দেখুন, উপরে banner/header থাকা অবস্থায়: কিছু চেপে যায় না, পুরো পেজ scroll হয়? (AH-249)
- [ ] প্রতিটা ধ্বংসাত্মক কাজের button আর তার confirm dialog খুলে অ্যাপের অন্য confirm dialog-এর পাশে রাখুন: রং, কোনা, button-এর ক্রম আর font এক? (AH-253)

## 4. Localization (24)

অনুবাদ না হওয়া লেখা, লম্বা অনুবাদে layout ভাঙা, সময়/তারিখের ফরম্যাট।

**বাগ:** QM-001, QM-002, QM-044, QM-064…QM-067, QM-069, OU-007, OU-019, OU-021, AH-007…AH-011, AH-020…AH-023, AH-036, AH-037, AH-188, OU-057

### বারবার আসা প্যাটার্ন

- অ-ইংরেজি মোডে কিছু লেখা English-এ থেকে যায়: Toast, push notification, chart-এর মাসের নাম, ডেটা থেকে আসা নাম (translator)। (QM-044, QM-064…QM-067, AH-009, AH-011, AH-021, AH-022)
- লম্বা অনুবাদে layout ভাঙে: German শব্দ tab/button-এ overflow, বাংলা সপ্তাহের নামে line break। (QM-001, QM-002, OU-007, AH-036)
- একই জিনিসের label স্ক্রিনভেদে আলাদা শব্দে, আর লম্বা label ছোট স্ক্রিনে ঝুঁকি। (OU-019)
- সময় ডিভাইসের সেটিং না মেনে ২৪-ঘণ্টা ফরম্যাটে। (QM-069)
- পুরো একটা সেকেন্ডারি পেজ (download manager) localize করা হয়নি। (OU-021)
- RTL ভাষায় (আরবি) alignment ভাঙে: ইংরেজি fallback টেক্সট ডানে সারিবদ্ধ, পুরো পেজে অকারণ indent, দুই-তিন লাইনের title-এ leading icon সরে যায়। (AH-010, AH-020, AH-023)
- কিছু ভাষায় ডেটাই নেই: title ফাঁকা থেকে শুধু "1/1." দেখায়, subtitle আসে না, কনটেন্ট ইংরেজিতে পড়ে যায়, icon-এর অক্ষর বদলে যায়। (AH-037, AH-008, AH-009)
- ভাষা বদলের পর আগের ভাষার ডেটা থেকে যায় (search history)। (AH-007)
- অ্যাপ থেকে খোলা বাইরের web page অ্যাপের ভাষায় খোলে না (বাংলা অ্যাপ, ইংরেজি donation পেজ)। (AH-188)
- ইংরেজি ইন্টারফেসে একসঙ্গে একাধিক পঞ্জিকার তারিখ দেখানো নিয়ে নকশার প্রশ্ন ওঠে। (OU-042, OU-057)

### চেক আইটেম

- [ ] ভাষা বদলে প্রতিটা Toast/snackbar ট্রিগার করা (বিশেষ করে settings toggle-এর পর)। (QM-065)
- [ ] ভাষা বদলে push notification (daily, reminder) আসলে তার title/body কোন ভাষায়। (QM-066, QM-067)
- [ ] chart/graph-এর axis label, মাসের নাম অনূদিত কিনা। (QM-044)
- [ ] database থেকে আসা নাম (translator, subtitle) অ্যাপের ভাষায় দেখায় কিনা। (QM-064, AH-011, AH-021, AH-022)
- [ ] German-এর মতো লম্বা শব্দের ভাষায় bottom navigation label, card-এর action button। (QM-001, QM-002, AH-036)
- [ ] বাংলায় calendar-এর সপ্তাহের নাম এক লাইনে থাকে কিনা। (OU-007)
- [ ] একই ধারণার label (যেমন "হাদিস") সব স্ক্রিনে একই শব্দে কিনা। (OU-019)
- [ ] ডিভাইস ১২-ঘণ্টা ফরম্যাটে রেখে prayer time/সময় দেখা। (QM-069)
- [ ] download manager-এর মতো ভেতরের/কম ব্যবহৃত পেজও ভাষা বদলে দেখা। (OU-021)
- [ ] আরবি ভাষায় info পেজ (About, Sadaqah, Acknowledgement) আর লম্বা title-এর list: অনূদিত না হওয়া ইংরেজি লেখা কোন দিকে সারিবদ্ধ, icon ঠিক জায়গায় কিনা। (AH-010, AH-020, AH-023)
- [ ] প্রতিটা ভাষায় (Arabic, Urdu, Indonesian) একই বই → অধ্যায় → হাদিস খুলে title bar, subtitle, badge আর slider-এর লেখা ফাঁকা বা ইংরেজি কিনা। (AH-037, AH-008, AH-009, AH-021)
- [ ] ভাষা বদলে Search খুলে history আর popular chip কোন ভাষায়; অ্যাপের বাইরের link (donation, website) কোন ভাষায় খোলে। (AH-007, AH-188)
- [ ] ভাষা বদলে Home ও Calendar-এ কোন কোন পঞ্জিকার তারিখ দেখায় মিলিয়ে নিন। অতিরিক্ত তারিখ রাখা নিয়ে সিদ্ধান্ত না থাকলে নকশার প্রশ্ন হিসেবে রাখুন। (OU-042, OU-057)

## 5. Audio / Video / Download (14)

ডাউনলোড ব্যর্থতা ও অগ্রগতি, অডিও প্লেব্যাক, ভিডিও rotation, background player।

**বাগ:** QM-030…QM-033, DR-005, DR-010, DR-018, DR-019, DR-030, DR-032, DR-038, OU-023, AH-092, AH-123

### বারবার আসা প্যাটার্ন

- কিছু item-এর download ব্যর্থ হয়, শুধু Toast দেখায়। (QM-030)
- পেজ বা অ্যাপ ছাড়লে bulk download থেমে যায়। (dropped: আপাতত করা হবে না) (QM-031)
- ডাউনলোড করা অডিও অফলাইনে চলে না, ডাউনলোড করা ক্বারীতে fallback নেই। (dropped) (QM-032, QM-033)
- অডিও চলে না, generic "Unable to play audio"; ইন্টারনেট ফিরলেও পেজ না ছাড়া পর্যন্ত চলে না। (DR-005, DR-038)
- rotate/fullscreen করলে ভিডিও pause হয়ে শুরু থেকে চলে; subtitle জোর করে চালু। (DR-018, DR-019)
- download অগ্রগতি: শুধু spinner (শতাংশ/pause নেই), বা indicator অত্যন্ত ছোট। (DR-030, OU-023)
- সব ডাউনলোড শেষ হওয়ার পরও download বাটন আবার কাজ করে। (DR-032)
- background player-এর notification/lock screen UI: icon ফাঁকা, stop বাটন অর্থহীন, বাড়তি label। (DR-010)
- queue-তে একাধিক download থাকলে একটার Cancel চাপলে সবগুলো বাতিল হয়ে যায়। (AH-092, AH-123)

### চেক আইটেম

- [ ] "সব ডাউনলোড" চালিয়ে শেষ পর্যন্ত দেখা: কোনো item ব্যর্থ হয় কিনা, ব্যর্থ হলে retry আছে কিনা। (QM-030)
- [ ] download চলাকালে পেজ ছাড়া, অ্যাপ background-এ নেওয়া: চলতে থাকে কিনা। (QM-031)
- [ ] ডাউনলোড করা অডিও airplane mode-এ চালানো। (QM-032, QM-033)
- [ ] অফলাইনে play → error → ইন্টারনেট চালু → একই পেজে আবার play। (DR-038, DR-005)
- [ ] ভিডিও চলাকালে rotate ও fullscreen: position থাকে কিনা। (DR-019)
- [ ] ভিডিওতে subtitle বন্ধ করার উপায় আছে কিনা। (DR-018)
- [ ] download চলাকালে অগ্রগতি বোঝা যায় কিনা, pause/stop করা যায় কিনা, indicator-এর মাপ। (DR-030, OU-023)
- [ ] ডাউনলোড শেষ হলে বাটনের অবস্থা বদলায় কিনা; আবার চাপলে নতুন download শুরু হয় কিনা। (DR-032)
- [ ] background-এ অডিও চালিয়ে notification tray ও lock screen-এর player দেখা। (DR-010)
- [ ] ৩-৪টা বই একসাথে download-এ দিয়ে প্রথমটা, তারপর মাঝেরটা cancel করা: শুধু সেটাই থামে কিনা, বাকিগুলো চলে কিনা। (AH-092, AH-123)

## 6. Loading / Performance (26)

দেরিতে আসা কনটেন্ট, layout লাফানো, ভুল ধরনের loader, ধীরগতি।

**বাগ:** AH-001, QM-038, DR-015, DR-027, OU-009…OU-011, AH-028, AH-031, AH-039, AH-081, AH-085, AH-089, AH-106, AH-120, AH-124, AH-126, AH-136, AH-152, AH-159, AH-169, AH-185, AH-236, AH-240, OU-036, OU-052

### বারবার আসা প্যাটার্ন

- entry animation-এর কারণে একটা অংশ বাকি পেজের পরে আসে। (AH-001, AH-039, AH-159)
- দেরিতে আসা কনটেন্ট (translation, header image) ঝাঁকুনি দিয়ে layout সরায়। (QM-038, OU-011, AH-031)
- shimmer-এর বদলে default spinner/টেক্সট loader; skeleton আসল layout-এর সাথে মেলে না। (DR-027, DR-015, AH-031, AH-089, AH-106, AH-152, AH-236)
- আগের রিলিজের চেয়ে পেজ লোড ধীর, দীর্ঘক্ষণ skeleton। (OU-009)
- tab বদলালে font weight পাল্টে label/indicator কাঁপে। (OU-010)
- ডেটা আসার আগে এক ঝলক ভুল state: tab বদলালে বা search মুছলে empty state ঝলকায়; অ্যাপ খোলার সময় native splash-এর পর দ্বিতীয় splash ঝলক দেয়। (AH-124, AH-240)
- ধীর সাড়া ও lag: Dark mode toggle-এ পুরো অ্যাপ দেরিতে বদলায়, দ্রুত Next চাপলে স্ক্রিন আটকে আটকে যায়, প্রথমবার detail পেজ লোডে দেরি। (AH-085, AH-126, AH-120, AH-028)
- ডেটা লোড থাকা সত্ত্বেও shimmer: fast-scroll thumb ধরে রাখলে পুরো সময় ফাঁকা shimmer। (AH-081)
- একই কাজের loader দুই flow-তে দুই রকম (সব বই থেকে quiz বনাম এক বই থেকে quiz)। (AH-169, AH-185)
- পেজ খুলেও কনটেন্ট, খালি অবস্থার বার্তা বা error কিছুই আসে না, ধূসর স্ক্রিনে আটকে থাকে। (OU-052)

### চেক আইটেম

- [ ] home খুলে দেখা: banner/slider কি বাকি কনটেন্টের সাথে একসাথে আসে? (AH-001)
- [ ] detail page খোলার মুহূর্তে স্ক্রিন রেকর্ড করে দেখা: কনটেন্ট লাফায় কিনা (translation, header image)। (QM-038, OU-011)
- [ ] loading state কোন ধরনের: shimmer, নাকি spinner/"Loading…" টেক্সট? অ্যাপের বাকি অংশের সাথে মেলে কিনা। (DR-027, AH-169, AH-185)
- [ ] skeleton-এর alignment আসল layout-এর মতো কিনা। (DR-015, AH-031, AH-089, AH-106, AH-152)
- [ ] ভেতরের মডিউল খোলার সময় আগের রিলিজের সাথে তুলনা। (OU-009)
- [ ] tab দ্রুত বদলে দেখা label বা indicator কাঁপে কিনা। (OU-010)
- [ ] tab বদল, search clear আর cold start স্ক্রিন রেকর্ড করে frame ধরে দেখা: কনটেন্টের আগে empty state বা বাড়তি splash ঝলকায় কিনা। (AH-124, AH-240)
- [ ] Dark mode toggle করে সময় মাপা; reader-এ Next/Previous দ্রুত ৮-১০ বার চাপা; fast-scroll thumb ধরে টেনে রাখা। (AH-085, AH-126, AH-120, AH-081)
- [ ] Tablet-এ skeleton-এর item সংখ্যা স্ক্রিন ভরে কিনা (ফোনের ৩টা item বড় স্ক্রিনে কম পড়ে)। (AH-236)
- [ ] এক dialog বা sheet থেকে আরেকটা খুললে আগেরটা পুরো বন্ধ হয়ে তারপর পরেরটা আসে, মাঝে দুটো একসাথে দেখা যায় না? (OU-036)
- [ ] পেজ খুলে স্বাভাবিক লোডের সময় পার হলে কী দেখা যায় লিখুন। ফিরে আবার ঢুকে দেখুন। সাময়িক loading আর স্থায়ী ফাঁকা স্ক্রিন আলাদা করুন। (OU-052)

## 7. Navigation / Scroll (25)

notification থেকে ঢোকা, back আচরণ, একাধিক push, scroller লাফানো, transition।

**বাগ:** QM-042, QM-043, QM-046, QM-057, QM-058, QM-062, DR-020, DR-034, OU-012, AH-040, AH-046…AH-049, AH-054, AH-074, AH-088, AH-111, AH-133, AH-165, AH-189, AH-191, AH-207, OU-053, AH-252

### বারবার আসা প্যাটার্ন

- অ্যাপ terminated অবস্থায় notification ট্যাপ করলে আগে home লোড হয়, তারপর redirect। (QM-042, AH-040)
- বড় লিস্টে scroller লাফায়; alphabet scroller ভুল জায়গায় থামে, heading কাটে। (QM-043, QM-062, AH-054)
- double-back-to-exit-এর সময়সীমা Toast-এর দৃশ্যমানতার সাথে মেলে না। (QM-046)
- দ্রুত একাধিক ট্যাপে একই পেজ stack-এ একাধিকবার push হয়। (DR-034)
- page transition অন্য পেজগুলোর সাথে অসঙ্গত (Flash বনাম Slide)। (QM-057, AH-047, AH-133, AH-191)
- সরাসরি পেজে না নিয়ে মাঝখানে বড় bottom sheet। (QM-058)
- লম্বা লিস্টে scroll indicator নেই; scroll-এ App Bar hide হওয়া বন্ধ (রিগ্রেশন)। (DR-020, OU-012, AH-088)
- notification ট্যাপে একই পেজ দুবার push হয় (foreground, background, terminated তিন অবস্থাতেই); বের হতে দুবার back লাগে। (AH-048, AH-049)
- redirect-এর সময় আগে Home ঝলক দিয়ে তারপর গন্তব্য: notification থেকে cold start, permission দেওয়ার পর। (AH-040, AH-165)
- গন্তব্যে যাওয়ার পথ নেই: flashcard summary থেকে মূল হাদিসে, Downloaded tab থেকে Download Manager-এ, calendar-এ দূরে গিয়ে "আজ"-এ ফেরার বাটন নেই। (AH-189, AH-207, AH-111, AH-046)
- প্রথম স্ক্রিনে (language selection) system back চাপলে অ্যাপ বন্ধ/crash। (AH-074)
- একাধিক প্রবেশপথ থেকে একই ফিচার খুললে গন্তব্যের বদলে SQLite-এর টেবিল না পাওয়ার ত্রুটি দেখা যায়। (OU-053)
- কাজ শেষের success পেজে কোনো button নেই, শুধু back চেপে বের হতে হয়। (AH-252)

### চেক আইটেম

- [ ] অ্যাপ পুরোপুরি kill করে notification ট্যাপ: সরাসরি গন্তব্য পেজে যায় কিনা। (QM-042, AH-040, AH-049)
- [ ] সবচেয়ে বড় কনটেন্টে (আল-বাকারা) scrollbar টেনে আর ট্যাপ করে scroll। (QM-043)
- [ ] alphabet scroller: প্রতিটা অক্ষরে সঠিক জায়গায় থামে কিনা, heading কাটে কিনা, active অক্ষর ঠিক কিনা। (QM-062)
- [ ] home-এ back চেপে Toast চলে যাওয়ার পর আবার back: অ্যাপ বন্ধ হওয়া উচিত নয়। (QM-046)
- [ ] list item-এ খুব দ্রুত ৩-৪ বার ট্যাপ, তারপর back গুনে দেখা। (DR-034)
- [ ] প্রতিটা পেজে ঢোকার transition একই ধরনের কিনা। (QM-057, AH-047, AH-133, AH-191)
- [ ] একাধিক item থাকলে shortcut কোথায় নেয়: সরাসরি পেজ, নাকি অপ্রয়োজনীয় bottom sheet। (QM-058)
- [ ] স্ক্রিনের চেয়ে লম্বা লিস্টে scrollbar/নির্দেশক আছে কিনা; scroll-এ App Bar-এর আচরণ আগের মতো কিনা। (DR-020, OU-012, AH-088)
- [ ] notification ট্যাপের পর back গুনে দেখা, তিন অবস্থায় আলাদা করে: অ্যাপ সামনে খোলা (একই পেজ ও অন্য পেজ), background, kill করা। একবার back-এ আগের জায়গায় ফেরা উচিত। (AH-048, AH-049)
- [ ] permission gate পেরিয়ে বা notification থেকে ঢোকার মুহূর্তটা রেকর্ড করা: মাঝখানে Home দেখা যায় কিনা। (AH-040, AH-165)
- [ ] summary/result/random list থেকে খোলা item-এ মূল জায়গায় (বই, অধ্যায়) যাওয়ার অপশন আছে কিনা; লম্বা calendar/list-এ শুরুতে ফেরার shortcut। (AH-189, AH-207, AH-046)
- [ ] onboarding-এর প্রতিটা ধাপে system back চাপা: crash বা হঠাৎ বন্ধ হয় কিনা। (AH-074)
- [ ] Bottom navigation ও feature grid থেকে একই গন্তব্য আলাদা করে খুলে কনটেন্ট আসা পর্যন্ত দেখুন। SQLite ত্রুটি এলে বার্তা ও টেবিলের নাম রাখুন। অ্যাপ চালু থাকলে crash বলবেন না। (OU-053)
- [ ] প্রতিটা flow শেষ পর্যন্ত চালান: success পেজে এগোনোর বা বন্ধ করার button আছে? সেটা বা back চাপলে জমা দেওয়া form-এ না ফিরে ঠিক জায়গায় যায়? (AH-252)

## 8. Notification / Reminder / Widget (17)

reminder সেভ, নির্ধারিত সময়ে notification, permission শনাক্ত, home widget sync।

**বাগ:** AH-002…AH-004, DR-013, OU-026, OU-027, AH-050, AH-204…AH-206, AH-220, AH-222, OU-032, OU-033, OU-070, OU-072, OU-073

### বারবার আসা প্যাটার্ন

- reminder সেভ হয় না, বারবার generic "An error occurred"। (AH-002)
- সময় সেট করা থাকলেও নির্ধারিত সময়ে notification আসে না। (AH-003, AH-222)
- permission দেওয়া থাকা সত্ত্বেও "permission নেই" banner; banner-এর Settings বাটন কাজ করে না। (AH-004)
- notification tray-তে অ্যাপ icon ভুল রঙে। (DR-013)
- home screen widget পুরনো ডিজাইনে; অ্যাপে setting বদলালে widget আপডেট হয় না। (OU-026, OU-027)
- widget বসানোর পর preview-এর মতো দেখায় না (background artwork নেই, নিচে বাড়তি label); "Add to home screen" বাটন সরাসরি যোগ না করে শুধু নির্দেশনা দেখায়। (AH-204…AH-206)
- নির্দিষ্ট ডিভাইসে (Oppo F19s) এক ধরনের reminder আসে না, অথচ একই ডিভাইসে daily notification আসে। (AH-222)
- নির্ধারিত সময়ে notification আসে না। One Ummah-তে Android-এ Fajr আর iOS-এ Daily Reminder নিয়ে আলাদা রিপোর্ট ছিল। (OU-070, OU-072)
- Notification চাপলে শুধু অ্যাপ খোলে, সংশ্লিষ্ট পেজে যায় না। (OU-073)

### চেক আইটেম

- [ ] reminder bottom sheet থেকে সময় বেছে চালু করা: সেভ হয় কিনা, error toast আসে কিনা। (AH-002)
- [ ] ২-৩ মিনিট পরের সময় সেট করে অপেক্ষা (অ্যাপ background ও kill দুই অবস্থায়)। (AH-003, AH-222)
- [ ] permission allow আর deny দুই অবস্থায় reminder পেজের banner; banner-এর Settings বাটন system settings খোলে কিনা। (AH-004)
- [ ] notification tray-তে icon-এর রঙ ও আকৃতি। (DR-013)
- [ ] অ্যাপে মান বদলে (হিজরি তারিখ adjust) সাথে সাথে home widget মিলিয়ে দেখা; widget-এর ডিজাইন অ্যাপের বর্তমান ডিজাইনের সাথে মেলে কিনা। (OU-026, OU-027)
- [ ] প্রতিটা home widget picker-এর preview দেখে বসানো, তারপর দুটো পাশাপাশি মেলানো: background, লেখা, label; অ্যাপের ভেতরের "Add to home screen" বাটন কী করে। (AH-204…AH-206)
- [ ] নতুন ধরনের reminder অন্তত একটা Oppo/Vivo/Xiaomi ডিভাইসে পরীক্ষা, পুরোনো (daily) notification-এর পাশাপাশি। (AH-222)
- [ ] Reminder ২-৩ মিনিট পরের সময়ে দিলে সত্যিই আসে? permission-এর আসল অবস্থা, warning আর প্রতিটা switch/icon একই কথা বলে? (OU-032, OU-033)
- [ ] Android ও iOS-এ সময় বদলানো যায় এমন reminder ২–৩ মিনিট পরে দিন। অ্যাপ background-এ ও বন্ধ অবস্থায় আলাদা করে অপেক্ষা করুন। নির্দিষ্ট ওয়াক্তের ক্ষেত্রে alarm যাচাই করুন এবং ওয়াক্ত হলে ডেলিভারি দেখুন। শুধু alarm দেখে ডেলিভারি পাশ দেবেন না। আগের সেটিং ফিরিয়ে দিন। (OU-070, OU-072)
- [ ] অ্যাপ খোলা, background ও বন্ধ অবস্থায় notification চাপলে কোথায় যায় লিখুন। নির্দিষ্ট গন্তব্য ঠিক করা থাকলে সেটি মিলিয়ে নিন। গন্তব্য অনির্ধারিত হলে পণ্যের সিদ্ধান্ত হিসেবে রাখুন। (OU-073)

## 9. State / Logic / Interaction (50)

নতুন ক্যাটাগরি। ভুল default, জোড়া লাগা state, ভুল ডেটা কপি, আগেভাগে success, validation নেই, release-এ ফাঁকা স্ক্রিন।

**বাগ:** QM-010, QM-015, QM-027, QM-035, QM-059, DR-001, DR-002, DR-011, DR-023…DR-025, OU-002, OU-013, OU-016, OU-018, AH-015, AH-026, AH-029, AH-051, AH-057, AH-067, AH-072, AH-087, AH-096, AH-110, AH-113…AH-118, AH-149, AH-163, AH-167, AH-171, AH-172, AH-203, AH-212, AH-215, AH-217, AH-241, AH-242, AH-246, AH-247, OU-066, OU-069, OU-074, AH-248, AH-250, AH-251

### বারবার আসা প্যাটার্ন

- দুটো আলাদা UI state একে অপরকে প্রভাবিত করে (See More আর Tap to expand)। (QM-035)
- feature-এর default অবস্থা ভুল: প্রথমে কাজ করে না, setting একবার toggle করলে করে; বা অকারণে চালু থাকে। (OU-013, DR-011, AH-072)
- ভুল item-এর ডেটা: কপি করলে অন্য দোয়ার টেক্সট; ভাষা সিলেক্ট হয় না বা ভুল কনটেন্ট দেখায়। (DR-025, OU-016)
- কাজ শেষ হওয়ার আগেই success Toast। (DR-024)
- dismiss/close সাথে সাথে কাজ করে না, পেজ ঘুরে এলে তবে অদৃশ্য। (QM-010, QM-027)
- input validation নেই (নামের character limit)। (QM-059)
- একই কাজের দুটো control দুটোই navigate করায়; একসাথে দুটো popup। (DR-001, OU-002)
- online থাকা সত্ত্বেও কনটেন্ট লোড হয় না, empty state দেখায়; release mode-এ স্ক্রিন পুরো ফাঁকা। (DR-002, OU-018, AH-015, AH-029, AH-087, AH-203)
- Select All সব কিছু সিলেক্ট করে না, বিভ্রান্তিকর। (QM-015)
- জটিল layout-এ (Word by Word) টেক্সট সিলেক্ট/কপি এলোমেলো। (DR-023)
- কাজ সফল হলে কোনো feedback নেই: bookmark icon-এ ট্যাপ, note যোগ (card-এ indicator নেই), plan Pause/Continue, sign-in সফল। (AH-096, AH-113, AH-114, AH-212)
- bottom sheet/prompt বন্ধ করা যায় না: বাইরে ট্যাপে sheet যায় না, sign-in sheet বাতিল করার উপায় নেই। (AH-116, AH-117)
- ব্যতিক্রমী item বা চরম মানে ভাঙে: "ভূমিকা" অধ্যায়ে quiz বাটন নেই, 8/2607-এ progress 0%, হাতে বাছা দেশে আজকের নামাজে tick দেওয়া যায় না। (AH-163, AH-242, AH-110)
- update বা নতুন build-এর পর আচরণ বদল: list-এর ক্রম পাল্টে যায়, নতুন feature-এর tutorial আসে না। (AH-241, AH-247)
- একই বাটনে বারবার ট্যাপে Toast জমে একের পর এক আসতে থাকে। (AH-217)
- পুরো card চাপলেই অবস্থা বদলায় (mark/unmark), তাই scroll করতে গিয়ে ভুল ছোঁয়ায় ডেটা বদলে যায়। (OU-069)
- একই setting-এর switch দুই স্ক্রিনে দুই অবস্থা দেখায় (তালিকায় On, Manage-এ Off), switch Off থাকলেও কাজ চলে, বারবার toggle করলে error। (OU-074)
- Onboarding-এর সব ধাপ portrait-এ আটকে থাকে, বিশেষ করে tablet-এ। (OU-066)
- input-এ সর্বোচ্চ সীমা পেরোলে সর্বনিম্ন সীমার error দেখায় ("কমপক্ষে ১০"), তাই ইউজার বোঝে না আসলে কী ভুল। (AH-248)
- ফোন, email-এর মতো নির্দিষ্ট format-এর field যেকোনো চিহ্ন বা দৈর্ঘ্য নিয়ে নেয়। (AH-251)
- বাতিল/বন্ধ/মোছা নিশ্চিত করার পরও পুরোনো অবস্থা থাকে, একই কাজ আবার করার option আসে (server আর cache মেলে না)। (AH-250)

### চেক আইটেম

- [ ] একই পেজে দুটো expand/collapse control থাকলে একটা চালিয়ে অন্যটার অবস্থা দেখা। (QM-035)
- [ ] fresh install বা অ্যাপ restart-এর পর feature-এর default: setting-এ যা দেখায় আচরণ তাই কিনা। (OU-013, DR-011)
- [ ] লিস্টের মাঝের/শেষের card থেকে copy (শুধু আরবি, শুধু অনুবাদ, সম্পূর্ণ) করে paste মিলিয়ে দেখা, একাধিক ভাষায়। (DR-025)
- [ ] option list-এর প্রতিটা ভাষা সিলেক্ট করে দেখা: সিলেক্ট হয় কিনা, সঠিক কনটেন্ট আসে কিনা, ক্রম alphabetical কিনা। (OU-016)
- [ ] Share চেপে share sheet বাতিল করা: success Toast আসা উচিত নয়। (DR-024)
- [ ] banner/notice-এর X একবার চাপা: সাথে সাথে যায় কিনা। (QM-010, QM-027)
- [ ] নামের ঘরে খুব লম্বা টেক্সট দেওয়া: limit আছে কিনা। (QM-059)
- [ ] permission/onboarding sheet-এ toggle আর Continue আলাদা করে চাপা: কোনটা কী করে। (DR-001)
- [ ] fresh install-এ কনটেন্ট ছাড়া settings/পেজ খোলা: একসাথে একাধিক dialog আসে কিনা, কোন কনটেন্ট নেই তা বলে কিনা। (OU-002)
- [ ] release build-এ form/API-নির্ভর স্ক্রিন (Report Issue) খোলা; daily content online-এ লোড হয় কিনা, force close-এর পরও। (OU-018, DR-002, AH-029, AH-087)
- [ ] Select All চেপে দেখা সত্যিই সব অংশ সিলেক্ট হয় কিনা। (QM-015)
- [ ] Word by Word চালু রেখে long-press করে সিলেক্ট ও কপি, তারপর paste-এর ফরম্যাট। (DR-023)
- [ ] প্রতিটা action-এর (bookmark, pin, note save, pause/continue, sign-in) পর ইউজার কীভাবে জানল কাজ হয়েছে: icon বদল, indicator, নাকি Toast? কিছুই না থাকলে বাগ। (AH-096, AH-113, AH-114, AH-212)
- [ ] প্রতিটা bottom sheet আর OS prompt: বাইরে ট্যাপ, নিচে টানা আর back দিয়ে বন্ধ হয় কিনা; save-এর পর আগের sheet ফিরে আসে নাকি বন্ধ হয়, দুই জায়গায় একই আচরণ কিনা। (AH-116…AH-118)
- [ ] list-এর প্রথম/ব্যতিক্রমী item ("ভূমিকা", ০ নম্বর অধ্যায়) আর খুব ছোট অনুপাত (৮/২৬০৭) দিয়ে একই feature চালানো; location হাতে বদলে আজকের তারিখে action। (AH-163, AH-242, AH-110)
- [ ] একই বাটনে ১০ বার দ্রুত ট্যাপ করে Toast গোনা (একটাই আসা উচিত)। (AH-217)
- [ ] Tracker-এ radio বা checkbox এবং তার বাইরের লেখা ও ফাঁকা জায়গায় আলাদা করে চাপুন। শুধু control-এ চাপলে বদলানোর কথা থাকলে বাইরেও mark বদলায় কি? পরীক্ষার পর আগের অবস্থা ফিরিয়ে দিন। (OU-069)
- [ ] তালিকার স্ক্রিনে switch বদলে সাথে সাথে তার বিস্তারিত/Manage স্ক্রিনে ঢুকুন: দুই জায়গায় একই অবস্থা? উল্টো দিক থেকেও। দ্রুত ৫-৬ বার toggle করে error আসে কিনা, আর Off রেখে notification আসে কিনা দেখুন। (OU-074)
- [ ] auto-rotate চালু রেখে প্রতিটা flow-এর প্রথম স্ক্রিন থেকেই (onboarding, login) ডিভাইস ঘোরান, বিশেষ করে tablet-এ: বাকি অ্যাপ ঘুরলে এটাও ঘোরে? (OU-066)
- [ ] প্রতিটা সংখ্যার field-এ চারটা মান দিন: সর্বনিম্নের এক কম, সর্বনিম্ন, সর্বোচ্চ, সর্বোচ্চের এক বেশি (আর অনেক বেশি অঙ্ক)। প্রতিটা error কি ঠিক সেই ভুলটাই বলে? একই field দুই mode-এ থাকলে (এককালীন/মাসিক) দুটোতেই। (AH-248)
- [ ] ফোন, email, সংখ্যার field-এ ভুল format দিন (ডট, অক্ষর, মাঝে +, খুব ছোট, খুব লম্বা): submit আটকায় আর কারণ বলে? (AH-251)
- [ ] বাতিল, বন্ধ বা মোছা নিশ্চিত করার পর সাথে সাথে, পেজ থেকে বেরিয়ে ফিরে আর অ্যাপ বন্ধ করে খুলে দেখুন: option একবারেই গেছে, নতুন অবস্থা দেখায়? (AH-250)

## 10. Content / Copy / Product UX (53)

নতুন ক্যাটাগরি। ডেটার বানান ভুল, লেখার যতিচিহ্ন, অতিরিক্ত লম্বা label, নামের অসঙ্গতি, অপ্রয়োজনীয় বা অনুপস্থিত উপাদান। কোডের বাগ নয়, টেস্টারের চোখে ধরা পড়া বিষয়।

**বাগ:** QM-005, QM-007, QM-018, QM-024, QM-061, QM-071, DR-004, DR-017, DR-028, OU-003, OU-008, AH-006, AH-013, AH-014, AH-017, AH-032, AH-034, AH-035, AH-058, AH-059, AH-064, AH-070, AH-071, AH-095, AH-103, AH-104, AH-107, AH-108, AH-112, AH-121, AH-125, AH-127, AH-134, AH-139, AH-145, AH-148, AH-151, AH-168, AH-174, AH-190, AH-194, AH-197, AH-210, AH-213, AH-214, AH-216, AH-221, AH-224, AH-225, AH-243, OU-048, OU-054, OU-055

### বারবার আসা প্যাটার্ন

- ডেটাবেজের কনটেন্টে বানান/শব্দ ভুল। (QM-024, AH-032, AH-125, AH-243)
- লেখার যতিচিহ্ন/spacing: Toast-এর শেষে বাড়তি ডট, ড্যাশ আর উৎসের মাঝে space নেই। (QM-007, OU-003, AH-168, AH-194, AH-216)
- label অকারণে লম্বা। (DR-004, DR-017, AH-080, AH-134, OU-048)
- একই ফিচারের নাম দুই জায়গায় দুই রকম, ফিচার duplicate। (QM-018)
- অপ্রয়োজনীয় উপাদান: footer টেক্সট, সাধারণ ফিচারে tutorial overlay। (QM-071, OU-008, AH-059, AH-107, AH-127, AH-214)
- ফাঁকা জায়গা বা ফিচারের ভুল অবস্থান; টেস্টিং-এর জন্য developer options নেই। (QM-005, DR-028, QM-061)
- সাজেশন বা filter-এর option কাজে লাগে না: popular search-এর keyword-এ কোনো ফল নেই, grade filter-এ এমন option যা ওই বইতে নেই বা grade-ই নয়, সাজেশনের নম্বর অল্প বইতে আছে। (AH-006, AH-112, AH-058, AH-210, AH-013, AH-225)
- copy শ্রুতিকটু বা বিভ্রান্তিকর: "নামালে", "কালেকশন অ্যাড করুন", "আগের/পরের", notification-এর "Today is your sadaqa day", "Bookmark / Pin"। (AH-103, AH-104, AH-139, AH-174, AH-221, AH-224)
- একই তথ্য দুবার: badge-এও নম্বর title-এর শুরুতেও নম্বর, share card-এ অ্যাপের নাম দুবার, counter-এর নিচে আবার একই কথা। (AH-017, AH-064, AH-214)
- input-এর hint-এ "উদাহরণ:" বা "যেমন," prefix। (AH-145, AH-148, AH-151)
- ডেটাবেজ থেকে আসা লম্বা লেখার formatting পেজভেদে অসঙ্গত: section title bold নয়, কোথাও title নেই, কোথাও বাড়তি gap; নামের প্রথম অক্ষর ছোট হাতের। (AH-034, AH-035, AH-197, AH-032)
- নতুন বা জটিল feature-এ প্রথমবারের নির্দেশনা নেই; দরকারি তথ্য (বইভিত্তিক পড়ার সংখ্যা) দেখায় না। (AH-070, AH-071, AH-095, AH-121)
- যে ভাষা বা অবস্থায় প্রযোজ্য নয় সেখানেও option থাকে: আরবি ভাষায় Word by Word, এক বই বেছে "বই অনুযায়ী" sort। (AH-014, AH-059)
- একই সময়ের পাশে অপ্রয়োজনীয় AM/PM একাধিক card ও widget-এ থেকে যায়। (OU-054, OU-055)

### চেক আইটেম

- [ ] পরিচিত কনটেন্ট (সূরার প্রথম আয়াত, হরফে মুকাত্তাআত) অনুবাদ/উচ্চারণ পড়ে মিলিয়ে দেখা। (QM-024)
- [ ] প্রতিটা Toast/quote-এর শেষের যতিচিহ্ন আর ড্যাশের চারপাশের space। (QM-007, OU-003, AH-168, AH-194, AH-216)
- [ ] chip/button label ছোট করা যায় কিনা ("Dhaka, Bangladesh" → "Dhaka")। (DR-004, DR-017, AH-080, AH-134, OU-048)
- [ ] home grid আর drawer-এ একই ফিচারের নাম এক কিনা, duplicate আছে কিনা। (QM-018)
- [ ] home grid-এ ফাঁকা slot; tutorial/intro শুধু দরকারি জায়গায় আর প্রথম পেজে কিনা। (QM-005, OU-008)
- [ ] লিস্টের শেষে অপ্রয়োজনীয় footer টেক্সট; গুরুত্বপূর্ণ ফিচারে (Download Manager) সহজে পৌঁছানো যায় কিনা। (QM-071, DR-028)
- [ ] Popular Search আর suggestion-এর প্রতিটা chip ট্যাপ করা: ফল আসে কিনা। প্রতিটা ভাষায় আলাদা করে। (AH-006, AH-112, AH-225)
- [ ] এক বই বেছে search করে filter/sort sheet খোলা: প্রতিটা option ওই বইয়ের জন্য অর্থপূর্ণ কিনা; grade list-এ grade নয় এমন item আছে কিনা। (AH-058, AH-059, AH-210, AH-013)
- [ ] প্রতিটা নতুন string জোরে পড়া: কথ্য/আঞ্চলিক শব্দ, বিভ্রান্তিকর label, অল্প লেখা দুই লাইনে ভাঙে কিনা; notification-এর title/body সহ। (AH-103, AH-104, AH-139, AH-221)
- [ ] প্রতিটা TextField-এর hint পড়া: "উদাহরণ:", "যেমন," ধরনের prefix থাকা উচিত নয়। (AH-145, AH-148, AH-151)
- [ ] লেখক/প্রকাশক detail পেজ ৩-৪টা পাশাপাশি খুলে formatting মেলানো; বিষয়ের নামের capitalisation। (AH-034, AH-035, AH-197, AH-032)
- [ ] একই নম্বর বা নাম একই card-এ দুবার আছে কিনা (badge + title, logo + tagline, counter + subtitle)। (AH-017, AH-064, AH-214)
- [ ] ইংরেজিতে বইয়ের নামের বানান আর বহুবচন ("2 Hadit", "Abi Dawud") সব জায়গায় এক কিনা। (AH-125, AH-243)
- [ ] একই সময় Home, widget ও Calendar-এ মিলিয়ে দেখুন। One Ummah-র Prayer Time card ও widget-এ AM/PM বাদ দেওয়ার অনুরোধ ছিল। অন্য ক্ষেত্রে সংশ্লিষ্ট ফরম্যাট অনুসরণ করুন। (OU-054, OU-055)
