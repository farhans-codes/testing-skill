> টেস্ট: 2026-12-02 · Mode A · দোয়ার Copy / Share (Dua Details, Options sheet, Search, Daily Dua, Bookmark / Daily Review, আর একই helper ব্যবহার করা Ruqyah ও Dua Info)

# 🤲 Dua

### 📋 Dua Details (Copy / Share)

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> যেকোনো Category -> Dua Details -> Share icon. iPad-এ Share চাপলে share sheet আসে না, কোনো মেসেজও দেখায় না; অ্যাপ iPad সাপোর্ট করে অথচ টেক্সট share-এ popover-এর origin দেওয়া নেই। (iPad-এও share sheet খুলবে, Calendar share-এর মতো)। [**iOS Problem**]
  - 🔎 কোড: lib/core/utility/navigation_helpers.dart:47 (`ShareParams(text: text)`, `sharePositionOrigin` নেই; তুলনা: lib/features/monthly_calendar/presentation/ui/calendar_capture.dart:89-এ দেওয়া আছে; ios project-এ `TARGETED_DEVICE_FAMILY = "1,2"`) · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময় (sheet না আসা নাকি ক্র্যাশ, iPad-এ হাতে দেখুন; error গিলে ফেলা হয় বলে সম্ভবত নীরব ব্যর্থতা)

- [ ] **[Copied Arabic Ignores Indopak Script]** - **Path:** (কোড থেকে অনুমান) Home -> Settings -> Arabic Font-এ Indopak ফন্ট বাছাই -> Dua Details -> Copy -> "Only Arabic". স্ক্রিনে Indopak লিপির আরবি দেখালেও কপি/শেয়ার করা টেক্সটে সবসময় Uthmani লিপির আরবি যায়; paste করলে স্ক্রিনের লেখার সাথে মেলে না। (স্ক্রিনে যে লিপি দেখা যায় সেটাই কপি ও শেয়ার হবে)।
  - 🔎 কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:125 (`_resolveArabicText` সবসময় uthmani আগে নেয়; স্ক্রিন নেয় lib/core/services/arabic_font_service.dart:88 দিয়ে) · প্যাটার্ন: State / Logic / Interaction (≈DR-025) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে Indopak ফন্ট বাছা থাকলে সবসময় · কাছাকাছি: DR-025 (আলাদা উপসর্গ)

- [ ] **[Copy Success Toast Shown on Failure]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> Dua Details -> Copy -> যেকোনো option. কপি ব্যর্থ হলেও (টেক্সট তৈরি বা clipboard-এ লেখায় error) "Copied to clipboard" Toast আসে; "Failed to copy" মেসেজ কখনোই দেখানো হয় না। (ব্যর্থ হলে "Failed to copy", সফল হলে তবেই success Toast)।
  - 🔎 কোড: lib/features/duas/domain/usecases/dua/copy_dua_usecase.dart:16 (`doVoid` সব exception গিলে ফেলে, lib/core/base/base_use_case.dart:42) + lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:124 (শর্তহীন success, `catch` অংশে পৌঁছানো যায় না) · প্যাটার্ন: State / Logic / Interaction (≈DR-024) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে বিরল (কপি সত্যিই ব্যর্থ হলে)

- [ ] **[Copy Toast Missing After Recent Toast]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> Dua Details -> একটা দোয়া Copy, ৩-৪ সেকেন্ডের মধ্যে আরেকটা দোয়া Copy. প্রথম Toast-এর প্রায় ৩.৭ সেকেন্ডের মধ্যে আবার কপি (বা bookmark-এর Toast-এর পরপর কপি) করলে দ্বিতীয়বার কোনো "Copied to clipboard" Toast আসে না; ইউজার বোঝে না কপি হয়েছে কিনা। (প্রতিবার কপির পর feedback, আগের Toast সরিয়ে নতুনটা)।
  - 🔎 কোড: lib/core/external_libs/flutter_toast/toast_utility.dart:26 (সব Toast-এর জন্য একটাই `'toastUtility'` throttle, সময় `duration + 700ms`, throttled হলে মেসেজ ফেলে দেয়) · প্যাটার্ন: তালিকার বাইরে · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে পরপর দ্রুত কাজ করলে · কাছাকাছি: AH-217 (আলাদা উপসর্গ)

