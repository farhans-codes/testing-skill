## দোয়ার Copy ও Share (Dua & Ruqyah): ৯টা সম্ভাব্য বাগ

মোড: A (Code Review)। শুধু কোড পড়ে দেখা হয়েছে, অ্যাপ চালানো হয়নি, কোনো ফাইল বদলানো হয়নি।
৯টার মধ্যে ৩টা আমাদের আসল বাগের প্যাটার্নে মেলে, ৬টা "তালিকার বাইরে" (নতুন পর্যবেক্ষণ)।

যা যা দেখেছি:
- দোয়া card-এর Copy/Share: `dua_interaction_service.dart`, `dua_interaction_presenter.dart`, `copy_dua_usecase.dart`, `share_dua_usecase.dart`, `format_dua_for_sharing_usecase.dart`, `dua_group_resolver.dart`
- Options bottom sheet-এর Copy / Share / Share Screenshot: `options_bottom_sheet.dart`
- Share Screenshot পেজ: `share_screenshot_page.dart`, `share_screenshot_presenter.dart`, `screenshot_preview_card.dart`
- helper: `navigation_helpers.dart` (`copyText`, `shareText`), `base_use_case.dart`, `trial_utility.dart`
- অন্য জায়গা থেকে দোয়া copy/share: Search (`search_presenter.dart`), Daily Dua, Daily Review / Bookmark
- copy/share-এর ১৪টা l10n key ছয়টা `app_*.arb`-এই আছে (কোনো key বাদ পড়েনি)

### কার্যকারিতা

- [ ] [Copy Failure Still Shows Success Toast] - Path: (কোড থেকে অনুমান) Home -> Dua -> যেকোনো দোয়া -> Copy -> যেকোনো অপশন
  কপি ব্যর্থ হলেও (formatting বা clipboard-এ exception) "কপি হয়েছে" Toast দেখাবে, "কপি করা যায়নি" কখনোই দেখাবে না। কারণ `CopyDuaUseCase.execute` পুরো কাজটা `doVoid`-এ মোড়া, যা সব exception গিলে ফেলে; ফলে presenter-এর `catch` শাখা (`failedToCopy`, `CopyActionResult.failure`) কখনো চলে না। টেক্সট ফাঁকা হলে `return` করে, তখনও success Toast আসে।
  কোড: lib/features/duas/domain/usecases/dua/copy_dua_usecase.dart:16-24, lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:103-129, lib/core/base/base_use_case.dart:41 · প্যাটার্ন: State / Logic / Interaction (DR-024-এর কাছাকাছি: কাজ হয়েছে কিনা না দেখে success Toast) · নিশ্চয়তা: কোডের আচরণ নিশ্চিত; ইউজার দেখবে শুধু কপি ব্যর্থ হলে, যা বিরল, তাই সম্ভবত
  [Suggested fix: কপি সত্যিই হলে তবেই success Toast; ব্যর্থ হলে "কপি করা যায়নি"।]

### UI

- [ ] [Share Screenshot Page Not Localized] - Path: (কোড থেকে অনুমান) Home -> Dua -> যেকোনো দোয়া -> Options (⋮) -> Share Screenshot
  বাংলা বা অন্য যেকোনো ভাষায় পুরো পেজ English-এ থাকে: App Bar-এ "Share ScreenShots", বাটনে "Edit Image", "Download Screenshot", "Saving...", আর Toast-এ "Screenshot saved to gallery!" / "Failed to save screenshot"। সব string কোডে সরাসরি লেখা, l10n key নেই।
  কোড: lib/features/dua_info/presentation/pages/share_screenshot_page.dart:161, 205, 342, 347 (title একই ফাইলের `AppBar`-এ); lib/features/dua_info/presentation/widgets/screenshot_preview_card.dart:102 ("Image not found") · প্যাটার্ন: Localization (QM-065, OU-021) · নিশ্চয়তা: নিশ্চিত
  [Suggested fix: পেজের সব লেখা আর Toast অ্যাপের ভাষায়।]

