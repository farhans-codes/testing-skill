## দোয়ার Copy ও Share (Dua & Ruqyah): 7টা সম্ভাব্য বাগ

পরিধি: `options_bottom_sheet.dart` (Copy/Share মেনু) → `DuaDetailsPresenter` → `DuaInteractionPresenter.handleCopyDua/handleShareDua` → `CopyDuaUseCase` / `ShareDuaUseCase` → `FormatDuaForSharingUseCase` → shared helper `shareText` (`core/utility/navigation_helpers.dart`), আর wrapper `BaseUseCase.doVoid/mapResultToEither`। কোড বদলানো হয়নি।

### কার্যকারিতা

- [ ] [Copy Shows "Copied" Toast Even When Copy Fails] - Path: Home -> Dua -> Details -> ⋮ Options -> Copy -> (যেকোনো scope)
  `CopyDuaUseCase` পুরো কাজটা `doVoid`-এ মোড়ানো, যা `mapResultToEither`-এর মাধ্যমে সব exception গিলে ফেলে। তাই format বা `Clipboard.setData` ব্যর্থ হলেও `handleCopyDua`-র `try` কখনো `catch`-এ যায় না, শর্তহীনভাবে "কপি হয়েছে" Toast দেখায় আর `CopyActionResult.success` ফেরত দেয়। `failedToCopy` / `somethingWentWrong` শাখাগুলো কার্যত অপ্রাপ্য।
  কোড: lib/features/duas/domain/usecases/dua/copy_dua_usecase.dart:17, lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:107-128, lib/core/base/base_use_case.dart:41 · প্যাটার্ন: State / Logic / Interaction (≈DR-024)
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে বিরল অবস্থায় (clipboard/format ব্যর্থ হলে)
  Suggested fix: Copy use case-এ `getRight` বা bool/Either ফেরত দিন, আর ফলাফল দেখে Toast দিন।

- [ ] [Share Failure Is Silent, No Error Message] - Path: Home -> Dua -> Details -> ⋮ Options -> Share
  `ShareDuaUseCase` ভেতরের সব error `ShareResultStatus.unavailable`-এ রূপান্তর করে, কখনো throw করে না। options sheet-এ `.catchError` (somethingWentWrong দেখানোর জন্য) তাই কখনো চলে না, আর `status != success` হলে চুপচাপ `return`। share sheet না খুললে ইউজার কোনো feedback পান না।
  কোড: lib/features/duas/domain/usecases/dua/share_dua_usecase.dart:31-34, lib/core/widgets/bottomsheets/options_bottom_sheet.dart:561-572 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে share ব্যর্থ হলে (নিচের iPad বাগের সাথে মিলে বেশি)
  Suggested fix: `unavailable` আর `dismissed` আলাদা করুন; `unavailable` হলে error Toast।

- [ ] [Share Does Not Open on iPad (Missing sharePositionOrigin)] - Path: (iPad) Home -> Dua -> Details -> ⋮ Options -> Share
  shared helper `shareText` `SharePlus.instance.share(ShareParams(text: text))` ডাকে কিন্তু `sharePositionOrigin` দেয় না। iPad-এ popover-এর origin না থাকলে share sheet খোলে না/ব্যর্থ হয়; উপরের বাগের কারণে ইউজার কিছুই দেখেন না। helper টা অ্যাপজুড়ে ব্যবহৃত, তাই অন্য Share-ও প্রভাবিত।
  কোড: lib/core/utility/navigation_helpers.dart:45-47 · প্যাটার্ন: State / Logic / Interaction (code-smell: share_plus sharePositionOrigin; টেস্টারের বাগ নয়)
  নিশ্চয়তা: কোডে নিশ্চিত (origin নেই) · ইউজার দেখবে শুধু iPad-এ, সবসময়
  Suggested fix: কলারের `RenderBox` থেকে `sharePositionOrigin` পাঠান।

### UI / লেখা / কনটেন্ট