- [ ] **[Only Arabic Copy Includes Title and Reference]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> Dua Details -> Copy -> "Only Arabic" / "Only Translation". "Only Arabic" বাছলেও paste-এ দোয়ার নাম, "Reference: …" আর "Source: Dua And Ruqyah Android App, IRD" লাইন আসে; "Only Translation"-এও একই। (verify করতে হবে)।
  - 🔎 কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:63 (নাম সব scope-এ), :104 (reference), :118 (source) · প্যাটার্ন: তালিকার বাইরে · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময় (ইচ্ছাকৃত ডিজাইন হতে পারে)

- [ ] **[Copy Option Without Matching Content]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> শুধু আরবি বা শুধু অনুবাদ আছে এমন দোয়া -> Copy -> "Only Translation" / "Only Arabic". দোয়ায় অনুবাদ (বা আরবি) না থাকলেও চারটা option-ই দেখায়; নেই এমন অংশ বাছলে শুধু নাম, reference আর source লাইন কপি হয় আর "Copied to clipboard" দেখায়। (যে অংশ নেই তার option দেখাবে না)।
  - 🔎 কোড: lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:141 (`hasArabic || hasTranslation` হলেই পুরো picker), :164 (option স্থির) · প্যাটার্ন: তালিকার বাইরে · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে এমন দোয়ায় (ডেটায় কতগুলো আছে হাতে দেখুন)

- [ ] **[Android App Source Line on iOS]** - **Path:** (কোড থেকে অনুমান) Home -> Dua -> Dua Details -> Copy / Share. iPhone/iPad থেকে কপি বা শেয়ার করা টেক্সটের শেষে "Source: Dua And Ruqyah Android App, IRD" লেখা থাকে। (iOS-এ "Android" শব্দ ছাড়া source লাইন, যেমন Dua Info share-এর "Source: Dua And Ruqyah App")। [**iOS Problem**]
  - 🔎 কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:118 (`sourceDuaAndRuqyahAndroidApp`, platform দেখে না; lib/l10n/app_en.arb:1036) · প্যাটার্ন: Content / Copy / Product UX (তালিকার বাইরে) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iOS-এ সবসময়

### 🔍 Search Result (Copy / Share)

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> Search -> Result card -> Share icon. Dua Details-এর মতোই iPad-এ share sheet আসে না। (iPad-এও share sheet খুলবে)। [**iOS Problem**]
  - 🔎 কোড: lib/features/search/presentation/presenters/search_presenter.dart:750, :789 (দুটোই `shareText`) · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়

- [ ] **[Search Copy No Feedback on Android]** - **Path:** (কোড থেকে অনুমান) Home -> Search -> Result card -> Copy icon. Android-এ সার্চ ফলাফল থেকে কপি করলে অ্যাপ কোনো Toast দেখায় না; Android 12 ও তার নিচে system-ও কিছু দেখায় না, তাই কপি হয়েছে কিনা বোঝা যায় না। Dua Details থেকে কপিতে Toast আসে। (সব Android ভার্সনে কপির feedback, Dua Details-এর মতো)। [**Android Problem**]
  - 🔎 কোড: lib/features/search/presentation/presenters/search_presenter.dart:807, :840 (`if (!Platform.isAndroid)`; OS ভার্সন দেখে না) · প্যাটার্ন: State / Logic / Interaction (≈AH-096) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে Android 12 ও নিচে সবসময়

- [ ] **[Search Copy Missing Copy Options]** - **Path:** (কোড থেকে অনুমান) Home -> Search -> Result card -> Copy icon. একই দোয়া Dua Details থেকে কপি করলে "Only Arabic / Only Translation / Arabic & Translation / Full Copy" sheet আসে, কিন্তু সার্চ ফলাফল থেকে কপি করলে sheet ছাড়াই সব কিছু কপি হয়। (verify করতে হবে)।
  - 🔎 কোড: lib/features/search/presentation/presenters/search_presenter.dart:798 বনাম lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:95 · প্যাটার্ন: তালিকার বাইরে · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময়

