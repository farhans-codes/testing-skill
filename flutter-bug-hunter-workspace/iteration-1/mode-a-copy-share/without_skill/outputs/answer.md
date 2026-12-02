# দোয়ার Copy ও Share ফিচার — কোড রিভিউ

কোড শুধু পড়ে রিভিউ করা হয়েছে; অ্যাপ চালানো হয়নি এবং কোনো ফাইল বদলানো হয়নি। তাই নিচের সবগুলো কোড-পাঠ থেকে পাওয়া, ডিভাইসে যাচাই করা নয়। মোট ১০টি বাগ পেয়েছি: ৩টি গুরুতর, ৪টি মাঝারি, ৩টি ছোট।

## গুরুতর

### ১. কপি ব্যর্থ হলেও "কপি হয়েছে" দেখায়
- **কোথায়:** `lib/features/duas/domain/usecases/dua/copy_dua_usecase.dart:16-24`, `lib/core/base/base_use_case.dart:41-43`, `lib/features/duas/presentation/presenter/dua_interaction_presenter.dart:103-129`
- **কারণ:** `CopyDuaUseCase.execute` পুরো কাজটা `doVoid(...)`-এর ভেতরে করে। `doVoid` → `mapResultToEither` → `catchFutureAndReturn` সব exception গিলে ফেলে, আর ফেরত আসা `Either` ফেলে দেয়। তাই `execute` কখনো throw করে না।
- **ফল:** ফরম্যাটিং বা `Clipboard.setData` ব্যর্থ হলেও presenter `copiedToClipboard` টোস্ট দেখিয়ে `CopyActionResult.success` ফেরত দেয়। `catch (_)` ব্লক, `failedToCopy` মেসেজ এবং `CopyActionResult.failure` কার্যত কখনো চলে না। `options_bottom_sheet.dart:532`-এর failure শাখাও তাই অচল।
- **ফিক্স:** use case থেকে `Either` বা `bool` ফেরত দিন (অথবা `getRight` ব্যবহার করুন), আর presenter সেই ফল দেখে টোস্ট ঠিক করুক।

### ২. iPad-এ টেক্সট শেয়ার সম্ভবত নীরবে ব্যর্থ হয়
- **কোথায়:** `lib/core/utility/navigation_helpers.dart:40-54` (`shareText`), `lib/features/dua_info/presentation/presenters/share_screenshot_presenter.dart:173-184`
- **কারণ:** `ShareParams`-এ `sharePositionOrigin` দেওয়া হয়নি। অ্যাপ iPad সাপোর্ট করে (`TARGETED_DEVICE_FAMILY = "1,2"`), আর iPad-এ share_plus এই origin ছাড়া `PlatformException` দেয়। একই প্রজেক্টে `share_screen_shot_popup_dialog.dart:117` ও `calendar_capture.dart:89` origin পাঠায়, অর্থাৎ সমস্যাটা জানা, কিন্তু দোয়ার পথে বাদ পড়েছে।
- **ফল:** exception `catchFutureAndReturn`-এ চাপা পড়ে, `shareText` `unavailable` ফেরত দেয়, আর কলাররা শুধু `success` দেখে। iPad-এ শেয়ার বাটন চাপলে কিছুই হয় না, কোনো এরর মেসেজও আসে না। দোয়া, সার্চ, রুকইয়াহ, বই, দোয়া-ইনফো, ডেইলি দোয়া, ডেইলি রিভিউ — `shareText` ব্যবহারকারী সব জায়গা প্রভাবিত।
- **যাচাই দরকার:** iPad-এ চালিয়ে নিশ্চিত করুন; share_plus `^13.1.0`-এর আচরণ আমি ডিভাইসে দেখিনি।
- **ফিক্স:** `shareText`-এ একটি `Rect? sharePositionOrigin` প্যারামিটার যোগ করে কলার থেকে বাটনের rect পাঠান (popup dialog-এর `_shareOrigin()`-এর মতো)।

### ৩. "Share Screenshot" পেজে শেয়ার করার কোনো উপায় নেই
- **কোথায়:** `lib/features/dua_info/presentation/pages/share_screenshot_page.dart:130-221, 301-358`
- **কারণ:** পেজে শুধু "Edit Image" ও "Download Screenshot" বাটন আছে। `ShareScreenshotPresenter`-এর `shareScreenshot()`, `generateScreenshot()` ও `saveScreenshotToGallery()` কোথাও থেকে কল হয় না (grep-এ কোনো কলার নেই)।
- **ফল:** অপশন শিটের "Share Screenshot" বেছে নিলে ব্যবহারকারী ছবি শুধু গ্যালারিতে সেভ করতে পারে, শেয়ার শিট কখনো খোলে না। পেজ নিজে গ্যালারিতে সেভ করে বলে presenter-এর `duaImage` অ্যানালিটিক্স ইভেন্টও লগ হয় না।
- **ফিক্স:** পেজে একটি Share বাটন যোগ করে ক্যাপচার করা বাইট দিয়ে শেয়ার করুন, অথবা ফিচারের নাম "Download" করুন।

