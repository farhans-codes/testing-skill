# Al Hadith

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-24, 490টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

বাগ: **253** (fixed 137, open 88, dropped 28)

## ক্যাটাগরি অনুযায়ী

| ক্যাটাগরি | বাগ | open |
|---|---|---|
| UI consistency / Layout | 104 | 33 |
| Content / Copy / Product UX | 39 | 17 |
| State / Logic / Interaction | 32 | 8 |
| Loading / Performance | 18 | 4 |
| Typography / Font | 16 | 6 |
| Navigation / Scroll | 15 | 6 |
| Localization | 12 | 11 |
| Notification / Reminder / Widget | 9 | 3 |
| Offline / Empty state | 6 | 0 |
| Audio / Video / Download | 2 | 0 |

## এই অ্যাপে যে প্যাটার্ন দেখা গেছে

**UI consistency / Layout**

- একই component স্ক্রিনভেদে আলাদা ডিজাইনে (download icon/progress/delete dialog, button shape, icon style, header card)। (AH-192, AH-182, AH-109, AH-128)
- icon, loader, clock dial বা button-এ অপ্রয়োজনীয় ripple/splash। (AH-033)
- FAB, dropdown menu বা selected card-এ অতিরিক্ত shadow। (AH-066, AH-187)
- টেক্সট overflow, clipping বা অনাকাঙ্ক্ষিত ellipsis (লম্বা নাম, তারিখ, button label, footnote, zoom করা কনটেন্ট)। (AH-027, AH-208, AH-209)
- grid/card-এর alignment, কলাম সংখ্যা বা height অসঙ্গত; label গায়ে গায়ে লেগে থাকে। (AH-063, AH-153, AH-196)
- dialog/bottom sheet অগোছালো: spacing, অপ্রয়োজনীয় তথ্য বা বার। (AH-005, AH-094, AH-144, AH-146, AH-147, AH-175)
- platform-এর default widget-এর অব্যবহৃত অংশ বা ভুল দিকের icon থেকে যায়। (AH-090, AH-102)
- icon-এর পাশের টেক্সট বা chip/pill/tab/button/toast-এর ভেতরের টেক্সট vertically center নয়, নিচে নেমে বা উপরে উঠে থাকে; আরবি ভাষায় আর iOS-এ বেশি। (AH-018, AH-019, AH-024, AH-025, AH-198, AH-202, AH-211, AH-179…AH-181)
- Tablet-এ পেজ ফোনের layout-ই টেনে দেখায়; landscape-এ পেজ স্ক্রিনের অর্ধেক জুড়ে থাকে। এক session-এ ১২টা পেজে। (AH-228…AH-235, AH-237…AH-239)
- Light mode-এ ঠিক, Dark mode-এ বেমানান: modal-এর button-এর রং, unselected radio-র contrast, tab-এর সবুজ ripple। (AH-033, AH-156, AH-158, AH-183)
- শেয়ার করা ছবির (share image) layout: টেক্সট top-aligned, কলামের gap, গায়ে গায়ে লাগা লেখা, কোণার radius বোঝা যায় না, overlay icon ছবিতে চলে আসে। (AH-060…AH-063, AH-091, AH-119)
- toggle/tab/expand/dismiss-এ animation নেই বা slide-এর বদলে flash: Week/Month, Arabic/Word by Word, accordion, chart, banner বন্ধ হওয়া, list item সরে যাওয়া। (AH-042, AH-068, AH-086, AH-099, AH-199, AH-201)
- redesign-এর পর কিছু জায়গা পুরোনো style-এ থেকে যায়: এক পেজে নতুন icon পাশের পেজে পুরোনো, পুরোনো ধাঁচের popup/dropdown/dialog button। (AH-160, AH-137, AH-150, AH-132, AH-105)
- লম্বা কনটেন্টে action control ভুল জায়গায়: "পড়া হয়েছে" tick কার্ডের মাথায়, আগের/পরের বাটন অনেক নিচে, multi-select-এর action শুধু App Bar-এ। (AH-055, AH-141, AH-161)
- input-এর placeholder টাইপ করা লেখার চেয়ে গাঢ়, বা box-এর ভেতরে নিচে নেমে থাকে; keyboard এলে নিচের বাটন সরে যায়। (AH-084, AH-202, AH-073)
- ভুল বা বিভ্রান্তিকর রং/icon: submit-এর আগেই option সবুজ, Facebook বাটনে Home icon, দুই empty state-এ একই illustration। (AH-043, AH-154, AH-093)
- item যোগ করার পর পেজের কনটেন্ট বাড়ে কিন্তু পেজ scroll হয় না, তাই নিচের অংশ চেপে যায়। (AH-249)
- কম দেখা কাজের button আর confirm dialog (বাতিল, বন্ধ, মোছা) অ্যাপের design-এর বাইরে থেকে যায়। (AH-253)

**Content / Copy / Product UX**

- ডেটাবেজের কনটেন্টে বানান/শব্দ ভুল। (AH-032, AH-125, AH-243)
- লেখার যতিচিহ্ন/spacing: Toast-এর শেষে বাড়তি ডট, ড্যাশ আর উৎসের মাঝে space নেই। (AH-168, AH-194, AH-216)
- label অকারণে লম্বা। (AH-080, AH-134)
- অপ্রয়োজনীয় উপাদান: footer টেক্সট, সাধারণ ফিচারে tutorial overlay। (AH-059, AH-107, AH-127, AH-214)
- সাজেশন বা filter-এর option কাজে লাগে না: popular search-এর keyword-এ কোনো ফল নেই, grade filter-এ এমন option যা ওই বইতে নেই বা grade-ই নয়, সাজেশনের নম্বর অল্প বইতে আছে। (AH-006, AH-112, AH-058, AH-210, AH-013, AH-225)
- copy শ্রুতিকটু বা বিভ্রান্তিকর: "নামালে", "কালেকশন অ্যাড করুন", "আগের/পরের", notification-এর "Today is your sadaqa day", "Bookmark / Pin"। (AH-103, AH-104, AH-139, AH-174, AH-221, AH-224)
- একই তথ্য দুবার: badge-এও নম্বর title-এর শুরুতেও নম্বর, share card-এ অ্যাপের নাম দুবার, counter-এর নিচে আবার একই কথা। (AH-017, AH-064, AH-214)
- input-এর hint-এ "উদাহরণ:" বা "যেমন," prefix। (AH-145, AH-148, AH-151)
- ডেটাবেজ থেকে আসা লম্বা লেখার formatting পেজভেদে অসঙ্গত: section title bold নয়, কোথাও title নেই, কোথাও বাড়তি gap; নামের প্রথম অক্ষর ছোট হাতের। (AH-034, AH-035, AH-197, AH-032)
- নতুন বা জটিল feature-এ প্রথমবারের নির্দেশনা নেই; দরকারি তথ্য (বইভিত্তিক পড়ার সংখ্যা) দেখায় না। (AH-070, AH-071, AH-095, AH-121)
- যে ভাষা বা অবস্থায় প্রযোজ্য নয় সেখানেও option থাকে: আরবি ভাষায় Word by Word, এক বই বেছে "বই অনুযায়ী" sort। (AH-014, AH-059)

**State / Logic / Interaction**

- feature-এর default অবস্থা ভুল: প্রথমে কাজ করে না, setting একবার toggle করলে করে; বা অকারণে চালু থাকে। (AH-072)
- online থাকা সত্ত্বেও কনটেন্ট লোড হয় না, empty state দেখায়; release mode-এ স্ক্রিন পুরো ফাঁকা। (AH-015, AH-029, AH-087, AH-203)
- কাজ সফল হলে কোনো feedback নেই: bookmark icon-এ ট্যাপ, note যোগ (card-এ indicator নেই), plan Pause/Continue, sign-in সফল। (AH-096, AH-113, AH-114, AH-212)
- bottom sheet/prompt বন্ধ করা যায় না: বাইরে ট্যাপে sheet যায় না, sign-in sheet বাতিল করার উপায় নেই। (AH-116, AH-117)
- ব্যতিক্রমী item বা চরম মানে ভাঙে: "ভূমিকা" অধ্যায়ে quiz বাটন নেই, 8/2607-এ progress 0%, হাতে বাছা দেশে আজকের নামাজে tick দেওয়া যায় না। (AH-163, AH-242, AH-110)
- update বা নতুন build-এর পর আচরণ বদল: list-এর ক্রম পাল্টে যায়, নতুন feature-এর tutorial আসে না। (AH-241, AH-247)
- একই বাটনে বারবার ট্যাপে Toast জমে একের পর এক আসতে থাকে। (AH-217)
- input-এ সর্বোচ্চ সীমা পেরোলে সর্বনিম্ন সীমার error দেখায় ("কমপক্ষে ১০"), তাই ইউজার বোঝে না আসলে কী ভুল। (AH-248)
- ফোন, email-এর মতো নির্দিষ্ট format-এর field যেকোনো চিহ্ন বা দৈর্ঘ্য নিয়ে নেয়। (AH-251)
- বাতিল/বন্ধ/মোছা নিশ্চিত করার পরও পুরোনো অবস্থা থাকে, একই কাজ আবার করার option আসে (server আর cache মেলে না)। (AH-250)

**Loading / Performance**

- entry animation-এর কারণে একটা অংশ বাকি পেজের পরে আসে। (AH-001, AH-039, AH-159)
- দেরিতে আসা কনটেন্ট (translation, header image) ঝাঁকুনি দিয়ে layout সরায়। (AH-031)
- shimmer-এর বদলে default spinner/টেক্সট loader; skeleton আসল layout-এর সাথে মেলে না। (AH-031, AH-089, AH-106, AH-152, AH-236)
- ডেটা আসার আগে এক ঝলক ভুল state: tab বদলালে বা search মুছলে empty state ঝলকায়; অ্যাপ খোলার সময় native splash-এর পর দ্বিতীয় splash ঝলক দেয়। (AH-124, AH-240)
- ধীর সাড়া ও lag: Dark mode toggle-এ পুরো অ্যাপ দেরিতে বদলায়, দ্রুত Next চাপলে স্ক্রিন আটকে আটকে যায়, প্রথমবার detail পেজ লোডে দেরি। (AH-085, AH-126, AH-120, AH-028)
- ডেটা লোড থাকা সত্ত্বেও shimmer: fast-scroll thumb ধরে রাখলে পুরো সময় ফাঁকা shimmer। (AH-081)
- একই কাজের loader দুই flow-তে দুই রকম (সব বই থেকে quiz বনাম এক বই থেকে quiz)। (AH-169, AH-185)

**Typography / Font**

