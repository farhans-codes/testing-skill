## দোয়ার Copy ও Share (Dua & Ruqyah): ৫টা সম্ভাব্য বাগ

পরিধি: `dua_interaction_presenter.dart` (handleCopyDua / handleShareDua), `copy_dua_usecase.dart`, `share_dua_usecase.dart`, `format_dua_for_sharing_usecase.dart`, `base_use_case.dart` (doVoid/mapResultToEither), `navigation_helpers.dart` (shareText), `options_bottom_sheet.dart` (_handleCopyDua/_handleShareDua), `dua_group_resolver.dart`। কোনো কোড বদলানো হয়নি।

### কার্যকারিতা

- [ ] [Copy Shows "Copied to clipboard" Even When Copy Fails] - Path: Home -> Dua -> <যেকোনো ক্যাটাগরি> -> Details -> Copy
  `CopyDuaUseCase.execute` পুরো কাজ `doVoid`-এর ভেতরে চালায়। `doVoid` → `mapResultToEither` exception গিলে `Left` ফেরত দেয়, কিন্তু `doVoid` সেটা ফেলে দেয়, তাই কোনো exception presenter পর্যন্ত আসে না। ফলে presenter-এর `catch (_)` আর `failedToCopy` message কখনো চলে না, আর format ব্যর্থ হলে (যেমন `No duas provided for formatting`), formatted text ফাঁকা হলে (early return) বা `Clipboard.setData` ব্যর্থ হলেও ইউজার "কপি হয়েছে" দেখে, অথচ clipboard-এ কিছুই যায়নি। options sheet-এর failure শাখাও (`somethingWentWrong`) অচল।
  কোড: lib/features/duas/domain/usecases/dua/copy_dua_usecase.dart:17 · lib/core/base/base_use_case.dart:41 · lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:124 · প্যাটার্ন: State / Logic / Interaction (≈DR-024)
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে বিরল অবস্থায় (কপি ব্যর্থ হলে)
  Suggested fix: CopyDuaUseCase-এ `getRight` ব্যবহার করুন বা bool/Either ফেরত দিন; ফাঁকা text হলে failure ধরুন; presenter ফলাফল দেখে toast দিক।

- [ ] [Copied Arabic Ignores Selected Arabic Script (IndoPak)] - Path: Settings -> Arabic Font -> IndoPak -> Dua -> Details -> Copy -> শুধু আরবি
  `_resolveArabicText` সবসময় আগে `uthmani`, তারপর `clean`, তারপর `indopak` নেয়। ইউজার Settings-এ IndoPak বেছে নিলেও (`ArabicFontType`, `arabic_font_service.dart`) কপি/শেয়ার করা আরবি Uthmani লিপিতে যায়, স্ক্রিনে যা দেখছেন তার সাথে মেলে না।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:128 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত (ইচ্ছাকৃত কিনা product-এর কাছে জানতে হবে) · ইউজার দেখবে IndoPak/Clean বেছে নিলে সবসময়

- [ ] ["Only Arabic" / "Only Translation" Copy Still Includes Title, Reference and Source] - Path: Dua -> Details -> Copy -> শুধু আরবি
  scope যা-ই হোক, `dua.name`, reference লাইন আর source লাইন সবসময় যোগ হয়। ফলে "শুধুমাত্র আরবি" কপি করলে বাংলা/ইংরেজি শিরোনাম, "রেফারেন্স" আর "উৎস: …" লাইনও চলে আসে; লেবেলের সাথে ফল মেলে না।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:61, :99-:113 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে সবসময় (ডিজাইন অনুযায়ী কিনা নিশ্চিত করুন)

- [ ] [Share Failure Gives No Feedback] - Path: Dua -> Details -> Share / Options sheet -> Share
  `shareText` আর `ShareDuaUseCase` সব error গিলে `ShareResultStatus.unavailable` ফেরত দেয়, কখনো throw করে না। presenter ও options sheet শুধু `success` হলে message দেখায়, তাই format বা share sheet খুলতে ব্যর্থ হলে ইউজার কিছুই দেখে না (ট্যাপ করে কিছু হয় না)। options sheet-এর `.catchError` (somethingWentWrong) কখনো চলে না।
  কোড: lib/features/duas/domain/usecases/dua/share_dua_usecase.dart:31 · lib/core/widgets/bottomsheets/options_bottom_sheet.dart:563 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে বিরল অবস্থায়

### UI / কনটেন্ট

- [ ] [Copied/Shared Text Says "Android App" on iOS] - Path: (iOS) Dua -> Details -> Copy/Share
  প্রতিটা কপি/শেয়ারের শেষে `sourceDuaAndRuqyahAndroidApp` বসে: "Source: Dua And Ruqyah Android App, IRD" (সব ৬টা arb-এ একই)। platform দেখা হয় না, তাই iPhone থেকে শেয়ার করলেও "Android App" লেখা যায়।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:117 · lib/l10n/app_en.arb:1036 · প্যাটার্ন: Content / Copy / Product UX (তালিকার বাইরে)
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে iOS-এ সবসময়

### আগে থেকে জানা (খোলা বাগ), কোডে যা পেলাম

- **DR-024** (Share-এ আগেভাগে success Toast): কোড দেখে fix হয়েছে মনে হয়। presenter ও options sheet দুই জায়গাতেই `ShareResultStatus.success` দেখেই Toast দেয়। হাতে যাচাই করে Notion-এ টিক দিন (share sheet খুলে বাতিল করুন → Toast আসা উচিত নয়)।
- **DR-025** (কপি করলে অন্য দোয়ার টেক্সট): কোড থেকে বোঝা যায়নি। এখনকার পথে card/options sheet যে `DuaEntity` পায় সেটাই format হয়, ভুল index বা shared selected item চোখে পড়েনি। তবে card-এর callback কোন `dua` পাঠায় তা cache করা widget (`DuaCardBuilder` cache) থেকে আসে, তাই হাতে দেখুন।
- **DR-023** (Word by Word সিলেক্ট/কপি): পরিধির বাইরে (টেক্সট সিলেকশন, Copy বাটন নয়); যাচাই করিনি।

### কোড পড়ে যাচাই করা যায়নি, হাতে দেখুন

- [ ] Before Sleep-এর মতো লিস্টের মাঝের/শেষের card থেকে চারটা copy option চেপে paste মিলিয়ে দেখুন, বাংলা ও ইংরেজিতে → ঠিক সেই দোয়ার লেখা আসা উচিত (DR-025)
- [ ] grouped দোয়া (একাধিক অংশ) কপি/শেয়ার করুন → স্ক্রিনে যত অংশ দেখা যায় ঠিক ততগুলো, পুনরাবৃত্তি ছাড়া আসা উচিত (`getDuasForGroupedDua` আর formatter দুই জায়গাতেই group resolve হয়; nested group থাকলে বাড়তি অংশ আসতে পারে)
- [ ] Copy-র পর full-screen ad/campaign (`FullScreenAdPlacement.share` placement দিয়ে) আর "কপি হয়েছে" Toast একসাথে এলে Toast চাপা পড়ে কিনা