## মাঝারি

### ৪. "শুধু আরবি" / "শুধু অনুবাদ" কপিতে বাড়তি লেখা যায়, আর কনটেন্ট না থাকলেও সফল দেখায়
- **কোথায়:** `lib/features/duas/domain/usecases/dua/format_dua_for_sharing_usecase.dart:58-117`, `dua_interaction_presenter.dart:95-98, 142-153`
- **কারণ:** scope যা-ই হোক, দোয়ার নাম (৬১ লাইন), রেফারেন্স (১০০-১১২) ও সোর্স লাইন (১১৭) সবসময় যোগ হয়। আবার পিকার দেখানো হয় আরবি **অথবা** অনুবাদ থাকলেই, এবং চারটি অপশনই সবসময় দেখানো হয়।
- **ফল:** "শুধু আরবি" বাছলে ক্লিপবোর্ডে নাম + আরবি + রেফারেন্স + "উৎস: ..." যায়। যে দোয়ায় শুধু অনুবাদ আছে সেখানে "শুধু আরবি" বাছলে মূল লেখা ছাড়াই নাম, রেফারেন্স ও সোর্স কপি হয়ে "কপি হয়েছে" দেখায়।
- **আরও:** `_hasArabicOrTranslation` শুধু ট্যাপ করা দোয়াটা দেখে, গ্রুপের বাকি দোয়া দেখে না। গ্রুপের প্রথমটিতে আরবি/অনুবাদ না থাকলে পিকারই আসে না।
- **ফিক্স:** সীমিত scope-এ নাম/রেফারেন্স/সোর্স বাদ দিন (বা সিদ্ধান্তটা স্পষ্ট করুন), আর যে কনটেন্ট নেই তার অপশন লুকান।

### ৫. iOS-এ শেয়ার/কপি করা লেখায় "Android App" লেখা থাকে
- **কোথায়:** `format_dua_for_sharing_usecase.dart:117`; স্ট্রিং `lib/l10n/app_en.arb:1036`, `app_bn.arb:1036`
- **কারণ:** প্ল্যাটফর্ম না দেখে সবসময় `sourceDuaAndRuqyahAndroidApp` ("Source: Dua And Ruqyah Android App, IRD") বসানো হয়।
- **ফল:** iPhone/iPad থেকে কপি বা শেয়ার করা দোয়াতেও "Android App" লেখা যায়। `share_dua_info_usecase.dart:58-59` প্ল্যাটফর্ম-নিরপেক্ষ `sourceDuaAndRuqyahApp` ও সঠিক স্টোর লিংক ব্যবহার করে, তাই দুই জায়গার আচরণ আলাদা।
- **ফিক্স:** `sourceDuaAndRuqyahApp` ব্যবহার করুন, অথবা `Platform` দেখে স্ট্রিং বাছুন।

### ৬. শেয়ার ব্যর্থ হলে ব্যবহারকারী কোনো বার্তা পায় না
- **কোথায়:** `lib/features/duas/domain/usecases/dua/share_dua_usecase.dart:19-34`, `dua_interaction_presenter.dart:201-210`, `lib/core/widgets/bottomsheets/options_bottom_sheet.dart:560-572`
- **কারণ:** `ShareDuaUseCase.execute` ব্যর্থতাকে `ShareResultStatus.unavailable`-এ বদলে দেয় এবং কখনো throw করে না। কলাররা `success` ছাড়া বাকি সব অবস্থায় চুপ থাকে।
- **ফল:** ফরম্যাটিং বা শেয়ার ব্যর্থ হলে কিছুই দেখায় না। `options_bottom_sheet.dart:568`-এর `.catchError` (যেখানে `somethingWentWrong` দেখানোর কথা) কখনো চলে না।
- **ফিক্স:** ব্যর্থতা ও `dismissed` আলাদা করে ফেরত দিন, ব্যর্থ হলে এরর টোস্ট দেখান।

