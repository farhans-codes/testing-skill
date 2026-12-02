# আসল বাগের উদাহরণ

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-02, 437টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

প্রতিটা ক্যাটাগরি থেকে বাছাই করা আসল বাগ, Notion-এ টিম যেভাবে লিখেছিল **হুবহু** সেভাবে (শুধু ভিডিওর সময় আর লিংক বাদ)। এখান থেকে নিন **সুর, দৈর্ঘ্য আর বিস্তারিতের মাত্রা**। এগুলো নানা সময়ে নানা জনের লেখা, তাই খুঁটিনাটিতে অসঙ্গতি আছে (পুরোনো পেজে title-এ platform, `([Fix: …])`, রোমান হরফে বাংলা); সেসব অনুকরণ করবেন না, ফরম্যাটের নিয়মে `references/report-format.md`-ই চূড়ান্ত। `[x]` মানে fixed, `[ ]` মানে open/dropped।

## 1. Typography / Font

<!-- QM-079 · Quran Majeed -->
- [x] **[Translation Preview Font Size]** - **Path:** Home -> Drawer -> Settings -> Font Settings. Translation Preview Card-এ থাকা রেফারেন্স টাইটেল টেক্সট ("All praise is for Allah...") 17pt সিলেক্ট থাকা সত্ত্বেও Font Size স্বাভাবিকের চেয়ে ছোট দেখাচ্ছে এবং দ্বিতীয় লাইনে র‍্যাপ হচ্ছে না।

<!-- QM-086 · Quran Majeed -->
- [x] **[Tafseer Card Title vs Subtitle Hierarchy]** - **Path:** Home -> Drawer -> Tafseer List. প্রতিটি Available Tafseer Card-এর Title Font Size ছোট হয়ে গেছে, কিন্তু নিচের Subtitle Font Size তুলনামূলকভাবে বড় দেখাচ্ছে।

<!-- OU-004 · One Ummah -->
- [x] **[Both Devices - Time Picker / Typography]** - **Path:** Home -> Main Menu -> Settings -> Notification Settings -> Set Time. টাইম পিকার এবং সেটিংস পেজে ইংলিশ টেক্সট ও নাম্বার (যেমন: 2:45 PM) দেখানোর জন্য ভুলবশত বাংলা ফন্ট (Bangla Font) ব্যবহার করা হচ্ছে, যা দেখতে অদ্ভুত লাগছে। ([Fix: ইংলিশ নাম্বার এবং AM/PM টেক্সটের জন্য সঠিক English Font অ্যাসাইন করতে হবে])।

## 2. Offline / Empty state

<!-- QM-026 · Quran Majeed -->
- [x] **[Database Download Pop-up Message]** - **Path:** Home -> Quran Search. অফলাইনে সার্চ করতে গেলে 'Download Database' পপ-আপ আসে এবং কেবল ডেটাবেজ ডাউনলোড করার কথা বলে। কিন্তু সার্চ সিস্টেম যেহেতু এপিআই নির্ভর, তাই ইউজারকে ইন্টারনেট কানেকশন অন করার রিকোয়ারমেন্ট স্পষ্টভাবে জানানো দরকার। (ডায়ালগে শুধু ডাউনলোড না বলে ইন্টারনেট অন করার নোটিস বা অপশন প্রোপারলি হ্যান্ডেল করতে হবে)।

<!-- DR-033 · Dua & Ruqyah -->
- [ ] **[Cached Data Visibility in Offline]** - **Path:** Home -> বই -> যেকোনো বই -> Chapter List. ইন্টারনেট কানেকশন থাকা অবস্থায় কোনো বইয়ে প্রবেশ করার পর হঠাৎ ইন্টারনেট বন্ধ করে দিলে ক্যাশ থাকা সত্ত্বেও পুরো লিস্ট খালি দেখায়। (অলরেডি ক্যাশড হওয়া ডেটা যেন অফলাইনেও লিস্টে প্রোপারলি শো করে তা নিশ্চিত করতে হবে)।

<!-- QM-022 · Quran Majeed -->
- [x] **[Translation Offline Warning UI]** - **Path:** Home -> Quran -> Surah -> Detail Page -> Translation. নেট অফ থাকা অবস্থায় নতুন কোনো Translation সিলেক্ট করলে প্রতিটি Ayah-এর নিচে "Could not load the translation. Try again." লেখা এবং Retry বাটন চলে আসে, যা অ্যাপের সামগ্রিক UI-এর সাথে বেমানান। (ইন্টারনেট না থাকলে প্রতি আয়াতে এভাবে Error বাটন না দেখিয়ে আরও বেটার কোনো Offline UI/সিস্টেম থিঙ্ক করতে হবে)।