- [ ] [Screenshot Arabic Text Truncated With Ellipsis] - Path: (কোড থেকে অনুমান) Home -> Dua -> লম্বা আরবি দোয়া -> Options -> Share Screenshot
  লম্বা দোয়ায় (যেমন আয়াতুল কুরসি বা বড় font size-এ) আরবি টেক্সট ১০ লাইনের পর "…" দিয়ে কেটে যাবে, আর সেই অসম্পূর্ণ দোয়াই ছবিতে সেভ হবে। `maxLines: 10` + `TextOverflow.ellipsis` বসানো।
  কোড: lib/features/dua_info/presentation/widgets/screenshot_preview_card.dart:159-160 · প্যাটার্ন: UI consistency / Layout (DR-016, DR-022: গুরুত্বপূর্ণ কনটেন্ট ellipsis-এ কাটা) · নিশ্চয়তা: সম্ভবত (কোন দোয়া ১০ লাইন ছাড়ায় তা ডিভাইসে দেখতে হবে)
  [Suggested fix: ছবিতে পুরো দোয়া আসা উচিত; না ধরলে font ছোট হোক বা ছবি লম্বা হোক।]

- [ ] [Copied Dua Footer Says Android App on iOS] - Path: (কোড থেকে অনুমান) Home -> Dua -> যেকোনো দোয়া -> Copy / Share
  iPhone থেকে দোয়া copy বা share করলেও শেষে "Source: Dua And Ruqyah Android App, IRD" যায়। অথচ Search-এর অন্য কনটেন্ট, বই আর Dua Info share করলে যায় "Source: Dua And Ruqyah App"। একই জিনিসের দুটো আলাদা key, আর দোয়ার ক্ষেত্রে platform দেখা হয় না।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:117 (তুলনা: lib/features/search/presentation/presenters/search_presenter.dart:787) · প্যাটার্ন: Content / Copy (QM-018: একই জিনিসের দুটো l10n key) · নিশ্চয়তা: নিশ্চিত
  [Suggested fix: সব জায়গায় একই source লাইন, platform-নিরপেক্ষ।]

### তালিকার বাইরে (আসল বাগের প্যাটার্নে নেই)

গুরুত্ব অনুযায়ী সাজানো; প্রথম তিনটা কার্যকারিতার বাগ।

- [ ] [Share Screenshot Page Has No Share Action] - Path: (কোড থেকে অনুমান) Home -> Dua -> যেকোনো দোয়া -> Options -> Share Screenshot
  অপশনের নাম "Share Screenshot", কিন্তু পেজে আছে শুধু "Edit Image" আর "Download Screenshot" (gallery-তে সেভ)। share sheet খোলার কোনো বাটন নেই। presenter-এ `shareScreenshot()` লেখা আছে, কিন্তু কোথাও থেকে ডাকা হয় না।
  কোড: lib/features/dua_info/presentation/pages/share_screenshot_page.dart:130-218, lib/features/dua_info/presentation/presenters/share_screenshot_presenter.dart:158 · নিশ্চয়তা: নিশ্চিত (ইচ্ছাকৃত ডিজাইন হলে অপশনের নাম বদলানো দরকার)
  [Suggested fix: পেজে Share বাটন, যা ছবিটা share sheet-এ দেয়।]

- [ ] [Screenshot Settings Cancel Does Not Revert Changes] - Path: (কোড থেকে অনুমান) ... -> Share Screenshot -> Edit Image -> Cancel
  Edit Image-এ font size, blur, রং, overlay বদলে Cancel চাপলে বদলগুলো থেকে যায়, কারণ প্রতিটা slider/picker সাথে সাথেই presenter-এ লিখে দেয় আর Cancel সেই বদলে যাওয়া মানই আবার পড়ে। উল্টো দিকে Cancel সবসময় background-কে প্রথম ছবিতে ফিরিয়ে দেয়, আগে Apply করা background থাকলেও।
  কোড: lib/features/dua_info/presentation/pages/share_screenshot_page.dart:237-275 (onChange), 278-289 (onCancel) · নিশ্চয়তা: নিশ্চিত
  [Suggested fix: Cancel চাপলে Edit খোলার আগের অবস্থায় ফেরা, background সহ।]