- Title আর subtitle-এর hierarchy উল্টে যায়: title ছোট, subtitle সমান বা বড়। (AH-076, AH-077, AH-142)
- ভাষা অনুযায়ী ভুল font family: English সংখ্যা/AM-PM বাংলা font-এ, বাংলা মোডে English অপশন ভাঙা, উর্দু font apply হয় না বা অক্ষর আলাদা হয়ে যায়। (AH-226, AH-227)
- একই ধরনের কনটেন্টে ভিন্ন font size বা weight (এক সূরা ছোট, আরেকটা বড়; শেষ লাইন বেশি bold)। (AH-195)
- টেক্সট এত ছোট যে পড়া যায় না ("আরও দেখুন", morphological description)। (AH-012)
- glyph ভাঙা: আরবি লাম-আলিফ (لا) ও কমা ভেঙে যায়, আরবি টেক্সটে বাড়তি দাগ, বাংলা মাত্রা অক্ষরের মাঝে আলাদা হয়ে যায়। (AH-078, AH-135, AH-143, AH-200)
- একটা পেজ বা dialog-এর font বাকি অ্যাপের চেয়ে অস্বাভাবিক বড় (location permission পেজ, "Go to Hadith" popup); global text style লাগেনি। (AH-052, AH-075, AH-083)
- আরবি ভাষায় সংখ্যা ভুল font-এ বা উল্টাপাল্টা রেন্ডার হয় (Note sheet, Create Plan-এর field)। (AH-226, AH-227)

**Navigation / Scroll**

- অ্যাপ terminated অবস্থায় notification ট্যাপ করলে আগে home লোড হয়, তারপর redirect। (AH-040)
- বড় লিস্টে scroller লাফায়; alphabet scroller ভুল জায়গায় থামে, heading কাটে। (AH-054)
- page transition অন্য পেজগুলোর সাথে অসঙ্গত (Flash বনাম Slide)। (AH-047, AH-133, AH-191)
- লম্বা লিস্টে scroll indicator নেই; scroll-এ App Bar hide হওয়া বন্ধ (রিগ্রেশন)। (AH-088)
- notification ট্যাপে একই পেজ দুবার push হয় (foreground, background, terminated তিন অবস্থাতেই); বের হতে দুবার back লাগে। (AH-048, AH-049)
- redirect-এর সময় আগে Home ঝলক দিয়ে তারপর গন্তব্য: notification থেকে cold start, permission দেওয়ার পর। (AH-040, AH-165)
- গন্তব্যে যাওয়ার পথ নেই: flashcard summary থেকে মূল হাদিসে, Downloaded tab থেকে Download Manager-এ, calendar-এ দূরে গিয়ে "আজ"-এ ফেরার বাটন নেই। (AH-189, AH-207, AH-111, AH-046)
- প্রথম স্ক্রিনে (language selection) system back চাপলে অ্যাপ বন্ধ/crash। (AH-074)
- কাজ শেষের success পেজে কোনো button নেই, শুধু back চেপে বের হতে হয়। (AH-252)

**Localization**

- অ-ইংরেজি মোডে কিছু লেখা English-এ থেকে যায়: Toast, push notification, chart-এর মাসের নাম, ডেটা থেকে আসা নাম (translator)। (AH-009, AH-011, AH-021, AH-022)
- লম্বা অনুবাদে layout ভাঙে: German শব্দ tab/button-এ overflow, বাংলা সপ্তাহের নামে line break। (AH-036)
- RTL ভাষায় (আরবি) alignment ভাঙে: ইংরেজি fallback টেক্সট ডানে সারিবদ্ধ, পুরো পেজে অকারণ indent, দুই-তিন লাইনের title-এ leading icon সরে যায়। (AH-010, AH-020, AH-023)
- কিছু ভাষায় ডেটাই নেই: title ফাঁকা থেকে শুধু "1/1." দেখায়, subtitle আসে না, কনটেন্ট ইংরেজিতে পড়ে যায়, icon-এর অক্ষর বদলে যায়। (AH-037, AH-008, AH-009)
- ভাষা বদলের পর আগের ভাষার ডেটা থেকে যায় (search history)। (AH-007)
- অ্যাপ থেকে খোলা বাইরের web page অ্যাপের ভাষায় খোলে না (বাংলা অ্যাপ, ইংরেজি donation পেজ)। (AH-188)

**Notification / Reminder / Widget**

- reminder সেভ হয় না, বারবার generic "An error occurred"। (AH-002)
- সময় সেট করা থাকলেও নির্ধারিত সময়ে notification আসে না। (AH-003, AH-222)
- permission দেওয়া থাকা সত্ত্বেও "permission নেই" banner; banner-এর Settings বাটন কাজ করে না। (AH-004)
- widget বসানোর পর preview-এর মতো দেখায় না (background artwork নেই, নিচে বাড়তি label); "Add to home screen" বাটন সরাসরি যোগ না করে শুধু নির্দেশনা দেখায়। (AH-204…AH-206)
- নির্দিষ্ট ডিভাইসে (Oppo F19s) এক ধরনের reminder আসে না, অথচ একই ডিভাইসে daily notification আসে। (AH-222)

**Offline / Empty state**

- অফলাইনে শুধু generic "Failed to load / Could not load" + Retry; কারণ (ইন্টারনেট নেই) বলা হয় না, illustration নেই। (AH-162)
- ভুল কারণ দেখায়: আসলে ইন্টারনেট দরকার, কিন্তু মেসেজ বলে "ডাটাবেস নেই" বা শুধু ডেটাবেজ ডাউনলোডের কথা। (AH-065)
- অফলাইন error দেখানোর মাধ্যম স্ক্রিনভেদে আলাদা (কোথাও Toast, কোথাও inline লাল টেক্সট, কোথাও আলাদা error স্ক্রিনে নিয়ে যায়)। (AH-030)
- error-এর জায়গায় technical exception সরাসরি Toast-এ (`DioException`, `PlatformException`): download-এর মাঝপথে নেট কাটলে, বা অ্যাপ খোলার সময়। (AH-245, AH-026)

**Audio / Video / Download**

- queue-তে একাধিক download থাকলে একটার Cancel চাপলে সবগুলো বাতিল হয়ে যায়। (AH-092, AH-123)

## স্ক্রিন/এলাকা অনুযায়ী বাগ

Path-এর প্রতিটা ধাপ ধরে (Home বাদে), তাই একটা বাগ একাধিক সারিতে আসে। আপনার স্ক্রিনের নাম এখানে খুঁজুন; যে এলাকায় বেশি বাগ, সেখানে বদল হলে বেশি সময় দিন। একবারই আসা ধাপ বাদ দেওয়া হয়েছে যদি সেটা Path-এর প্রথম ধাপ না হয়।