- [ ] **[Copied Arabic Ignores Indopak Script]** - **Path:** (কোড থেকে অনুমান) Home -> Search -> Result card -> Copy / Share. Indopak ফন্ট বাছা থাকলেও সার্চ থেকে কপি/শেয়ারে সার্চ ফলাফলের একটাই আরবি ফিল্ড যায়, যা স্ক্রিনের লিপির সাথে নাও মিলতে পারে। (স্ক্রিনে যে লিপি দেখা যায় সেটাই কপি হবে)।
  - 🔎 কোড: lib/features/search/presentation/presenters/search_presenter.dart:858 (`uthmani: result.arabicText`) · প্যাটার্ন: State / Logic / Interaction (≈DR-025) · নিশ্চয়তা: কোডে সম্ভবত (arabicText কোন লিপির তা সার্চ index থেকে হাতে দেখুন), ইউজার দেখবে Indopak ফন্টে

### 📅 Daily Dua

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> Daily Dua -> Share icon. iPad-এ share sheet আসে না। (iPad-এও share sheet খুলবে)। [**iOS Problem**]
  - 🔎 কোড: lib/features/daily_dua/presentation/presenters/daily_dua_presenter.dart:157 → `ShareDuaUseCase` → `shareText` · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়

- [ ] **[Share Success Toast Missing]** - **Path:** (কোড থেকে অনুমান) Home -> Daily Dua -> Share icon. শেয়ার সফল হলে Dua Details আর Search-এ "Content shared successfully" Toast আসে, কিন্তু Daily Dua থেকে শেয়ারে কিছুই আসে না; share খোলা ব্যর্থ হলেও কোনো মেসেজ নেই। (সব জায়গায় একই আচরণ)।
  - 🔎 কোড: lib/features/daily_dua/presentation/presenters/daily_dua_presenter.dart:154 (ফেরত আসা status ব্যবহার হয় না) · প্যাটার্ন: UI consistency / Layout (≈DR-026) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময়

### 🔖 Bookmark / Daily Review

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> Bookmark -> Review card -> Share. iPad-এ share sheet আসে না। (iPad-এও share sheet খুলবে)। [**iOS Problem**]
  - 🔎 কোড: lib/features/daily_review/presentation/ui/daily_review_actions.dart:53 → `shareText` · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়

- [ ] **[Share Success Toast Missing]** - **Path:** (কোড থেকে অনুমান) Home -> Bookmark -> Review card -> Share. শেয়ার সফল বা ব্যর্থ, কোনো ক্ষেত্রেই মেসেজ নেই; Dua Details-এ আছে। (সব জায়গায় একই আচরণ)।
  - 🔎 কোড: lib/features/daily_review/presentation/ui/daily_review_actions.dart:51 · প্যাটার্ন: UI consistency / Layout (≈DR-026) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময়

---

# 🌿 Ruqyah

### 📋 Ruqyah Sunnah Content (Copy / Share)

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> Ruqyah -> Sunnah content card -> Share icon. iPad-এ share sheet আসে না, মেসেজও নেই। (iPad-এও share sheet খুলবে)। [**iOS Problem**]
  - 🔎 কোড: lib/features/ruqyah/presentation/ui/widgets/ruqyah_sunnah_content_widget.dart:101 → `shareText` · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়

- [ ] **[Android App Source Line on iOS]** - **Path:** (কোড থেকে অনুমান) Home -> Ruqyah -> Sunnah content card -> Copy / Share. iOS-এও টেক্সটের শেষে "Source: Dua And Ruqyah Android App, IRD"। (iOS-এ "Android" ছাড়া source লাইন)। [**iOS Problem**]
  - 🔎 কোড: lib/features/ruqyah/presentation/ui/widgets/ruqyah_sunnah_content_widget.dart:71 · প্যাটার্ন: Content / Copy / Product UX (তালিকার বাইরে) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iOS-এ সবসময়

---

# ℹ️ Dua Info

### 📄 Dua Info Details (Share)