- [ ] [Text Share Fails Silently on iPad] - Path: (কোড থেকে অনুমান) iPad: Home -> Dua -> যেকোনো দোয়া -> Share
  `shareText` helper `SharePlus.instance.share`-এ `sharePositionOrigin` দেয় না। iPad-এ share_plus এটা ছাড়া exception দেয়; helper সেটা ধরে `unavailable` ফেরত দেয়, ফলে Share চাপলে কিছুই হয় না, কোনো মেসেজও আসে না। একই প্রজেক্টের Share App dialog-এ origin হিসাব করা আছে (`_shareOrigin`), এখানে নেই। দোয়া, Search, বই, Ruqyah, Dua Info সব টেক্সট share এই helper দিয়ে যায়।
  কোড: lib/core/utility/navigation_helpers.dart:40-54 (তুলনা: lib/core/widgets/share_screenshot/share_screen_shot_popup_dialog.dart:117, 132-146) · নিশ্চয়তা: সম্ভবত (iPad-এ চালিয়ে দেখতে হবে; share_plus 13.3.0)
  [Suggested fix: iPad-এ share sheet খোলা; ব্যর্থ হলে অন্তত error মেসেজ।]

- [ ] [Copy Confirmation Inconsistent Between Search and Dua Card] - Path: (কোড থেকে অনুমান) Android: Home -> Search -> দোয়ার ফলাফল -> Copy
  Android-এ Search থেকে copy করলে অ্যাপ কোনো Toast দেখায় না (কোডের মন্তব্য: system নিজেই chip দেখায়)। কিন্তু সেই system chip শুধু Android 13+ এ আছে; Android 12 ও নিচে ইউজার কোনো নিশ্চয়তাই পায় না। দোয়া card আর Ruqyah থেকে copy করলে সব Android-এ Toast আসে (Android 13+ এ chip আর Toast দুটোই)।
  কোড: lib/features/search/presentation/presenters/search_presenter.dart:806-809, 838-842; lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:124; lib/core/utility/navigation_helpers.dart:23 · নিশ্চয়তা: নিশ্চিত (কোড), Android 12 ডিভাইসে মিলিয়ে দেখুন
  [Suggested fix: সব স্ক্রিনে copy-র পর একই নিয়মে নিশ্চয়তা দেখানো।]

- [ ] [Copied Arabic Script Ignores Selected Arabic Font] - Path: (কোড থেকে অনুমান) Settings-এ IndoPak font -> Home -> Dua -> যেকোনো দোয়া -> Copy / Share Screenshot
  ইউজার IndoPak script বেছে রাখলেও copy/share-এর টেক্সট সবসময় Uthmani থেকে নেওয়া হয় (ক্রম: uthmani, clean, indopak)। Share Screenshot-এ টেক্সট নেওয়া হয় `uthmani ?? indopak ?? content` দিয়ে, কিন্তু font family নেওয়া হয় ইউজারের বাছাই করা font থেকে; ফলে IndoPak font-এ Uthmani টেক্সট রেন্ডার হতে পারে। `??` ফাঁকা string ধরে না, তাই `uthmani` ফাঁকা ("") হলে ছবিতে আরবি অংশই থাকবে না।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:122-136; lib/features/dua_info/presentation/widgets/screenshot_preview_card.dart:130, 145-148 · নিশ্চয়তা: সম্ভবত (কাছাকাছি প্যাটার্ন: OU-001/OU-004 font বাছাই)
  [Suggested fix: স্ক্রিনে যে script দেখা যায়, copy আর ছবিতেও সেটাই।]