| এলাকা | বাগ | ক্যাটাগরি | id |
|---|---|---|---|
| Hadith | 59 | UI consistency, Content, State | AH-018, AH-019, AH-022…AH-025, AH-039, AH-103, AH-113…AH-120, AH-135…AH-150, AH-153, AH-156, AH-162, AH-163, AH-167, AH-168, AH-184…AH-197, AH-216, AH-217, AH-224…AH-227, AH-244 |
| Chapter | 21 | UI consistency, Typography, Loading | AH-012, AH-014, AH-037, AH-053, AH-054, AH-077…AH-082, AH-117, AH-136…AH-140, AH-146, AH-150, AH-159, AH-199 |
| Hadith Detail Page | 19 | UI consistency, State, Typography | AH-037, AH-077…AH-082, AH-113…AH-115, AH-118, AH-119, AH-141, AH-142, AH-144, AH-145, AH-147…AH-149 |
| Search | 18 | Content, UI consistency, Localization | AH-006, AH-007, AH-018, AH-019, AH-058, AH-059, AH-107, AH-112, AH-133, AH-198, AH-208…AH-213, AH-225, AH-239 |
| Hadith Book | 13 | UI consistency, Typography, Content | AH-012, AH-014, AH-015, AH-017, AH-053, AH-054, AH-077…AH-082, AH-085 |
| Hadith Detail | 13 | UI consistency, Content, State | AH-014, AH-117, AH-137…AH-140, AH-146, AH-150, AH-153, AH-156, AH-159, AH-207, AH-226 |
| Collection | 9 | UI consistency, State, Loading | AH-005, AH-033, AH-099, AH-100, AH-117, AH-124, AH-125, AH-146, AH-202 |
| অন্যান্য অপশন | 9 | UI consistency, State, Content | AH-118, AH-119, AH-144, AH-145, AH-147…AH-149, AH-182, AH-183 |
| Plan | 8 | UI consistency, Notification, Content | AH-004, AH-093…AH-097, AH-122, AH-234 |
| Hadith Details | 8 | UI consistency, Localization, Navigation | AH-021, AH-053, AH-054, AH-103, AH-116, AH-120, AH-143, AH-199 |
| Hadith Feed | 8 | State, UI consistency, Loading | AH-056, AH-057, AH-152, AH-167, AH-168, AH-170…AH-172 |
| Drawer Menu | 7 | Content, Notification, Localization | AH-003, AH-020, AH-028, AH-034, AH-035, AH-128, AH-197 |
| Subject-wise Hadith | 7 | Loading, Content | AH-031, AH-032, AH-089, AH-106…AH-108, AH-236 |
| Monthly Calendar | 7 | UI consistency, Content | AH-060…AH-064, AH-090, AH-091 |
| Book | 7 | UI consistency, Loading, Typography | AH-136, AH-195, AH-196, AH-199, AH-216, AH-217, AH-244 |
| ওয়াক্ত | 7 | UI consistency, Navigation | AH-165, AH-166, AH-177…AH-181 |
| Sadaqa | 6 | Notification, UI consistency, Content | AH-002, AH-220…AH-223, AH-228 |
| Settings | 6 | Notification, Content, State | AH-003, AH-014, AH-026, AH-105, AH-126, AH-206 |
| Chapter List | 6 | Typography, State, Content | AH-015…AH-017, AH-038, AH-226, AH-244 |
| Profile | 6 | UI consistency, State, Content | AH-029, AH-101, AH-109, AH-214, AH-215, AH-238 |
| পরিকল্পনা | 6 | UI consistency, Navigation, Content | AH-048, AH-049, AH-071, AH-175, AH-176, AH-249 |
| Share | 6 | UI consistency, Content, State | AH-060…AH-064, AH-067 |
| Quiz | 6 | UI consistency, Content, Loading | AH-103, AH-185, AH-218, AH-219, AH-232, AH-242 |
| App Launch | 5 | State, UI consistency, Navigation | AH-026, AH-072…AH-074, AH-240 |
| Bottom Navigation | 5 | UI consistency, Offline, Loading | AH-030, AH-099…AH-101, AH-124 |
| Calendar (ক্যালেন্ডার) | 5 | UI consistency, Content | AH-060…AH-064 |
| Drawer | 4 | Localization, Content, UI consistency | AH-010, AH-011, AH-013, AH-129 |
| Detail Page | 4 | Content, UI consistency, State | AH-035, AH-196, AH-216, AH-217 |
| Plan Details | 4 | Navigation, UI consistency, Offline | AH-048, AH-049, AH-055, AH-122 |
| Waqt | 4 | UI consistency, Typography | AH-075, AH-131, AH-132, AH-229 |
| Feed | 4 | State, Navigation, Offline | AH-087, AH-088, AH-184, AH-231 |
| Calendar | 4 | UI consistency | AH-090, AH-091, AH-193, AH-230 |
| Options | 4 | UI consistency, State, Content | AH-117, AH-139, AH-146, AH-150 |
| Flashcard | 4 | UI consistency, Navigation, Content | AH-130, AH-155, AH-189, AH-190 |
| Sadaqa Reminder | 4 | Notification, Content, UI consistency | AH-220…AH-223 |
| সাদাকা | 4 | State, Navigation, UI consistency | AH-250…AH-253 |
| Hadith Reading Planner | 3 | Notification, UI consistency, Offline | AH-004, AH-093, AH-122 |
| আজকের হাদিস | 3 | UI consistency, Navigation | AH-040, AH-041, AH-164 |
| ক্যালেন্ডার | 3 | UI consistency, Navigation | AH-045, AH-046, AH-173 |
| মাসিক ক্যালেন্ডার | 3 | UI consistency, Navigation | AH-045, AH-046, AH-173 |
| Download Manager | 3 | State, UI consistency, Audio | AH-051, AH-102, AH-123 |
| Search Results | 3 | Content | AH-058, AH-059, AH-213 |
| হাদিস পড়ার প্ল্যান | 3 | Content | AH-071, AH-121, AH-151 |
| Language Selection Screen | 3 | State, UI consistency, Navigation | AH-072…AH-074 |
| Three-dot Menu | 3 | UI consistency, State | AH-080, AH-096, AH-097 |
| Plan Detail | 3 | Content, State, UI consistency | AH-095…AH-097 |
| (path নেই) | 3 | UI consistency, State | AH-110, AH-157, AH-158 |
| নোট তৈরি করুন | 3 | UI consistency, Content, State | AH-147…AH-149 |
| নতুন প্ল্যান তৈরি | 3 | UI consistency, Content | AH-151, AH-175, AH-176 |
| রেফারেন্স দেখুন | 3 | UI consistency | AH-166, AH-177, AH-178 |
| Sadaqah | 3 | UI consistency, Localization | AH-186…AH-188 |
| Home | 2 | Loading, Content | AH-001, AH-127 |
| Notification Settings | 2 | Notification, UI consistency | AH-003, AH-105 |
| Daily Hadith Slider | 2 | Localization, UI consistency | AH-009, AH-027 |
| Tahqiq | 2 | Localization, Content | AH-011, AH-013 |
| Subject-wise Hadith (الأحاديث حسب الموضوع) | 2 | Localization | AH-022, AH-023 |
| About Writers | 2 | Loading, Content | AH-028, AH-034 |
| Writer Detail | 2 | Loading, Content | AH-028, AH-034 |
| কুইজ | 2 | UI consistency | AH-043, AH-044 |
| হাদিস কুইজ | 2 | UI consistency | AH-043, AH-044 |
| চলমান | 2 | Navigation | AH-048, AH-049 |
| More Options Bottom Sheet | 2 | UI consistency, State | AH-053, AH-172 |
| বিষয়ভিত্তিক হাদিস | 2 | Offline, UI consistency | AH-065, AH-066 |
| প্রোফাইল | 2 | UI consistency | AH-068, AH-069 |
| হাদিস ফ্ল্যাশ কার্ড | 2 | Content | AH-070, AH-174 |
| Tahkik | 2 | Typography, UI consistency | AH-076, AH-235 |
| Jump | 2 | Typography, UI consistency | AH-083, AH-084 |
| Latest | 2 | UI consistency, State | AH-086, AH-241 |
| Hadith Quiz | 2 | Content, Loading | AH-104, AH-169 |
| Sahih Bukhari | 2 | State, Typography | AH-116, AH-143 |
| Experimental Feature Dialog | 2 | State, Typography | AH-116, AH-143 |
| Bookmarks | 2 | Content, UI consistency | AH-125, AH-202 |
| Hadith Details Page | 2 | Typography, Loading | AH-135, AH-136 |
| কালেকশন | 2 | UI consistency, Content | AH-144, AH-145 |
| নতুন কালেকশন তৈরি করুন | 2 | UI consistency, Content | AH-144, AH-145 |
| ডাউনলোড ম্যানেজার | 2 | UI consistency, Offline | AH-161, AH-245 |
| Sahih Muslim | 2 | Offline, State | AH-162, AH-163 |
| নিষিদ্ধ সময় | 2 | UI consistency | AH-166, AH-181 |
| তারিখ বেছে নিন | 2 | UI consistency | AH-175, AH-176 |
| নিষিদ্ধ সময় | 2 | UI consistency | AH-177, AH-178 |
| সালাত ট্র্যাকিং প্রগ্রেস | 2 | UI consistency | AH-179, AH-180 |
| হাদিস ফিড | 2 | UI consistency | AH-182, AH-183 |
| বুকমার্ক | 2 | UI consistency | AH-182, AH-183 |
| পিন | 2 | UI consistency | AH-182, AH-183 |
| Qibla | 2 | UI consistency | AH-192, AH-237 |
| Prayer Times | 2 | UI consistency | AH-192, AH-201 |
| Device Home Screen | 2 | Notification | AH-204, AH-205 |
| Al Hadith Widgets | 2 | Notification | AH-204, AH-205 |
| Flashcards | 2 | Navigation, UI consistency | AH-207, AH-233 |
| Other Options | 2 | Navigation, Content | AH-207, AH-224 |
| Surah | 2 | Content, State | AH-216, AH-217 |
| আমার মাসিক সাদাকা | 2 | State, UI consistency | AH-250, AH-253 |
| সদস্যের তথ্য | 2 | State, Navigation | AH-251, AH-252 |
| Hadith Book List | 1 | Localization | AH-008 |
| Sunan Ibn Majah | 1 | Typography | AH-016 |
| Daily Hadith (حديث اليوم) | 1 | Localization | AH-021 |
| Download & Storage (Unduhan & Penyimpanan) | 1 | Localization | AH-036 |
| Hadith Book (e.g., Shahih Bukhari) | 1 | Localization | AH-037 |
| Hadith Book (e.g., Shahih Bukhari | 1 | Typography | AH-038 |
| System Notification | 1 | Navigation | AH-040 |
| তাহকিক | 1 | UI consistency | AH-042 |
| Any Page (Feature | 1 | Navigation | AH-047 |
| Device Notification Tray | 1 | Notification | AH-050 |
| Menu | 1 | Typography | AH-052 |
| Planning (পরিকল্পনা) | 1 | UI consistency | AH-055 |
| হাদিস রিলস | 1 | State | AH-067 |
| ফ্ল্যাশকার্ড | 1 | Content | AH-070 |
| Apps | 1 | Loading | AH-089 |
| Top App Bar Download Icon | 1 | Audio | AH-092 |
| Daily (Today's Hadith) | 1 | UI consistency | AH-098 |
| Downloaded Tab | 1 | Navigation | AH-111 |
| Hadith Books | 1 | Content | AH-134 |
| Navigation Drawer (Hamburger Menu) | 1 | UI consistency | AH-154 |
| Hadith Book (সহীহ বুখারী | 1 | Loading | AH-159 |
| ফিড | 1 | UI consistency | AH-160 |
| ডাউনলোড করা | 1 | UI consistency | AH-161 |
| হাদিস | 1 | Content | AH-174 |
| Feed (Hadith Feed) | 1 | Typography | AH-200 |
| Qibla (কিবলা) | 1 | State | AH-203 |
| Side Menu | 1 | Notification | AH-206 |
| Quiz (এবং Home | 1 | Content | AH-243 |
| Books (Bottom Nav) | 1 | Offline | AH-245 |
| সুনানে আন-নাসাঈ | 1 | State | AH-246 |
| Top App Bar (Sadaqah Reminder Bell Icon) | 1 | State | AH-247 |
| সাদাকা ট্রি | 1 | State | AH-248 |

## এখনো খোলা বাগ (88)

Notion-এ এখনো টিক পড়েনি (তালিকা bugs.json তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে)। ডুপ্লিকেট আর "আগে থেকে জানা" অংশের জন্য; নিয়ম SKILL.md-এ।

- **AH-006** · Content / Copy / Product UX · Meaningless Popular Search Keywords · Path: Home -> Search
  Popular Search সেকশনে এমন কিছু টপিক/কিওয়ার্ড সাজেস্ট করা আছে যেগুলোতে ক্লিক করলে ডেটাবেস থেকে কোনো হাদিস রেজাল্ট পাওয়া যায় না (যেমন: "العلاقة بين الزوجين" সার্চ করলে 'No results' আসে)।
- **AH-007** · Localization · Language Mismatch in Search History · Path: Home -> Search
  ভাষা পরিবর্তন করে Arabic করার পরেও Search History-তে পূর্বের Indonesian ভাষার সার্চ হিস্ট্রি রয়ে গেছে।
- **AH-008** · Localization · Book List Subtitle & Hexagon Badge Issues · Path: Home -> Hadith Book List
  Arabic মোডে হাদিস বইয়ের লিস্টের নিচের দিকের কিছু বইয়ের নিচে রাইটার/সাবটাইটেল আসছে না, আইকনের ভেতরের ইংলিশ অক্ষরের জায়গায় আরবি হরফ (যেমন: ص, س) চলে আসছে এবং সবগুলো কার্ডের Hexagon Badge-এর কালার এক হয়ে গেছে।
- **AH-009** · Localization · Language Mismatch in Daily Hadith Slider · Path: Home -> Daily Hadith Slider
  অ্যাপ Arabic ভাষায় থাকা সত্ত্বেও হোম স্ক্রিনের হাদিস স্লাইডারে হাদিসের টেক্সট ইংরেজিতে প্রদর্শিত হচ্ছে।
- **AH-010** · Localization · Text Alignment & Indentation · Path: Home -> Drawer -> Sadaqah Jariyah
  Arabic মোডে সাদাকাহ পেজের পুরো টেক্সট কন্টেন্ট অপ্রয়োজনীয়ভাবে Right side-এ Indentation/Align হয়ে আছে।
- **AH-011** · Localization · Language Inconsistency in Tahqiq List · Path: Home -> Drawer -> Tahqiq
  Arabic মোডে থাকা সত্ত্বেও তাহকিক মেইন লিস্টের মাত্র দুটি অপশন আরবিতে আসছে এবং বাকি সবগুলো আইটেম ইংরেজিতে রয়ে গেছে।
- **AH-012** · Typography / Font · Tahqiq Popup Font Size · Path: Home -> Hadith Book -> Chapter -> Hadith View -> Tahqiq Popup
  হাদিস ভিউ পেজে তাহকিক ব্যাজে ট্যাপ করলে যে পপ-আপ আসে, সেটির Arabic ফন্ট সাইজ অনেক ছোট এবং অপ্টিমাইজড না।
- **AH-013** · Content / Copy / Product UX · Tahqiq List Relevance with Arabic Database · Path: Home -> Drawer -> Tahqiq
  মেইন তাহকিক লিস্টে এমন অনেক ক্যাটাগরি আছে যা আরবি হাদিস ডেটাবেসে ব্যবহৃত হয়নি।
- **AH-014** · Content / Copy / Product UX · Redundant Word-by-Word Options in Arabic · Path: Home -> Hadith Book -> Chapter -> Hadith Detail -> Settings
  Arabic ভাষায় Word-by-word হাদিস ফিচার প্রযোজ্য না হওয়া সত্ত্বেও হাদিসের বটম শীটে বিস্তারিত পেজ (Detail page) অপশন এবং সেটিংস পেজে Word-by-word অপশনগুলো দেখা যাচ্ছে। তবে ডিটেইল স্পেসটা প্রযোজ্য হতে পারে, যদি হাদিসের কোনো ডিটেইলস আরবিক ডাটাবেসের জন্য যুক্ত করা হয়। কিন্তু বর্তমানে নেই, তাই এটাও প্রযোজ্য না।
- **AH-015** · State / Logic / Interaction · Initial Chapter Data Loading Failure · Path: Home -> Hadith Book -> Chapter List
  কিছু হাদিস বইয়ে (যেমন: Sunan Abu Dawood, Jami at-Tirmidhi) প্রথমবার চ্যাপ্টারের হাদিস ডেটা লোড হতে ফেইল করছে বা লোডিং সমস্যা হচ্ছে।
- **AH-016** · Typography / Font · Font Styling & Glitch in Chapter Title · Path: Home -> Sunan Ibn Majah -> Chapter List
  চ্যাপ্টার টাইটেল কার্ডে 'সাল্লাল্লাহু আলাইহি ওয়াসাল্লাম' লেখার ভিজ্যুয়াল ও ফন্ট প্যাটার্ন অ্যাপের বাকি টেক্সট স্টাইলের সাথে মিলছে না, যার কারণে কার্ডের UI নষ্ট হচ্ছে।
- **AH-017** · Content / Copy / Product UX · Duplicate Chapter Numbering in Cards · Path: Home -> Hadith Book -> Chapter List
  কিছু বইয়ের (যেমন: Muwatta Imam Malik, Jami at-Tirmidhi) চ্যাপ্টার লিস্ট কার্ডে নাম্বারিং ডাবল শো করছে (বামের Hexagon ব্যাজেও নাম্বার দেখাচ্ছে, আবার চ্যাপ্টার টাইটেলের শুরুতেও '১ -' হিসেবে নাম্বার আসছে)।
- **AH-018** · UI consistency / Layout · Card Text Padding & Clipping · Path: Home -> Hadith -> Search
  Arabic language সিলেক্টেড থাকা অবস্থায় কার্ডের ভেতরের টেক্সট ("سيتم...") কার্ডের bottom edge-এর সাথে একদম লেগে যাচ্ছে।
- **AH-019** · UI consistency / Layout · Search Button Icon & Text Alignment · Path: Home -> Hadith -> Search
  Bottom Search button-এ Search icon-এর সাপেক্ষে Arabic text ("بحث") middle-aligned নেই, টেক্সটটি নিচের দিকে নেমে গেছে।
- **AH-020** · Localization · Text Alignment on Info Pages · Path: Home -> Drawer Menu -> About Us (من نحن) / Sadaqah Jariyah (ساهم في الصدقة الجارية) / Acknowledgement (شكر وتقدير) / Volunteer (المساعدة التطوعية) / Privacy Policy (سياسة الخصوصية)
  এই পেজগুলোর সমস্ত English text content ভুলবশত Right-aligned হয়ে আছে।
- **AH-021** · Localization · Localization Issue & Unwanted Footnote · Path: Home -> Daily Hadith (حديث اليوم) / Hadith Details
  Arabic interface থাকা সত্ত্বেও Book Name ("Sahih Bukhari"), Hadith Status Badge ("Sahih Hadith") এবং Footnote reference English-এ দেখাচ্ছে; এছাড়া হাদিসে কোনো footnote না থাকলেও Daily Hadith পেজে অপ্রত্যাশিত footnote জেনারেট হয়ে শো করছে।
- **AH-022** · Localization · Topic List Localization · Path: Home -> Hadith -> Subject-wise Hadith (الأحاديث حسب الموضوع)
  Arabic ইন্টারফেসে সাবজেক্ট/টপিকের নাম এবং ভেতরের সাব-টপিক টাইটেলগুলো Arabic-এর বদলে English-এ প্রদর্শিত হচ্ছে।
- **AH-023** · Localization · Multi-line Item Text Alignment & Leading Icon Position · Path: Home -> Hadith -> Subject-wise Hadith (الأحاديث حسب الموضوع) -> Topic List
  Arabic মোডে যখন কোনো আইটেমের Title ২ বা ৩ লাইনে চলে যায় (যেমন: "Companions of Prophet Muhammad", "Hadith's Stories"), তখন টেক্সট Right-aligned হয়ে যায় এবং Leading Book Icon-এর অ্যালাইনমেন্ট নষ্ট হয়ে যায়।
- **AH-024** · UI consistency / Layout · Arabic Text Vertical Alignment in Tab Bar · Path: Home -> Hadith
  Arabic language সিলেক্ট করা অবস্থায় Tab Bar-এর ভেতরের টেক্সটগুলো ভার্টিক্যালি সেন্টারে না থেকে কিছুটা নিচের দিকে Aligned মনে হচ্ছে (যা Home screen, Collections এবং Add to Collection বটম শিট ট্যাবেও দেখা যাচ্ছে)।
- **AH-025** · UI consistency / Layout · Arabic Text Alignment in Toast · Path: Home -> Hadith
  অ্যাপ থেকে বের হওয়ার জন্য Back প্রেস করার পর Toast-এর Arabic টেক্সটটি নিচের দিকে নেমে গেছে এবং প্রোপারলি সেন্টারে Aligned নেই।
- **AH-032** · Content / Copy / Product UX · Subject Title Lowercase Inconsistency · Path: Home -> Subject-wise Hadith
  English ল্যাঙ্গুয়েজে কিছু সাবজেক্টের নামের শুরুর অক্ষর Lowercase হয়ে আছে (যেমন: "ramadan"-এর 'r', "day of judgement"-এর 'd' ও 'j'), যেখানে অন্যান্য সাবজেক্টগুলো Title Case-এ রয়েছে।
- **AH-034** · Content / Copy / Product UX · Writer Details Text Formatting & Typography · Path: Home -> Drawer Menu -> About Writers -> Writer Detail
  বিভিন্ন ভাষায় (English, Indonesian, Urdu ইত্যাদি) রাইটার ডিটেইল পেজের সেকশন টাইটেলগুলো (যেমন: Birth, Childhood, Education / پیدائش, بچپن) বোল্ড করা নেই এবং প্রপার লাইন স্পেসিং ও টেক্সট ফরম্যাটিং মিসিং।
- **AH-035** · Content / Copy / Product UX · Publisher Details Content Formatting & Text Alignment · Path: Home -> Drawer Menu -> Publishers and Translators -> Detail Page
  English, Urdu ইত্যাদি ল্যাঙ্গুয়েজে পাবলিশার ডিটেইল পেজের টেক্সট ফরম্যাটিং ও টেক্সট অ্যালাইনমেন্ট ঠিকমতো কাজ করছে না।
- **AH-037** · Localization · Empty Title with Numbering (1/1.) · Path: Home -> Hadith Book (e.g., Shahih Bukhari) -> Chapter -> Hadith Detail Page
  Indonesian এবং Urdu ল্যাঙ্গুয়েজে হাদিস ডিটেইল পেজের উপরে টাইটেল বারের জায়গায় শুধু 1/1. শো করছে এবং পাশের টাইটেল সম্পূর্ণ ফাঁকা থাকছে, যা দেখতে দৃষ্টিকটু লাগে।
- **AH-040** · Navigation / Scroll · Notification Deep Linking Transition · Path: System Notification -> আজকের হাদিস
  অ্যাপ ব্যাকগ্রাউন্ডে টার্মিনেট থাকা অবস্থায় নোটিফিকেশনে ট্যাপ করলে সরাসরি আজকের হাদিস পেইজে না গিয়ে প্রথমে হোম পেইজ লোড হয় এবং ইউজার হোম পেইজ দেখতে পায়, এরপর হাদিস পেইজে রিডাইরেক্ট হয়।
- **AH-042** · UI consistency / Layout · Accordion Expand/Collapse Animation · Path: Home -> তাহকিক
  হাদিসের গ্রেড লিস্টের আইটেমগুলোতে ট্যাপ করে Expand বা Collapse করার সময় অ্যানিমেশনটি স্মুথ ও সুন্দর লাগছে না।
- **AH-045** · UI consistency / Layout · Current Day Badge Highlight · Path: Home -> ক্যালেন্ডার -> মাসিক ক্যালেন্ডার
  ক্যালেন্ডার ওপেন করলে আজকের তারিখে নিয়ে আসলেও 'আজ' লেখা ছোট Pill/ব্যাজটি সহজে চোখে পড়ে না বা খুঁজে পাওয়া কষ্টকর হয়।
- **AH-054** · Navigation / Scroll · Dynamic Loading Scroll Bar Jumping · Path: Home -> Hadith Book -> Chapter -> Hadith Details
  ডিটেইলস পেইজে স্ক্রল করে নিচে নামার সময় নতুন হাদিস ডায়নামিকালি লোড হওয়ার পর স্ক্রলার এবং স্ক্রিন জাম্প করে আবার ওপরের দিকে উঠে যাচ্ছে, যা স্ক্রলিং এক্সপেরিয়েন্স নষ্ট করছে।
- **AH-058** · Content / Copy / Product UX · Irrelevant Grade Options in Filter · Path: Home -> Search -> Search Results -> Grade Filter Bottom Sheet
  নির্দিষ্ট কোনো একক বই (যেমন: সহীহ বুখারী) সিলেক্ট করে সার্চ করার পরও গ্রেড ফিল্টারে এমন সব গ্রেড (যেমন: 'বাতিল') দেখাচ্ছে যা ওই নির্দিষ্ট বইতে মোটেও নেই।
- **AH-060** · UI consistency / Layout · Share Card Header Contrast & Top Border Radius · Path: Home -> Calendar (ক্যালেন্ডার) -> Monthly Calendar -> Share
  ক্যালেন্ডার শেয়ার ইমেজে কার্ডের নিচের বর্ডারে Corner Radius স্পষ্ট হলেও উপরের অংশের ব্যাকগ্রাউন্ড কালারের সাথে টপ লাইনের কালার ম্যাচ হয়ে যাওয়ায় উপরের রাউন্ডেড কর্নার বোঝা যাচ্ছে না।
- **AH-070** · Content / Copy / Product UX · User Onboarding & Tutorial · Path: Home -> ফ্ল্যাশকার্ড -> হাদিস ফ্ল্যাশ কার্ড
  নতুন কোনো ইউজার স্ক্রিনে ঢোকার পর ফিচারটি কীভাবে কাজ করে তা সহজে বুঝতে পারবে না; পুরো স্ক্রিন Scroll করে একদম নিচে না গেলে 'পরের' বাটনে যাওয়ার বিষয়টিও স্পষ্ট নয়।
- **AH-076** · Typography / Font · Android - Accordion Card Typography · Path: Home -> Tahkik
  তাহকিক লিস্টের আইটেমগুলোতে টাইটেল ফন্ট সাইজ এবং ডেসক্রিপশনের ফন্ট সাইজ একই রকম মনে হচ্ছে, কোনো ভিজুয়াল হায়ারার্কি নেই।
- **AH-077** · Typography / Font · Android - Hadith Reference Typography · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page
  হাদিস কার্ডের নিচের রেফারেন্স টেক্সটের ফন্ট সাইজ এবং মূল হাদিস বডি টেক্সটের ফন্ট সাইজ সেইম দেখাচ্ছে।
- **AH-079** · UI consistency / Layout · Android - Tahkik Status Bottom Sheet / Popup · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page -> Tap Tahkik Pill
  হাদিস কার্ডের "Sahih Hadith" স্ট্যাটাস পিলে ট্যাপ করলে যে পপআপ কার্ড আসে, তার বর্তমান ডিজাইন ইনকমপ্লিট।
- **AH-081** · Loading / Performance · Android - Fast Scroll Shimmer State · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page
  স্ক্রিনের রাইট সাইডের ফাস্ট স্ক্রল থাম্ব বা ড্র্যাগ বাবলটি ধরে রাখা অবস্থায় ডেটা অলরেডি লোড থাকা সত্ত্বেও স্ক্রিনে একটানা ব্ল্যাঙ্ক শিমার লোডিং দেখায়, থাম্ব ছেড়ে দিলে হাদিস টেক্সট দৃশ্যমান হয়।
- **AH-082** · UI consistency / Layout · Android - Fast Scroll Indicator Bubble Styling · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page
  ফাস্ট স্ক্রল ড্র্যাগ করার সময় যে হাদিস/চ্যাপ্টার নম্বর বাবল ভেসে ওঠে, তার ব্যাকগ্রাউন্ড অনেক বেশি ঘন কালো (solid black) দেখাচ্ছে, কোনো অপাসিটি বা ট্রান্সপারেন্সি নেই।
- **AH-083** · Typography / Font · Android - Modal Typography & Inputs · Path: Home -> Jump
  "Go to Hadith" পপআপের "Select Hadith Book" ও "Hadith Number" টেক্সটের ফন্ট সাইজ অনেক বেশি বড় এবং সিস্টেম ডিফল্ট ইন্টার ফন্ট ঠিকমতো লোড হয়নি।
- **AH-084** · UI consistency / Layout · Android - Placeholder / Hint Styling · Path: Home -> Jump
  হাদিস নম্বর ইনপুট ফিল্ডের হিন্ট/প্লেসহোল্ডার টেক্সট (যেমন: "1 - 5274") অনেক বেশি ডার্ক ও বোল্ড, যা দেখে মনে হচ্ছে অলরেডি টেক্সট টাইপ করা আছে। অন্যদিকে ইউজার যখন নাম্বার টাইপ করে তা উল্টো হালকা দেখাচ্ছে।
- **AH-085** · Loading / Performance · Android - Night Mode Latency · Path: Home -> Hadith Book -> Settings Drawer
  সেটিংস ড্রয়ার থেকে নাইট মোড সুইচ টগল করলে থিম রেসপন্স অত্যন্ত স্লো এবং ল্যাগ করে।
- **AH-086** · UI consistency / Layout · Android - Item Removal Transition · Path: Home -> Latest
  'Latest' লিস্টের আইটেম আপডেট বা রিমুভ হওয়ার সময় কোনো মসৃণ অ্যানিমেশন ছাড়া খুব দ্রুত/হঠাৎ পরিবর্তন হয়ে যাচ্ছে।
- **AH-087** · State / Logic / Interaction · Android - Hadith Reels Loading Failure · Path: Home -> Feed
  হাদিস ফিড স্ক্রিনে 'Hadith Reels' সেকশনটিতে শুরুতে শিমার দেখা গেলেও পরবর্তীতে কোনো রিলস কার্ড রেন্ডার হচ্ছে না, খালি থেকে যাচ্ছে।
- **AH-088** · Navigation / Scroll · Android - Missing Fast Scroller · Path: Home -> Feed
  ফিড পেইজে স্ক্রল করার জন্য কোনো ফাস্ট স্ক্রলার/ইনডেক্স স্ক্রলবার দেওয়া নেই।
- **AH-089** · Loading / Performance · Android - Shimmer Placeholder Inconsistency · Path: Home -> Apps -> Subject-wise Hadith
  সাবজেক্ট লিস্ট এবং সাবজেক্টের ভেতরের লিস্টে যে শিমার লোডিং অ্যানিমেশন দেখানো হয়, তার সাইজ ও স্ট্রাকচার একচুয়াল কার্ড লেআউটের সাথে মিলছে না।
- **AH-090** · UI consistency / Layout · Android - Native Dropdown Glitch · Path: Home -> Calendar -> Monthly Calendar
  মান্থ ও ইয়ার ড্রপডাউনে ট্যাপ করলে নেটিভ অ্যান্ড্রয়েড স্পিনার ড্রপডাউন ওপেন হয় এবং ব্যাকগ্রাউন্ড কার্ডের সাথে টেক্সট ওভারল্যাপ তৈরি করে।
- **AH-091** · UI consistency / Layout · Android - Share Image Preview Density · Path: Home -> Calendar -> Monthly Calendar -> Share Icon
  ক্যালেন্ডার স্ক্রিনশট শেয়ার প্রিভিউ কার্ডে টেক্সট ও কন্টেন্টগুলো অতিরিক্ত কম্প্যাক্ট হয়ে একে অপরের সাথে গায়ে গায়ে লেগে রয়েছে।
- **AH-093** · UI consistency / Layout · Android - Duplicate Empty State Illustrations · Path: Home -> Plan -> Hadith Reading Planner
  'Ongoing' ট্যাবের এম্পটি স্টেট ("No active plans right now") এবং 'Completed' ট্যাবের এম্পটি স্টেট ("No plans completed yet") উভয় স্থানে হুবহু একই ইলাস্ট্রেশন ব্যবহার করা হয়েছে।
- **AH-096** · State / Logic / Interaction · Android - Missing Action Toast · Path: Home -> Plan -> Plan Detail -> Three-dot Menu
  প্ল্যান Pause কিংবা Continue করার পর ইউজারের জন্য কোনো কনফার্মেশন ফিডব্যাক টোস্ট প্রদর্শিত হয় না।
- **AH-097** · UI consistency / Layout · Android - Action Icons Inconsistency · Path: Home -> Plan -> Plan Detail -> Three-dot Menu
  অপশন বটম শিটের আইকনগুলো (Edit, Pause, Delete) অ্যাপের মূল ডিজাইন সিস্টেম ও আইকন পরিবারের সাথে মিলছে না।
- **AH-100** · UI consistency / Layout · Android - Import/Export Dialog Styling · Path: Bottom Navigation -> Collection -> Top Right Backup Icon
  ব্যাকআপ ইমপোর্ট/এক্সপোর্ট ডায়ালগের টপ ইলাস্ট্রেশনটি অত্যন্ত ছোট এবং অ্যাপের বিদ্যমান অন্যান্য ইলাস্ট্রেশন ও ফন্ট স্টাইলের সাথে মিলছে না।
- **AH-102** · UI consistency / Layout · Top App Bar Delete Icon Style · Path: Home -> Download Manager
  ডাউনলোড লিস্টে আইটেম সিলেক্ট করার পর Top App Bar-এ যে ডিলিট আইকনটি আসে, সেটি অ্যাপের নিজস্ব আইকন স্টাইলের সাথে মিলছে না এবং দেখতে ডিফল্ট সিস্টেম আইকন মনে হচ্ছে।
- **AH-103** · Content / Copy / Product UX · Question Download Screen Subtitle Text · Path: Home -> Hadith -> Hadith Details -> Quiz -> Question Download Screen
  কুইজের প্রশ্ন ডাউনলোড স্ক্রিনের নিচে "একবার নামালে অফলাইনেও খেলতে পারবেন" লেখা দেখাচ্ছে, যা শুনতে শ্রুতিকটু লাগছে।
- **AH-104** · Content / Copy / Product UX · Incomplete Quiz Banner Copy & Line Break · Path: Home -> Hadith Quiz
  কুইজের মাঝখান থেকে বের হয়ে এলে হোমপেজের টপ ব্যানারে যে লেখাটি আসে সেটির ভাষা সুন্দর নয় এবং অল্প টেক্সট হওয়া সত্ত্বেও অযথা দুই লাইনে ভেঙে গেছে।
- **AH-105** · UI consistency / Layout · Time Picker Dialog Cancel Button UI · Path: Home -> Settings -> Notification Settings -> Time Picker Dialog
  নোটিফিকেশন টাইম সিলেক্ট করার Time Picker Dialog-এ "বাতিল করুন" বাটনটির UI ডিজাইন সুন্দর হয়নি এবং দেখতে ওল্ডিশ লাগছে।
- **AH-106** · Loading / Performance · Subject-wise Page Shimmer Mismatch · Path: Home -> Subject-wise Hadith
  সাবজেক্ট-ওয়াইজ পেজের Shimmer loader ঠিকমতো মিলছে না।
- **AH-107** · Content / Copy / Product UX · Download Card Visibility on Search · Path: Home -> Subject-wise Hadith -> Search
  সার্চ করার পরও সাবজেক্ট-ওয়াইজ হাদিসের "Download the database to read offline" কার্ডটি দেখাচ্ছে।
- **AH-108** · Content / Copy / Product UX · App Bar Title Hyphen Formatting · Path: Home -> Subject-wise Hadith
  App Bar-এর টাইটেলে "Subject-wise Hadith"-এর মাঝে ড্যাশ (-) রাখা ঠিক আছে কিনা তা চেক করতে হবে।
- **AH-109** · UI consistency / Layout · Bookmark & Pin Icon Style Mismatch · Path: Home -> Profile -> Lifetime Activity
  Lifetime Activity সেকশনের Bookmark এবং Pin আইকন অ্যাপের অন্যান্য জায়গার মূল আইকনের সাথে মিলছে না; এখানে Bookmark আইকন বেশি চিকন (মেইন আইকন প্রশস্ত) এবং Pin আইকন সোজা (মেইন আইকন বাঁকানো)।
- **AH-110** · State / Logic / Interaction · Prayer Tick Not Allowed for Current Date in Manually Selected Country · Path: None
  যখন ম্যানুয়ালি কোনো দেশ সিলেক্ট করা হয়, তখন সেই desher যে প্রেয়ার টাইমসগুলো দেখায়, সেই প্রেয়ার টাইমসগুলোতে টিক চিহ্ন দেয়া যায় না।  কারেন্ট ডেটেরগুলো দেওয়া যায় না, পেছনেরগুলো দেওয়া যায়।
- **AH-111** · Navigation / Scroll · Downloaded Tab Navigation Banner · Path: Home -> Downloaded Tab
  'ডাউনলোড করা' ট্যাবের আন্ডারে কোনো হাদিস বই ডাউনলোড করা থাকলে ইউজার সেখান থেকে ডাউনলোড ম্যানেজারে যাওয়ার কোনো নেভিগেশন অপশন পাচ্ছে না।
- **AH-128** · UI consistency / Layout · Drawer Menu Icons Style · Path: Home -> Drawer Menu
  Drawer-এর মেইন মেনুর আইকনগুলো এবং নিচের সোশ্যাল মিডিয়া আইকনগুলো হোম পেজের স্টাইলের সাথে মিলছে না।
- **AH-139** · Content / Copy / Product UX · Options Bottom Sheet Wording Updates · Path: Home -> Hadith -> Chapter -> Hadith Detail -> Options
  'অন্যান্য অপশন' Bottom Sheet-এ "কালেকশন অ্যাড করুন" এবং "হাদিসের বিস্তারিত" লেখা রয়েছে যা বিভ্রান্তিকর।
- **AH-150** · UI consistency / Layout · Note Creation Modal UI Polish · Path: Home -> Hadith -> Chapter -> Hadith Detail -> Options -> Add Note
  নোট তৈরির Modal-এর ডিজাইন ওল্ড স্টাইলের হয়ে আছে।
- **AH-177** · UI consistency / Layout · Gradient Card Style · Path: Home -> ওয়াক্ত -> নিষিদ্ধ সময় -> রেফারেন্স দেখুন
  পেইজের উপরের কার্ডটিতে গ্রেডিয়েন্ট কালার ব্যবহার করা হয়েছে, অথচ অ্যাপের অন্য কোথাও গ্রেডিয়েন্ট কার্ডের ব্যবহার নেই এবং এটি দেখতে বেমানান লাগছে।
- **AH-178** · UI consistency / Layout · Hadith Source Chip UI · Path: Home -> ওয়াক্ত -> নিষিদ্ধ সময় -> রেফারেন্স দেখুন
  প্রতিটি হাদিস কার্ডের ভেতরের 'সহীহ বুখারী' রেফারেন্স চিপগুলো দেখতে ভালো লাগছে না।
- **AH-179** · UI consistency / Layout · Calendar Icon & Month Text Alignment · Path: Home -> ওয়াক্ত -> সালাত ট্র্যাকিং প্রগ্রেস
  'অক্টোবর ২০২৩' টেক্সটটির সাথে ক্যালেন্ডার আইকনটির মিডল অ্যালাইনমেন্ট নষ্ট মনে হচ্ছে; ক্যালেন্ডারের হুকের কালার ব্যাকগ্রাউন্ডের সাথে মিশে যাওয়ায় টেক্সটটি তুলনামূলক উপরের দিকে শিফটেড মনে হচ্ছে।
- **AH-180** · UI consistency / Layout · Salat Tracking Progress Icon & Title Alignment · Path: Home -> ওয়াক্ত -> সালাত ট্র্যাকিং প্রগ্রেস
  ডার্ক মোডে 'সালাত ট্র্যাকিং প্রগ্রেস' টেক্সটের সাথে বাঁ পাশের চেক আইকনটি প্রপারলি মিডল অ্যালাইনড লাগছে না, টেক্সটটি সামান্য উপরে শিফটেড মনে হয়।
- **AH-181** · UI consistency / Layout · Forbidden Time Warning Icon Alignment · Path: Home -> ওয়াক্ত -> নিষিদ্ধ সময়
  'নিষিদ্ধ সময়' সেকশন টাইটেলের সাথে বাঁ পাশের ওয়ার্নিং আইকনটি পারফেক্টলি মিডল অ্যালাইনড মনে হচ্ছে না।
- **AH-182** · UI consistency / Layout · Inconsistent Selection Indicator Style · Path: Home -> হাদিস ফিড -> অন্যান্য অপশন -> বুকমার্ক / পিন
  কালেকশন বটম শিটে 'বুকমার্কস' ট্যাবে চেকবক্স/টিক স্টাইল এবং 'পিন্স' ট্যাবে সার্কুলার রেডিও বাটন ব্যবহার করা হয়েছে, যার ফলে দুই ট্যাবের সিলেকশন স্টাইল ভিন্ন দেখাচ্ছে।
- **AH-183** · UI consistency / Layout · Radio Button Dark Mode Styling & Contrast · Path: Home -> হাদিস ফিড -> অন্যান্য অপশন -> বুকমার্ক / পিন
  ডার্ক মোডে রেডিও বাটন অফ/আনসিলেক্টেড অবস্থায় অপাসিটি কম হওয়ায় দেখতে খারাপ লাগে এবং পিন্স ট্যাবে আনসিলেক্টেড অবস্থায় অনেক বড় সাদা রঙের সার্কেল দেখা যায় যা অতিরিক্ত ডার্ক ব্যাকগ্রাউন্ডে দৃষ্টিকটু লাগে।
- **AH-188** · Localization · Webpage Language Support & Redirection · Path: Home -> Hadith -> Sadaqah
  অ্যাপ বাংলায় ব্যবহার করা অবস্থায় 'সাদাকায়ে জারিয়ায় অংশ নিন' বাটনে ট্যাপ করলে যে ডোনেশন ওয়েবপেজটি ওপেন হয়, সেটি ডিফল্টভাবে ইংরেজিতে আসে।
- **AH-190** · Content / Copy / Product UX · Arabic Display Toggle in Flashcard Home · Path: Home -> Hadith -> Flashcard
  সেটিংস থেকে অ্যারাবিক টেক্সট দেখানো বন্ধ করা থাকলে ফ্ল্যাশকার্ডেও তা বন্ধ হয়ে যায়, কিন্তু পরবর্তীতে ফ্ল্যাশকার্ড স্ক্রিন থেকে এটি অন করার কোনো সুবিধা থাকে না।
- **AH-197** · Content / Copy / Product UX · Content Structure & UI Inconsistency · Path: Home -> Hadith -> Drawer Menu -> লেখক সম্পর্কে
  বিভিন্ন হাদিস লেখকের ডিটেইলস পেজের ডেটা ফরম্যাটিংয়ে সামঞ্জস্য নেই; কোনো পেজে টাইটেল উপরে দিয়ে মাঝে অতিরিক্ত গ্যাপ, কোনো পেজে কোনো টাইটেলই নেই, আবার কোথাও লাইনের শুরুতেই টাইটেল জুড়ে দেওয়া হয়েছে।
- **AH-198** · UI consistency / Layout · Popular Search & Search History Chips Text Alignment · Path: Home -> Search
  'Popular Search' এবং 'Search History' section-এর Chip/Pill-গুলোর ভেতরের টেক্সটগুলো vertically middle-aligned না থেকে একটু নিচের দিকে (bottom-aligned) ঝুঁকে আছে।
- **AH-199** · UI consistency / Layout · Arabic / Word by Word Toggle Animation · Path: Home -> Book -> Chapter -> Hadith Details
  হাদিস ডিটেইলস পেজে 'Arabic' এবং 'Word by word' Toggle করার সময় Home page-এর 'Available online / Downloaded' tab-এর মতো smooth sliding animation না হয়ে একটি flash টাইপের অ্যানিমেশন হচ্ছে।
- **AH-200** · Typography / Font · Arabic Font Rendering / Extra Marking · Path: Home -> Feed (Hadith Feed)
  'Hadith Feed' পেজে 'Bulugh al-Maram, Hadith: 604'-এর আরবি টেক্সটের ভেতরে ফন্ট সংক্রান্ত সমস্যার কারণে কিছু অতিরিক্ত মার্কিং/দাগ চলে এসেছে।
- **AH-201** · UI consistency / Layout · Week / Month Toggle Animation · Path: Home -> Prayer Times
  'Salah Tracking Progress' সেকশনের 'Week' এবং 'Month' ট্যাব পরিবর্তন করার সময় স্লাইডিং অ্যানিমেশন না হয়ে ফ্ল্যাশ করে পরিবর্তন হচ্ছে।
- **AH-202** · UI consistency / Layout · Search Box Placeholder Text Alignment · Path: Home -> Collection -> Bookmarks
  'Search Bookmark' ইনপুট বক্সের ভেতরের প্লেসহোল্ডার টেক্সটটি বক্সের সাপেক্ষে মাঝখানে না থেকে একটু নিচের দিকে (shifted down) নেমে গেছে।
- **AH-203** · State / Logic / Interaction · Compass Data Loading & Empty State UI · Path: Home -> Qibla (কিবলা)
  কম্পাস পেজে কোনো তথ্য পাওয়া যাচ্ছে না, এটি অনেকক্ষণ লোডিং স্টেটে আটকে থাকার পর যে Empty State দেখাচ্ছে, সেটির ডিজাইন অ্যাপের মূল ডিজাইনের সাথে মিলছে না।
- **AH-204** · Notification / Reminder / Widget · Aesthetic Reader Widget Background Missing · Path: Device Home Screen -> Al Hadith Widgets
  Home Screen-এ 'Aesthetic Reader' উইজেট অ্যাড করার পর প্রিভিউতে দেখানো ব্যাকগ্রাউন্ড ইলাস্ট্রেশন/আর্টওয়ার্কটি শো করছে না, ব্যাকগ্রাউন্ড ব্ল্যাঙ্ক দেখাচ্ছে।
- **AH-205** · Notification / Reminder / Widget · Widget Bottom Label Display Issue · Path: Device Home Screen -> Al Hadith Widgets
  Home Screen-এ উইজেটের নিচে "Al Hadith" টেক্সট শো করছে, যা স্পিকারের মতে সঠিক বা এক্সপেক্টেড আচরণ নয়।
- **AH-206** · Notification / Reminder / Widget · Direct Add Widget Functionality · Path: Home -> Side Menu -> Settings -> Home Widgets
  'Home Widgets' পেজ থেকে "Add to home screen" বাটনে ট্যাপ করলে উইজেট সরাসরি হোম স্ক্রিনে অ্যাড হয় না, বরং ম্যানুয়ালি অ্যাড করার ইনস্ট্রাকশন পপ-আপ/ডায়ালগ শো করে।
- **AH-207** · Navigation / Scroll · Redirect Option Missing in Other Options Bottom Sheet · Path: Home -> Flashcards -> Hadiths you read -> Hadith Detail -> Other Options
  ফ্ল্যাশ কার্ড সেশন শেষ করে 'Hadiths you read' লিস্টের হাদিস থেকে 'Other Options' বটম শিটে গেলে মূল বই বা চ্যাপ্টারে রিডাইরেক্ট করার কোনো অপশন পাওয়া যাচ্ছে না (যেহেতু এখানে বিভিন্ন বইয়ের র‍্যান্ডম হাদিস আসে)।
- **AH-243** · Content / Copy / Product UX · Book Name Spelling Mistake (Sunan Abi Dawud) · Path: Home -> Quiz (এবং Home -> Available online tab)
  Quizzes in progress, Quiz from a specific book এবং Home-এর Available online book list-এ বাংলায় সুনানে আবু দাউদ থাকলেও English-এ বইটির নাম Sunan Abi Dawud দেখাচ্ছে।
- **AH-248** · State / Logic / Interaction · Upper Limit Validation & Warning Message · Path: Home -> সাদাকা ট্রি -> অন্য সংখ্যা
  ইনপুট ফিল্ডে ৬ ডিজিট পর্যন্ত ইনপুট ঠিকঠাক নিলেও ৭ ডিজিট বা আপার লিমিট অতিক্রম করলে ফিল্ডটি রেড বক্স হয়ে ভুলভাবে "কমপক্ষে ১০ জন" এরর দেখাচ্ছে, আপার লিমিটের কোনো স্পষ্ট ওয়ার্নিং নেই (এককালীন ও মাসিক উভয় ক্ষেত্রে)। (আপার লিমিটের ক্ষেত্রে সঠিক ভ্যালিডেশন এবং স্পেসিফিক আপার লিমিট ওয়ার্নিং মেসেজ দেখাতে হবে)।
- **AH-250** · State / Logic / Interaction · Membership Cancellation State Handling · Path: Home -> সাদাকা -> আমার মাসিক সাদাকা -> সদস্যপদ বন্ধ করুন
  মেম্বারশিপ বন্ধ করার কনফার্মেশন দেওয়ার পর ব্যাকএন্ড/ক্যাশ স্টেটজনিত সমস্যার কারণে পরপর দুইবার মেম্বারশিপ বন্ধ করার অপশন বা স্টেট দেখা যায়।
- **AH-251** · State / Logic / Interaction · Phone Number Input Field Validation · Path: Home -> সাদাকা -> মাসিক সাদাকা সদস্য -> সদস্যের তথ্য
  "ফোন" ইনপুট ফিল্ডে কোনো ক্যারেক্টার বাউন্ডারি বা রেস্ট্রিকশন না থাকায় ডট (.) সহ ইনভ্যালিড ফরম্যাটের নাম্বার এন্টার করা যাচ্ছে। (ফোন নম্বর ইনপুট ফিল্ডে ভ্যালিডেশন ও ক্যারেক্টার বাউন্ডারি যুক্ত করতে হবে)।
- **AH-252** · Navigation / Scroll · Confirmation Page Action Button · Path: Home -> সাদাকা -> সদস্যের তথ্য -> সদস্য হন
  রেজিস্ট্রেশন সম্পন্ন হওয়ার সাকসেস স্ক্রিনে ("জাযাকাল্লাহু খাইরান!") কোনো একশন বাটন না থাকায় সরাসরি ব্যাক বাটন চেপে বের হতে হচ্ছে। (স্ক্রিনের নিচে একটি "ঠিক আছে" Button যুক্ত করতে হবে)।
- **AH-253** · UI consistency / Layout · Cancel Membership Button & Dialog UI Inconsistency · Path: Home -> সাদাকা -> আমার মাসিক সাদাকা
  বটমে থাকা "সদস্যপদ বন্ধ করুন" Button এবং এর কনফার্মেশন Alert Dialog-এর ভিজ্যুয়াল স্টাইল বর্তমান অ্যাপের মূল ডিজাইন সিস্টেমের সাথে মিলছে না। (অ্যাপের ব্র্যান্ডিং ও ডিজাইন সিস্টেম অনুযায়ী বাটন এবং ডায়লগ রিডিজাইন করতে হবে)।

## fixed বাগ, রিগ্রেশন চেকের জন্য (137)

নতুন পাওয়া বাগ এগুলোর কোনোটার সাথে মিললে সেটা সম্ভাব্য রিগ্রেশন (`রিগ্রেশন?: <id>`)। এক লাইনে title আর Path।

- AH-001 · Home Banner Loading Animation Delay · Path: Home
- AH-002 · Sadaqa Reminder Save Failure · Path: Home -> Sadaqa
- AH-003 · Timely Notification Not Triggering · Path: Home -> Drawer Menu -> Settings -> Notification Settings
- AH-004 · Notification Permission Banner & Settings Navigation Bug · Path: Home -> Plan -> Hadith Reading Planner
- AH-005 · Import Dialogs UI Design Improvement · Path: Home -> Collection -> Import/Export
- AH-026 · FirebaseCrashlytics Platform Exception Toast · Path: App Launch / Settings -> Change Language -> Home
- AH-027 · Daily Hadith Card Source Reference Overflow · Path: Home -> Daily Hadith Slider
- AH-028 · Writer Details Initial Load Delay · Path: Home -> Drawer Menu -> About Writers -> Writer Detail
- AH-029 · Profile Page Data Loading · Path: Home -> Profile
- AH-030 · Subject Wise Tab Navigation in Offline Mode · Path: Home -> Bottom Navigation -> Hadith Berdasarkan Subjek
- AH-031 · Shimmer Loading Shape Mismatch & Layout Shift · Path: Home -> Subject-wise Hadith -> Subject Detail List
- AH-033 · Tab Bar Selection Ripple Effect in Dark Mode · Path: Home -> Collection -> Top Tab Bar (Bookmarks / Pins / Notes)
- AH-036 · Delete Confirmation Button Text Truncation · Path: Home -> Download & Storage (Unduhan & Penyimpanan) -> Delete All Dialog
- AH-038 · Urdu Text Line Spacing in Download Notice Banner · Path: Home -> Hadith Book (e.g., Shahih Bukhari / Muslim) -> Chapter List
- AH-039 · Facebook Banner Transition Animation · Path: Home -> Hadith -> Tab Bar (Downloaded / Online)
- AH-043 · Option Selection State Color · Path: Home -> কুইজ -> হাদিস কুইজ
- AH-046 · Scroll to Today Floating/Action Button · Path: Home -> ক্যালেন্ডার -> মাসিক ক্যালেন্ডার
- AH-047 · Page Transition Animation · Path: Home -> Any Page (Feature/Settings)
- AH-048 · Notification Click Double Navigation - Foreground · Path: Home -> পরিকল্পনা -> চলমান -> Plan Details
- AH-049 · Notification Click Double Navigation - Background/Terminated · Path: Home -> পরিকল্পনা -> চলমান -> Plan Details
- AH-052 · Font Size Inconsistency · Path: Home -> Menu -> Fisttime in wakt or kibla or calender
- AH-055 · Read Tracker Checkmark Button Position · Path: Home -> Planning (পরিকল্পনা) -> Hadith Reading Plan -> Plan Details
- AH-061 · Table Row Text Vertical Alignment · Path: Home -> Calendar (ক্যালেন্ডার) -> Monthly Calendar -> Share
- AH-062 · Prayer Time Columns Layout & Spacing · Path: Home -> Calendar (ক্যালেন্ডার) -> Monthly Calendar -> Share
- AH-063 · Sehri & Iftar Grid Alignment · Path: Home -> Calendar (ক্যালেন্ডার) -> Monthly Calendar -> Share
- AH-064 · Missing IRD Foundation Branding · Path: Home -> Calendar (ক্যালেন্ডার) -> Monthly Calendar -> Share
- AH-066 · Card Shadow · Path: Home -> বিষয়ভিত্তিক হাদিস
- AH-069 · Activity Cards Icon Color · Path: Home -> প্রোফাইল
- AH-071 · Completion Action Guidance & Tutorial · Path: Home -> পরিকল্পনা -> হাদিস পড়ার প্ল্যান -> হাদিসের বিস্তারিত
- AH-072 · Android - Default Language Selection · Path: App Launch -> Language Selection Screen
- AH-073 · Android - Next Button & Layout Shift · Path: App Launch -> Language Selection Screen
- AH-074 · Android - Back Navigation · Path: App Launch -> Language Selection Screen
- AH-075 · Android - Typography Hierarchy · Path: Home -> Waqt / Location Setup
- AH-078 · Android - Arabic Font Rendering · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page
- AH-080 · Android - More Options Bottom Sheet Action Labels · Path: Home -> Hadith Book -> Chapter -> Hadith Detail Page -> Three-dot Menu
- AH-092 · Android - Batch Download Cancellation Bug · Path: Home -> Top App Bar Download Icon
- AH-094 · Android - Time Picker Layout & Spacing · Path: Home -> Plan -> Create Reading Plan -> Notification Time
- AH-095 · Android - Reading Progress Display · Path: Home -> Plan -> Plan Detail
- AH-099 · Android - Banner Dismiss Animation · Path: Bottom Navigation -> Collection
- AH-101 · Android - Lifetime Activity Icon Consistency · Path: Bottom Navigation -> Profile
- AH-112 · Popular Search Suggestion Keywords · Path: Home -> Search
- AH-113 · Bookmark Action Feedback · Path: Home -> Hadith -> Hadith Detail Page
- AH-114 · Note Added Indicator on Hadith · Path: Home -> Hadith -> Hadith Detail Page
- AH-116 · Google Sign-In Dismissal Limitation · Path: Home -> Hadith -> Sahih Bukhari -> Hadith Details -> Experimental Feature Dialog -> Google Sign-In Prompt
- AH-117 · Collection Bottom Sheet Dismiss on Outside Tap · Path: Home -> Hadith -> Chapter -> Hadith Detail -> Options -> Collection
- AH-118 · Bottom Sheet Dismiss Behavior Consistency · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন
- AH-119 · Screenshot Share Overlay Icons · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> স্ক্রিনশট শেয়ার
- AH-120 · Word-by-Word Forward Navigation Lag · Path: Home -> Hadith -> Jami' at-Tirmidhi -> Hadith Details -> Word-by-Word View
- AH-121 · Book-wise Read Hadith Count Missing · Path: Home -> হাদিস পড়ার প্ল্যান -> প্ল্যান বিবরণী
- AH-122 · False No Internet Connection State · Path: Home -> Plan -> Hadith Reading Planner -> Completed -> Plan Details
- AH-123 · Multiple Download Cancellation · Path: Home -> Download Manager
- AH-124 · Folder Empty State Flash on Switch · Path: Home -> Bottom Navigation -> Collection
- AH-125 · Pluralization & Text Spacing · Path: Home -> Collection -> Bookmarks
- AH-126 · Night Mode Switch Performance · Path: Home -> Settings -> Dark Mode
- AH-129 · Project Card Actions Layout · Path: Home -> Drawer -> Our Projects
- AH-130 · Flashcard Spacing & Layout Alignment · Path: Home -> Flashcard
- AH-131 · Prayer Time Page Design & Waqt Icons · Path: Home -> Waqt
- AH-132 · Salat Settings Dropdown Replacement · Path: Home -> Waqt -> Salat Settings
- AH-133 · Search Page Transition Animation · Path: Home -> Search
- AH-134 · Empty State Action Button Label · Path: Home -> Hadith Books
- AH-135 · Arabic Font & Text Rendering Bug · Path: Home -> Hadith -> সহীহ বুখারী -> Hadith Details Page
- AH-137 · Hadith Grade Info Modal UI & Description · Path: Home -> Hadith -> Chapter -> Hadith Detail
- AH-138 · Grade Modal Report Button Contrast · Path: Home -> Hadith -> Chapter -> Hadith Detail
- AH-140 · Fast Scroll Slider Overlap with Text · Path: Home -> Hadith -> Chapter -> Hadith Detail
- AH-141 · Next/Previous Navigation Buttons Placement · Path: Home -> Hadith -> Hadith Detail Page
- AH-142 · Footnote Text Size Hierarchy · Path: Home -> Hadith -> Hadith Detail Page
- AH-143 · Bangla Font Matra Rendering Bug · Path: Home -> Hadith -> Sahih Bukhari -> Hadith Details -> Experimental Feature Dialog
- AH-144 · Bottom Sheet Bottom Spacing · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> কালেকশন -> নতুন কালেকশন তৈরি করুন
- AH-145 · Folder Name Input Placeholder · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> কালেকশন -> নতুন কালেকশন তৈরি করুন
- AH-146 · Collection Modal Excessive Borders · Path: Home -> Hadith -> Chapter -> Hadith Detail -> Options -> Collection
- AH-147 · Bottom Sheet Bottom Spacing · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> নোট তৈরি করুন
- AH-148 · Note Title Input Placeholder · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> নোট তৈরি করুন
- AH-149 · Note Title Validation Error State · Path: Home -> Hadith -> Hadith Detail Page -> অন্যান্য অপশন -> নোট তৈরি করুন
- AH-151 · Plan Name Input Placeholder · Path: Home -> হাদিস পড়ার প্ল্যান -> নতুন প্ল্যান তৈরি
- AH-152 · Feed Shimmer Loader Mismatch · Path: Home -> Hadith Feed
- AH-153 · Android - Three-dot Menu & Layout Spacing · Path: Home -> Hadith -> Book Name -> Hadith Detail -> নোট (Note Tab)
- AH-154 · Android - Bottom Action Icons · Path: Home -> Navigation Drawer (Hamburger Menu)
- AH-155 · Android - Summary List View UX · Path: Home -> Flashcard -> Complete Flashcard Session -> পড়ার সারসংক্ষেপ
- AH-156 · Android - Modal Action Button Theme & Styling · Path: Home -> Hadith -> Hadith Detail -> 'সহীহ হাদিস' / 'পরীক্ষামূলক' Badge
- AH-157 · Empty Note Body Leaves Blank Line on Hadith List Page · Path: -
- AH-158 · Dark Mode Primary Color & Unified Border Radius for Experimental/Sahih/Download Manager Buttons · Path: -
- AH-160 · Feed Settings Icon Mismatch · Path: Home -> ফিড -> Top App Bar
- AH-161 · Multiple Selection Download Action UX · Path: Home -> ডাউনলোড করা / ডাউনলোড ম্যানেজার
- AH-162 · No Internet Error State UI · Path: Home -> Hadith -> Sahih Muslim
- AH-163 · Missing Quiz Access Button in App Bar · Path: Home -> Hadith -> Sahih Muslim -> ভূমিকা
- AH-164 · Bottom Floating Action Container Border Styling · Path: Home -> আজকের হাদিস
- AH-165 · Navigation Transition Animation after Granting Permission · Path: Home -> ওয়াক্ত -> লোকেশন পারমিশন
- AH-166 · Reference Page UI Improvement · Path: Home -> ওয়াক্ত -> নিষিদ্ধ সময় -> রেফারেন্স দেখুন
- AH-168 · Bookmark/Pin Slash Spacing · Path: Home -> Hadith -> Hadith Feed -> অন্যান্য অপশন (Bottom Sheet)
- AH-169 · Loading Progress Animation Inconsistency · Path: Home -> Hadith Quiz -> Question Loading Screen
- AH-175 · Button Size & Top Spacing · Path: Home -> পরিকল্পনা -> নতুন প্ল্যান তৈরি -> তারিখ বেছে নিন
- AH-184 · No Internet State UI Design · Path: Home -> Hadith -> Feed
- AH-185 · Quiz Loading Progress Bar Style · Path: Home -> Hadith -> Quiz -> সব বই থেকে কুইজ খেলুন
- AH-186 · Bottom Spacing After Cards · Path: Home -> Hadith -> Sadaqah
- AH-187 · Card Drop Shadow · Path: Home -> Hadith -> Sadaqah
- AH-189 · Redirect to Original Hadith View · Path: Home -> Hadith -> Flashcard -> সেশনের সারসংক্ষেপ
- AH-191 · Page Transition Animation · Path: Home -> Hadith -> Planner
- AH-192 · Location Dropdown UI Inconsistency · Path: Home -> Hadith -> Qibla / Prayer Times
- AH-193 · Current Month/Year Chip Positioning · Path: Home -> Hadith -> Calendar -> মাস/বছর নির্বাচন
- AH-194 · Punctuation in Toast Message · Path: Home -> Hadith -> App Exit
- AH-195 · Title Font Size Inconsistency · Path: Home -> Hadith -> Book -> Sub-category / Chapter Page
- AH-196 · Note Card Horizontal Margin Alignment · Path: Home -> Hadith -> Book -> Detail Page
- AH-208 · Search Method Radio Text Clipping · Path: Home -> Search
- AH-209 · Book Title & Checkbox Overlap · Path: Home -> Search -> Select Books
- AH-210 · Irrelevant Grades in Filter List · Path: Home -> Search -> Select Grades
- AH-211 · Pill Vertical Text Alignment · Path: Home -> Search
- AH-212 · Missing Login Success Toast · Path: Home -> Search
- AH-216 · Offline Toast Copy & Spacing Issue · Path: Home -> Hadith -> Surah/Book -> Detail Page
- AH-217 · Toast Debounce / Spam Click Handling · Path: Home -> Hadith -> Surah/Book -> Detail Page
- AH-219 · Ongoing Quiz List View Clutter · Path: Home -> Quiz
- AH-220 · Reminder Notification Sound · Path: Home -> Sadaqa -> Sadaqa Reminder
- AH-221 · Notification Copy / Content Refinement · Path: Home -> Sadaqa -> Sadaqa Reminder
- AH-222 · Notification Delivery Issue on Specific Device · Path: Home -> Sadaqa -> Sadaqa Reminder
- AH-223 · Turn Off Reminder Button Styling · Path: Home -> Sadaqa -> Sadaqa Reminder -> Make your sadaqa regular
- AH-224 · Bookmark / Pin Label Formatting · Path: Home -> Hadith -> Hadith List/Detail page -> Other Options
- AH-225 · Search Suggestion Number Selection · Path: Home -> Hadith -> Search
- AH-226 · Arabic Number Font Issue · Path: Home -> Hadith -> Book List -> Chapter List -> Hadith Detail -> More Options -> Note
- AH-227 · Arabic Number Display Issue · Path: Home -> Hadith -> Reading Plan -> Create Plan
- AH-228 · Sadaqa Page Tab Layout · Path: Home -> Sadaqa
- AH-229 · Prayer Times Tab Layout · Path: Home -> Waqt
- AH-230 · Landscape Mode Layout Issue · Path: Home -> Calendar
- AH-231 · Hadith Feed Tab Layout · Path: Home -> Feed
- AH-232 · Hadith Quiz Tab Layout · Path: Home -> Quiz
- AH-233 · Hadith Flashcards Tab Layout · Path: Home -> Flashcards
- AH-234 · Reading Planner Tab Layout · Path: Home -> Plan
- AH-235 · Tahkik Page Polish · Path: Home -> Tahkik
- AH-236 · Skeleton Loader Item Count for Tab Version · Path: Home -> Subject-wise Hadith
- AH-237 · Qibla Compass Tab Layout · Path: Home -> Qibla
- AH-238 · Profile Page Tab Layout · Path: Home -> Profile
- AH-239 · Search Page Tab Layout · Path: Home -> Search
- AH-240 · Double Splash Screen & Flash Issue · Path: App Launch -> Splash Screen
- AH-241 · Book List Order/Orientation Change After Update · Path: Home -> Latest
- AH-242 · 0% Progress Display in Quiz From All Books · Path: Home -> Quiz
- AH-245 · Android - Error Toast · Path: Home -> Books (Bottom Nav) -> ডাউনলোড ম্যানেজার
- AH-246 · Android - Page Slider · Path: Home -> সুনানে আন-নাসাঈ -> Chapter (নামাজের সময়সীমা) -> Hadith Slide View
- AH-247 · Android - Feature Tutorial · Path: Home -> Top App Bar (Sadaqah Reminder Bell Icon)
- AH-249 · Page Layout & Scroll View · Path: Home -> পরিকল্পনা -> হাদিস পড়ার প্ল্যান

## বাদ দেওয়া (28)

টিম সিদ্ধান্ত নিয়ে এগুলো আপাতত করছে না। পেলে বাগ হিসেবে নয়, "জানা সীমাবদ্ধতা" হিসেবে উল্লেখ করুন।

- AH-041 · Social Share Icons Size
- AH-044 · Answer Bottom Sheet Animation
- AH-050 · Multiple Notifications Auto Clear
- AH-051 · Book List Auto-Tab Switch / Redirect
- AH-053 · More Options Bottom Sheet Redesign
- AH-056 · Share Icon Size & Style Inconsistency
- AH-057 · Reels Section Horizontal Scroll Limit
- AH-059 · Redundant 'Sort by Book' Option in Single Book Search
- AH-065 · Offline Database Message
- AH-067 · Verify Hadith Hidden Access
- AH-068 · Tab Switch Animation
- AH-098 · Android - Share Icons Visual Consistency
- AH-115 · Word-by-Word Meaning Display Inconsistency
- AH-127 · App Bar Download Manager Icon Redundancy
- AH-136 · Shimmer Loader Mismatch
- AH-159 · Quiz Icon Loading Delay
- AH-167 · Arabic Text in Shared Content
- AH-170 · Hadith Reels Icon Color Style
- AH-171 · Arabic Text Included in Share
- AH-172 · Arabic Text Included in Hadith Copy
- AH-173 · Background & Card Color Inconsistency
- AH-174 · Navigation Button Label
- AH-176 · Action Button Color & Hierarchy
- AH-213 · AI Search Result Relevance & Sorting
- AH-214 · AI Search Card Redundant Text
- AH-215 · AI Search Counter Real-time Update Issue
- AH-218 · Quiz Loading Animation Graphic
- AH-244 · Chapter Progress Action & Navigation Conflict