- [ ] ["Copied" Toast Appears Only After Full-Screen Ad Is Closed] - Path: Home -> Dua -> Details -> ⋮ Options -> Copy
  `onCopied` কলব্যাকে `FullScreenCampaign.maybeShow(...)` await করা হয়, আর "কপি হয়েছে" Toast আসে তার পরে। ad দেখালে কপির নিশ্চয়তা ad বন্ধ না করা পর্যন্ত আসে না। Copy-র জন্যও placement `FullScreenAdPlacement.share` ব্যবহার হচ্ছে (analytics/frequency গুলিয়ে যেতে পারে)।
  কোড: lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:116-124 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে যখন campaign দেখানোর শর্ত মেলে

- [ ] [Shared/Copied Text Says "Android App" on iOS] - Path: Home -> Dua -> Details -> ⋮ Options -> Copy/Share -> paste
  কপি/শেয়ার করা টেক্সটের শেষে সবসময় `sourceDuaAndRuqyahAndroidApp` ("Source: Dua And Ruqyah Android App, IRD") যোগ হয়, iPhone/iPad থেকেও। সব ভাষার arb-এ "Android App" অনূদিতও নয়।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:116, lib/l10n/app_*.arb:1036 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে iOS-এ সবসময়

- [ ] [Copied Arabic Ignores User's Selected Arabic Script] - Path: Settings -> Arabic font (IndoPak) -> Dua Details -> Copy -> Only Arabic
  `_resolveArabicText` সবসময় আগে `uthmani`, তারপর `clean`, তারপর `indopak` নেয়; ইউজারের বেছে নেওয়া script দেখে না। স্ক্রিনে IndoPak দেখলেও কপি হবে Uthmani।
  কোড: lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:121-135 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে সম্ভবত (অ্যাপে script বাছাইয়ের setting আছে কিনা হাতে মিলিয়ে নিন) · ইউজার দেখবে non-Uthmani script বাছলে

- [ ] [Double "Copied" Feedback on Android 13+] - Path: (Android 13+) Dua Details -> ⋮ -> Copy
  Android 13+ নিজেই clipboard overlay দেখায়; অ্যাপ তবুও সবসময় নিজের Toast দেখায় (`shouldShowAppCopySuccessToast()` হার্ডকোড `true`, আর এই পথে তা দেখাও হয় না)। দুইটা feedback একসাথে।
  কোড: lib/core/utility/navigation_helpers.dart:23, lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:124 · প্যাটার্ন: তালিকার বাইরে
  নিশ্চয়তা: কোডে নিশ্চিত · ইউজার দেখবে Android 13+-এ সবসময় (ডিজাইন সিদ্ধান্ত হলে বাদ দিন)

### আগে থেকে জানা (খোলা বাগ), কোডে যা পেলাম
- **DR-024** (Share success Toast আগেভাগে): কোড দেখে fix হয়েছে মনে হয়; এখন `ShareResultStatus.success` হলেই Toast। হাতে যাচাই করে Notion-এ টিক দিন। (তবে iOS-এ কিছু target app `success` ফেরত দেয় শেয়ার না করেও, হাতে দেখুন।)
- **DR-025** (ভুল দোয়ার টেক্সট কপি): কোড দেখে fix হয়েছে মনে হয়; options sheet নিজের `duaEntity` সরাসরি পাঠায়, shared selected item নেই। লিস্টের মাঝের/শেষের card থেকে তিনটা scope-এ, দুই ভাষায় হাতে মিলিয়ে দেখুন।
- **DR-023** (Word by Word টেক্সট সিলেক্ট/কপি এলোমেলো): selectable text UI-এর বিষয়, এই কল-চেইন থেকে বোঝা যায়নি।

### কোড পড়ে যাচাই করা যায়নি, হাতে দেখুন
- Share sheet বাতিল (dismiss) করলে কোনো Toast আসা উচিত নয়; iOS ও Android দুটোতেই।
- grouped দোয়া (একাধিক অংশ) Copy/Share করলে সব অংশ একবারই আসে কিনা (group দুইবার resolve হয়: `getDuasForGroupedDua` আর formatter-এর `expand`; nested group থাকলে ডুপ্লিকেট সম্ভব)।
- "শুধু আরবি"/"শুধু অনুবাদ" scope-এও দোয়ার নাম আর রেফারেন্স যোগ হয়; এটা প্রত্যাশিত কিনা product টিমকে জিজ্ঞেস করুন।
- লুকানো/আলাদা: Share Screenshot পেজ এই পরিধির বাইরে রাখা হয়েছে।