- [ ] [Screenshot Shows Only First Part of Grouped Dua] - Path: (কোড থেকে অনুমান) Home -> Dua -> একাধিক অংশের (grouped) দোয়া -> Options -> Share Screenshot
  Copy আর Share-এ grouped দোয়ার সব অংশ যায় (`DuaGroupResolver`), কিন্তু Share Screenshot পেজ শুধু মূল `duaEntity`-র আরবি/অনুবাদ/রেফারেন্স আঁকে; `groups`-এর বাকি অংশ ছবিতে আসে না।
  কোড: lib/features/dua_info/presentation/widgets/screenshot_preview_card.dart:129-139; lib/features/dua_info/presentation/pages/share_screenshot_page.dart:112-117 · নিশ্চয়তা: সম্ভবত (grouped দোয়া দিয়ে দেখতে হবে)

### আগে থেকে জানা (এখনো open), কোডে যা পেলাম

- **DR-025 (Incorrect Content Copied from Dua Card):** কোডে কারণ খুঁজে পাইনি। card থেকে `dua` সরাসরি callback-এ যায়, shared "selected dua" বা index ব্যবহার হয় না; card-এর widget cache এই পেজগুলোতে বন্ধ থাকে (`layoutMetrics` দেওয়া থাকায়)। বাগটা এখনো হয় কিনা হাতে দেখা দরকার (নিচে)।
- **DR-024 (Share Success Toast Displayed Prematurely):** কোডে এখন তিন জায়গাতেই `ShareResultStatus.success` দেখে তবে Toast দেওয়া হয় (dua card, options sheet, Search)। কোড দেখে fix হয়ে গেছে মনে হয়; যাচাই করে Notion-এ টিক দেওয়া যেতে পারে। তবে Android-এ টার্গেট অ্যাপ বাছাই করলেই `success` আসে, তাই নিচের চেকটা করুন।

### কোড পড়ে যাচাই করা যায়নি, হাতে দেখুন

- [ ] লিস্টের মাঝের ও শেষের card থেকে চারটা অপশনেই (Only Arabic, Only Translation, Arabic & Translation, Full) copy করে paste মিলিয়ে দেখুন, বাংলা ও English দুই ভাষায় → ওই card-এরই টেক্সট আসা উচিত। (DR-025)
- [ ] Share চেপে share sheet বাতিল করুন → "শেয়ার হয়েছে" Toast আসা উচিত নয়। Android-এ একটা অ্যাপ বেছে নিয়ে পাঠানোর আগেই ফিরে আসুন → Toast আসে কিনা। (DR-024)
- [ ] "Only Arabic" দিয়ে copy করে paste করুন → এখন কোড অনুযায়ী দোয়ার নাম, "Reference:" আর Source লাইনও সাথে যায় (`format_dua_for_sharing_usecase.dart:61-63, 100-117`)। এটা ইচ্ছাকৃত কিনা প্রোডাক্ট থেকে নিশ্চিত হোন।
- [ ] Grouped দোয়ায়, যার প্রথম অংশে আরবি/অনুবাদ নেই → Copy চাপলে অপশন sheet আসে কিনা। কোডে শুধু প্রথম অংশ দেখে sheet দেখানো হয় (`dua_interaction_presenter.dart:95-98`), না থাকলে সরাসরি সব কপি হয়।
- [ ] Bookmark / Memorization / Scheduler পেজের Options sheet থেকে Copy → "কপি হয়েছে" Toast আসে কিনা, বিশেষ করে আগে একবার Dua details পেজ খুলে বন্ধ করার পর। এই পথে Toast নির্ভর করে `DuaDetailsPresenter`-এর জীবনচক্রের উপর (`options_bottom_sheet.dart:523-525`), যা কোড পড়ে নিশ্চিত হওয়া যায়নি।
- [ ] Daily Dua আর Bookmark/Daily Review থেকে Share → সফল হলে কোনো Toast আসে না, অথচ দোয়া card থেকে আসে। কোনটা প্রত্যাশিত তা ঠিক করুন।
- [ ] Share Screenshot-এ gallery permission না দিলে → এখন শুধু "Failed to save screenshot" দেখায়, কারণ বলে না (`share_screenshot_page.dart:311-316, 347`)।