- [ ] **[Share Sheet Not Opening on iPad]** - **Path:** (কোড থেকে অনুমান) Home -> দোয়ার গুরুত্ব -> Details -> App Bar-এর Share icon. iPad-এ share sheet আসে না। (iPad-এও share sheet খুলবে)। [**iOS Problem**]
  - 🔎 কোড: lib/features/dua_info/domain/usecases/share_dua_info_usecase.dart:16 → `shareText` · প্যাটার্ন: State / Logic / Interaction (eval smell) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়

## আগে থেকে জানা (খোলা বাগ), কোডে যা পেলাম

- **DR-024** (Share Success Toast Displayed Prematurely): কোড দেখে fix হয়েছে মনে হয়। Dua Details-এর Share (dua_interaction_presenter.dart:201-203) আর Options sheet-এর Share (options_bottom_sheet.dart:560-564) দুটোই এখন share-এর ফল `await` করে, শুধু `ShareResultStatus.success` হলে Toast দেখায়। হাতে যাচাই করে Notion-এ টিক দিন। সাবধান: Android-এ chooser থেকে একটা অ্যাপ বাছলেই `success` আসে, আসলে পাঠানো না হলেও; নিচে "হাতে দেখুন"-এ আছে।
- **DR-025** (Incorrect Content Copied from Dua Card): কোড থেকে বোঝা যায়নি। এখন card আর Options sheet দুটোই যে দোয়ার entity-তে ট্যাপ হয়েছে সেটাই সরাসরি formatter-এ দেয় (dua_interaction_service.dart:62, options_bottom_sheet.dart:525), index বা "selected dua" দিয়ে নয়; ভুল দোয়া আসার পথ কোডে পাইনি। তবে card widget cache হয় (dua_card_builder.dart:284), তাই হাতে দেখা জরুরি। নতুন পাওয়া "Copied Arabic Ignores Indopak Script" একই এলাকার, কিন্তু আলাদা উপসর্গ।
- **DR-023** (Word by Word Text Selection & Copy): এটা long-press টেক্সট সিলেকশনের বাগ, Copy বাটনের নয়; এই রিভিউর পরিধিতে দেখা হয়নি।

## হাতে দেখুন (কোড পড়ে যাচাই করা যায়নি)

- iPad-এ প্রতিটা Share (উপরের ৬টা জায়গা): sheet আসে না, নাকি ক্র্যাশ করে।
- DR-025: লিস্টের মাঝের/শেষের card থেকে, আর grouped দোয়া (একটা card-এ একাধিক দোয়া) থেকে চারটা copy option-ই চালিয়ে paste মিলিয়ে দেখুন, বাংলা ও ইংরেজিতে; Options sheet (⋮) -> Copy দিয়েও।
- Android-এ Share চেপে একটা অ্যাপ বাছুন, তারপর না পাঠিয়ে back করুন: "Content shared successfully" Toast আসা উচিত নয় (কোডে `success` হলে আসবে)। share sheet বাতিল করলে Toast আসা উচিত নয়।
- Android 13+-এ Dua Details থেকে কপি: system-এর clipboard chip আর অ্যাপের Toast দুটো একসাথে আসে কিনা (কোডে `shouldShowAppCopySuccessToast()` সবসময় true)।
- কপির পর full-screen campaign (৩ দিন পর পর) এলে "Copied to clipboard" Toast তার নিচে/পেছনে পড়ে কিনা (dua_interaction_presenter.dart:115)।
- Search থেকে কপি/শেয়ার করা টেক্সট বনাম একই দোয়ার Dua Details-এর "Full Copy": transliteration, note আর grouped দোয়ার অংশ দুই জায়গায় একই কিনা (সার্চের `meaning` ফিল্ড `note` হিসেবে যায়, search_presenter.dart:861)।
- উর্দু (RTL) ভাষায় কপি করা টেক্সটের "حوالہ:" আর source লাইনের ক্রম paste করে দেখুন।
- লুকানো: Options sheet-এর "Share Screenshot" option সব জায়গায় মন্তব্য করা (`// TODO: Next version feature`); চালু করার আগে আলাদা করে দেখুন। ওই পেজের আরবিও সবসময় uthmani নেয় (screenshot_preview_card.dart:106)।