## 3. UI consistency / Layout

<!-- QM-012 · Quran Majeed -->
- [x] **[UI Inconsistency in Download Components]** - **Path:** Home -> Side Menu -> Download Manager. Download Manager এবং ভেতরের পেজগুলোর (যেমন Translation) ডাউনলোড আইকন, ডিলিট কনফার্মেশন ডায়ালগ ও ডাউনলোড প্রোগ্রেস বার ডিজাইনে অসঙ্গতি রয়েছে। (সবগুলো পেজের ডাউনলোড স্ট্যাটাস আইকন, ডিলিট ডায়ালগ এবং প্রোগ্রেস ইন্ডিকেটরের ডিজাইন একই রকম ও কনসিস্টেন্ট করতে হবে)।

<!-- DR-016 · Dua & Ruqyah -->
- [x] **[Date Text Truncation / Ellipsis]** - **Path:** Home -> Salah. ছোট স্ক্রিনের ডিভাইসে Prayer Time কার্ডের প্রথম ও দ্বিতীয় লাইনের ডেট টেক্সট (Islamic date এবং English date) ellipsis (...) হয়ে কেটে যাচ্ছে, যার কারণে সম্পূর্ণ ডেট দেখা যাচ্ছে না। (টেক্সট ellipsis না করে wrap করে second line-এ নামিয়ে দেওয়া উচিত)।

<!-- AH-230 · Al Hadith -->
- [x] **[Landscape Mode Layout Issue]** - **Path:** Home -> Calendar. Monthly Calendar page-টি landscape mode-এ ঠিকভাবে fit হচ্ছে না এবং screen-এর অর্ধেক অংশ জুড়ে দেখাচ্ছে। (Calendar page-টি landscape mode-এর জন্য fix করতে হবে)।

## 4. Localization

<!-- QM-001 · Quran Majeed -->
- [x] **[Memorization Tab Label Text Overflow]** - **Path:** Home -> Bottom Navigation Bar. German language select kora thakle Bottom Navigation Bar-e Memorization tab-er text ("Auswendiglernen") beshi boro howay shundormoto space fit hocche na ebong text wrap hoye layout nosto korche. (Bottom Navigation Bar-e boro text-er poriborte Page Title-e thaka "Memorierung" shobdoti bebohar kora jete pare).

<!-- AH-021 · Al Hadith -->
- [ ] **[Localization Issue & Unwanted Footnote]** - **Path:** Home -> Daily Hadith (حديث اليوم) / Hadith Details. Arabic interface থাকা সত্ত্বেও Book Name ("Sahih Bukhari"), Hadith Status Badge ("Sahih Hadith") এবং Footnote reference English-এ দেখাচ্ছে; এছাড়া হাদিসে কোনো footnote না থাকলেও Daily Hadith পেজে অপ্রত্যাশিত footnote জেনারেট হয়ে শো করছে। (Arabic ইন্টারফেসে সঠিক Arabic localization দেখাতে হবে এবং মূল হাদিসে footnote না থাকলে তা রিমুভ করতে হবে)।

<!-- QM-069 · Quran Majeed -->
- [x] **[Prayer Times 24-Hour Format Display]** - **Path:** Prayer Times. `নামাজের সময়` page-এ prayer time-গুলো ২৪-ঘণ্টা format-এ show করছে। (সময়গুলো ১২-ঘণ্টা format-এ দেখালে ভালো হয়, অথবা user-এর device-এর clock ২৪-ঘণ্টা format-এ থাকলে ২৪-ঘণ্টা এবং ১২-ঘণ্টা format-এ থাকলে ১২-ঘণ্টা format-এ দেখানোর system করলে বেটার হয়)।

## 5. Audio / Video / Download