### ৭. কপির পর ফুল-স্ক্রিন ক্যাম্পেইন বন্ধ না হওয়া পর্যন্ত "কপি হয়েছে" টোস্ট আসে না
- **কোথায়:** `dua_interaction_presenter.dart:110-124`
- **কারণ:** `onCopied` কলব্যাকের ভেতরে `await FullScreenCampaign.maybeShow(...)` হয়, আর টোস্ট দেখানো হয় `execute` শেষ হওয়ার পরে।
- **ফল:** ক্যাম্পেইন দেখালে কপির কনফার্মেশন দেরিতে আসে (বা ক্যাম্পেইনের নিচে চাপা পড়ে)। ক্যাম্পেইনে exception হলে সেটাও ১ নম্বরের কারণে চাপা পড়ে। শেয়ারের পথে (২০৩-২০৯) ক্রম ঠিক আছে: আগে টোস্ট, পরে ক্যাম্পেইন।
- **ফিক্স:** আগে টোস্ট দেখিয়ে পরে ক্যাম্পেইন দেখান।

## ছোট

### ৮. স্ক্রিনশট ফ্লোতে হার্ডকোড করা ইংরেজি লেখা, আর বাতিল করলেও "shared successfully"
- **কোথায়:** `share_screenshot_presenter.dart:89, 140, 151, 182, 198, 207`; `share_screenshot_page.dart:96, 161, 205, 342, 347`; `share_screen_shot_button.dart:40`
- **কারণ:** এই স্ট্রিংগুলো l10n ব্যবহার করে না, তাই বাংলা বা অন্য ভাষায়ও ইংরেজি দেখায়। এছাড়া `shareScreenshot()` `result.status` না দেখেই "Screenshot shared successfully" সেট করে, অর্থাৎ শিট বাতিল করলেও সফল দেখাবে। শেষেরটা এখন অচল কোডে আছে (৩ নম্বর দেখুন), চালু করলে ধরা পড়বে।

### ৯. সার্চ থেকে কপি: পুরনো Android-এ কোনো কনফার্মেশন নেই, আর অ্যানালিটিক্স অসম্পূর্ণ
- **কোথায়:** `lib/features/search/presentation/presenters/search_presenter.dart:798-843`
- **কারণ:** `if (!Platform.isAndroid)` দিয়ে সব Android-এ টোস্ট বন্ধ, অথচ সিস্টেমের ক্লিপবোর্ড চিপ শুধু নতুন Android-এ (১৩ থেকে) আসে। দোয়া ডিটেইলসের কপি সব প্ল্যাটফর্মে টোস্ট দেখায়, তাই আচরণও অসঙ্গত।
- **ফল:** পুরনো Android-এ সার্চ থেকে কপি করলে কিছুই দেখায় না। দোয়া ছাড়া অন্য রেজাল্ট কপিতে `CollectionAnalytics.copy` লগ হয় না, আর `copyText` ব্যর্থ হলেও (exception চাপা পড়ে) দোয়ার ক্ষেত্রে ইভেন্ট লগ হয়।

### ১০. স্ক্রিনশট পেজে ছোট ত্রুটি
- **কোথায়:** `share_screenshot_page.dart:47-60, 319-327`
- **কারণ ও ফল:**
  - `boundary.toImage()` থেকে পাওয়া `ui.Image` dispose করা হয় না, তাই প্রতিবার ডাউনলোডে ৩x রেজোলিউশনের ছবির মেমরি আটকে থাকে। popup dialog-এ (`share_screen_shot_popup_dialog.dart:127`) dispose করা হয়।
  - `_calculateTotalTextLength` আরবি হিসেবে `uthmani ?? indopak ?? content` নেয় এবং `clean` বাদ দেয়। শুধু `clean` থাকা দোয়ায় দৈর্ঘ্য ভুল হিসাব হয়ে portrait/landscape ব্যাকগ্রাউন্ড ভুল বাছাই হতে পারে।

## যা ঠিক আছে
- খালি টেক্সটে `copyText` ও `shareText` আগেই ফিরে যায়।
- শেয়ার অ্যানালিটিক্স শুধু `success` হলে লগ হয় (`CollectionAnalytics.shareCompleted`)।
- শেয়ারের পর `finally`-তে সিস্টেম UI overlay ফিরিয়ে আনা হয়।
- popup dialog-এ ডাবল-ট্যাপ গার্ড (`_isSharing`) ও `mounted` চেক আছে।

## আগে কোনটা ধরবেন
১, ২ ও ৩ আগে ঠিক করুন; এগুলো ব্যবহারকারী সরাসরি টের পায়। ১ ও ৬-এর মূল কারণ একই (use case ব্যর্থতা গিলে ফেলে), তাই একসাথে ঠিক করা যায়।