<!-- DR-019 · Dua & Ruqyah -->
- [x] **[Video Auto-Pause & Restart on Rotation]** - **Path:** Home -> Dua -> Dua Video -> Video Details. ডিভাইস rotate বা ফুলস্ক্রিন ওরিয়েন্টেশন চেঞ্জ করলে ভিডিও অটো-পজ (pause) হয়ে যাচ্ছে এবং আবার প্রথম থেকে রিস্টার্ট হচ্ছে। (স্ক্রিন রোটেট করলে ভিডিও pause বা restart না হয়ে current playback position থেকেই smoothly যেন চলতে থাকে)।

<!-- DR-038 · Dua & Ruqyah -->
- [x] **[Network Reconnection Playback Failure]** - **Path:** Home -> Dua & Ruqyah -> Ruqyah -> Listen Ruqyah Audio. ইন্টারনেট ছাড়া প্লেয়ারে ঢুকলে 'No internet connection' এরর দেয়, কিন্তু পরবর্তীতে ইন্টারনেট কানেক্ট করে reload/play বাটনে ট্যাপ করলেও অডিও প্লে হয় না এবং 'Unable to play audio. Please try again' Toast/Error মেসেজ দেখায়; অন্য পেজে গিয়ে আবার ব্যাক করে আসলে তখন প্লে হয়। (ইন্টারনেট কানেকশন ফিরে আসলে পেজ লিভ না করেই যাতে ইনস্ট্যান্টলি অডিও রিলোড এবং প্লে হতে পারে তা ফিক্স করতে হবে)।

<!-- AH-123 · Al Hadith -->
- [x] **[Multiple Download Cancellation]** - **Path:** Home -> Download Manager. ডাউনলোড ম্যানেজারে একাধিক বই একসাথে ডাউনলোড চলাকালীন যেকোনো একটি ক্যানসেল করলে বাকি সব ডাউনলোডও একসাথে ক্যানসেল হয়ে যাচ্ছে। (যে আইটেমটি ক্যানসেল করা হচ্ছে শুধুমাত্র সেটাই ক্যানসেল হতে হবে, বাকিগুলোর ডাউনলোড চালু থাকবে)। (sufi - Video 3

## 6. Loading / Performance

<!-- AH-031 · Al Hadith -->
- [x] **[Shimmer Loading Shape Mismatch & Layout Shift]** — **Video 1**
<p>
**Path:** Home -> Subject-wise Hadith -> Subject Detail List. সাবজেক্টের লিস্টে ঢোকার সময় Shimmer Loading-এর শেপ (Round/Line) মূল কন্টেন্ট লোড হওয়ার কার্ড শেপের (Capsule/3-dot) সাথে মিলছে না এবং ডেটা লোড হওয়ার পর কন্টেন্ট পজিশন শিফট হচ্ছে। (Shimmer-এর প্লেসহোল্ডার শেপ ও পজিশন মূল কন্টেন্টের লেআউটের সাথে সঠিকভাবে অ্যালাইন করতে হবে)।
</p>

<p>
**Time:**

<!-- QM-038 · Quran Majeed -->
- [x] **[Translation Loading & Rendering Optimization]** - **Path:** Home -> Surah -> Detail Page. সুরা ডিটেইল পেজে ঢুকলে প্রথমে 'Loading translation...' টেক্সট দেখায় এবং পরে হঠাৎ করে একঝাঁকুনি দিয়ে ট্রান্সলেশনগুলো স্ক্রিনে আসে, যা দেখতে দৃষ্টিকটু লাগে। (ট্রান্সলেশন লোডিং স্টেট অপটিমাইজ করতে হবে এবং কনটেন্ট আরও স্মুথলি ও দ্রুত আগেভাগেই যাতে ডিসপ্লে করে সেই ব্যবস্থা করতে হবে)।

<!-- OU-010 · One Ummah -->
- [x] **[Both Devices - Tab Bar / Indicator]** - **Path:** Home -> Quran -> Tabs (Surah, Hizb, Para). ট্যাব পরিবর্তন করার সময় ট্যাবের টেক্সট বা ইন্ডিকেটর কাঁপছে (Jittering)। ফন্ট Light থেকে Bold হওয়ার কারণে এই ইস্যু হতে পারে। ([Fix: Tab Bar-এর ট্রানজিশন স্মুথ করতে হবে যাতে কোনো কাঁপুনি না থাকে])।

## 7. Navigation / Scroll

<!-- AH-048 · Al Hadith -->
- [x] **[Notification Click Double Navigation - Foreground]** - **Path:** Home -> পরিকল্পনা -> চলমান -> Plan Details. অ্যাপ ওপেন থাকা অবস্থায় (একই page বা অন্য page-এ) notification-এ click করলে, app দুইবার plan details page-এ navigate ইন করছে বা ঢুকছে। এর ফলে back button press করলে দুইবার back করে তারপর বের হতে হয়। (Notification-এ click করলে একবারই navigate ইন করা উচিত)।

<!-- DR-034 · Dua & Ruqyah -->
- [ ] **[Multiple Tap Navigation Stack Push]** - **Path:** Home -> বই -> আল-হিসনুল ওয়াকী -> Chapter / Dua Page. চ্যাপ্টার বা আইটেমে দ্রুত ডাবল ক্লিক বা মাল্টিপল ট্যাপ করলে একই পেইজ Navigation Stack-এ একাধিকবার পুশ হয়ে যায় এবং ব্যাক করার সময় ততবারই ব্যাক প্রেস করতে হয়। (নেভিগেশনে Debounce বা Multiple Click Prevention হ্যান্ডেল করতে হবে)।

<!-- QM-046 · Quran Majeed -->
- [x] **[Double Back Press Exit Logic]** - **Path:** Home. হোম পেজে ব্যাক প্রেস করার পর 'বের হওয়ার জন্য আবার ব্যাক বাটন ক্লিক করুন' Toast আসে। কিন্তু এই Toast স্ক্রিন থেকে চলে যাওয়ার (Dismiss হওয়ার) পরেও আবার ব্যাক প্রেস করলে অ্যাপ সরাসরি ক্লোজ হয়ে যাচ্ছে। (Toast স্ক্রিনে ভিজিবল থাকা অবস্থায় সেকেন্ড টাইম ব্যাক প্রেস করলেই কেবল অ্যাপ থেকে এক্সিট হবে। Toast চলে যাওয়ার পর ব্যাক প্রেস করলে সরাসরি এক্সিট না হয়ে পুনরায় Toast ট্রিগার হতে হবে)।

## 8. Notification / Reminder / Widget

<!-- AH-004 · Al Hadith -->
- [x] **[Notification Permission Banner & Settings Navigation Bug]** - **Path:** Home -> Plan -> Hadith Reading Planner. ডিভাইসে নোটিফিকেশন পারমিশন অ্যালাউ থাকা সত্ত্বেও পেজের টপে "Your plan is saved, but reminders are unavailable. Check notification permission and try again." ব্যানার প্রম্পটটি দেখাচ্ছে, নির্ধারিত সময়ে প্ল্যানারের নোটিফিকেশন আসছে না এবং ব্যানারের "Settings" বাটনে ট্যাপ করলে অ্যাপ সেটিংস পেজে রিডাইরেক্ট হচ্ছে না।

<!-- AH-003 · Al Hadith -->
- [x] **[Timely Notification Not Triggering]** - **Path:** Home -> Drawer Menu -> Settings -> Notification Settings. সেটিংস থেকে Daily Notification কিংবা Sadaqa reminder-এর টাইম সেট করে রাখা হলেও নির্ধারিত সময়ে ডিভাইসে কোনো পুশ নোটিফিকেশন আসছে না।

<!-- OU-027 · One Ummah -->
- [x] **[Android / Both Devices - Hijri Date Syncing]** - **Path:** Home -> Prayer Times Bar -> Adjust Hijri Date -> Home Screen Widget. অ্যাপের ভেতর থেকে হিজরি তারিখ পরিবর্তন/এডজাস্ট করলে (যেমন: ১৭ সফর) তা হোম স্ক্রিন উইজেটে আপডেট হচ্ছে না; উইজেটে আগের তারিখই (১৫ সফর) থেকে যাচ্ছে। ([অ্যাপের ভেতর হিজরি ডেট পরিবর্তনের সাথে উইজেটের রিয়েল-টাইম ডাটা সিঙ্ক নিশ্চিত করতে হবে])

## 9. State / Logic / Interaction

<!-- DR-025 · Dua & Ruqyah -->
- [ ] **[Incorrect Content Copied from Dua Card]** - **Path:** Home -> Dua -> Sleep -> Before Sleep. দোয়ার কার্ডের নিচের কপি মেনু থেকে 'শুধুমাত্র আরবি', 'শুধুমাত্র অনুবাদ' অথবা 'সম্পূর্ণ কপি' সিলেক্ট করলে সংশ্লিষ্ট কার্ডে থাকা দোয়ার টেক্সট কপি না হয়ে ক্লিপবোর্ডে সম্পূর্ণ ভিন্ন দোয়ার টেক্সট (যেমন: সুবহানাল্লাহ-এর জায়গায় আলহামদুলিল্লাহ, আল্লাহু আকবার ও ভিন্ন হাদিসের অংশ) কপি হয়ে পেস্ট হচ্ছে; বাংলা ও ইংরেজি উভয় ল্যাঙ্গুয়েজেই এই ডেটা মিসম্যাচ লক্ষ্য করা যায়।

<!-- DR-024 · Dua & Ruqyah -->
- [ ] **[Share Success Toast Displayed Prematurely]** - **Path:** Home -> Dua -> Dhikr -> Details. কোনো দোয়ার নিচে থাকা Share বাটনে ট্যাপ করার সাথে সাথেই সিস্টেম শেয়ার শিট ওপেন হওয়ার আগেই 'সফলভাবে শেয়ার হয়েছে' Toast মেসেজ চলে আসে; ইউজার আদৌ শেয়ার করলো কি করলো না তা ভ্যালিডেট না করেই টোস্টটি সবসময় শো করে।

<!-- OU-013 · One Ummah -->
- [x] **[Both Devices - Interactive Text / Word by Word]** - **Path:** Home -> Quran -> Surah Detail. সূরার কোনো শব্দের ওপর ক্লিক করলে (Word-by-Word) প্রথমে কোনো কাজ করছে না বা মৃত (Dead) মনে হচ্ছে। কিন্তু View Settings থেকে "শব্দে শব্দে" অপশনটি একবার টগল (Toggle) করে অন করার পর এটি কাজ করা শুরু করছে। ([Fix: Word-by-Word ফাংশনালিটির Default State ফিক্স করতে হবে যেন সেটিংসে না গিয়েও ক্লিক করলে সাথে সাথে কাজ করে])।

## 10. Content / Copy / Product UX

<!-- QM-024 · Quran Majeed -->
- [x] **[Surah Al-A'raaf Verse 1 Bangla Spelling Error]** - **Path:** Home -> Quran -> Surah -> Detail Page. সূরা আল-আ'রাফের প্রথম আয়াতের হরফে মুকাত্তাআত 'المص' (Alif-Lam-Mim-Sad)-এর বাংলা উচ্চারণে 'সদ'-এর জায়গায় ভুলবশত "চাঁদ" (আলিফ-লাম-মীম-চাঁদ) লেখা আছে। (Translation ডেটাবেজের এই টেক্সট/বানান মিসটেক সংশোধন করতে হবে)।

<!-- AH-112 · Al Hadith -->
- [x] **[Popular Search Suggestion Keywords]** - **Path:** Home -> Search. "জনপ্রিয় সার্চ" অপশনে অপ্রাসঙ্গিক এবং কোনো হাদিস রেজাল্ট আসে না এমন কি-ওয়ার্ড (যেমন: "নিজের জন্য পছন্দ") শো করছে। (অ্যানালাইসিস করে অর্থপূর্ণ এবং হাদিসের বেস্ট ম্যাচিং রেজাল্টযুক্ত কি-ওয়ার্ডগুলো সাজেশনে দিতে হবে)। (saif - BUG-5

<!-- OU-008 · One Ummah -->
- [x] **[Both Devices - App Intro / Tutorial Overlay]** - **Path:** Home. অ্যাপ ওপেন করলে কোরআন, হাদিস, দোয়ার মতো কমন ফিচারের ওপর Intro বা Tutorial দেখাচ্ছে, যা অপ্রয়োজনীয়। অন্যদিকে, যে আইকনগুলো ইউজার সহজে বুঝবে না (যেমন: উপরের 'i' আইকন বা Location আইকন), সেগুলোতে কোনো Intro নেই। এছাড়া Intro ভেতরের পেজগুলোতেও দেখাচ্ছে। ([Fix: কোরআন, হাদিসের মতো মেইন মডিউল থেকে Intro রিমুভ করতে হবে। শুধুমাত্র Header-এর আই-বাটন বা লোকেশন চেঞ্জ করার মতো ক্রিটিক্যাল ফিচারে Intro অ্যাড করতে হবে। Intro শুধুমাত্র First Page-এ সীমাবদ্ধ রাখতে হবে])।
