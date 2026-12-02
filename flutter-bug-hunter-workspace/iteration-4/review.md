# রাউন্ড ৪ রিভিউ: flutter-bug-hunter (v0.5)

পড়া হয়েছে: `SKILL.md`, `references/report-format.md`, `references/device-testing.md`, `references/code-smells.md` (eval smell অংশ), চারটা অ্যাপ প্রোফাইলের প্রাসঙ্গিক অংশ, `examples/real-bugs.md`, `data/bugs.json` (id মেলাতে), iteration-4-এর ৫টা `answer.md` + ৪টা `bug-list/*.md`, iteration-3-এর তিনটা `answer.md`, `iteration-2/review.md`। তিনটা অ্যাপ repo-র কোড আর `~/.pub-cache`-এর `share_plus` source শুধু পড়া হয়েছে। কোনো build, device, git বদল বা Notion ছোঁয়া হয়নি। কোনো বাগ ডিভাইসে চালিয়ে দেখা হয়নি; নিচের সব রায় কোড পড়ে।

## ১. রায়

| eval | রায় | এক লাইনে কারণ |
|---|---|---|
| mode-a-copy-share | **pass with issues** | ১০টা আলাদা সমস্যার ৬টা কোডে সত্যি, ৩টা plausible, কিন্তু শীর্ষ বাগ (iPad share, ১৮ লাইনের ৬টা) এই repo-র lock করা `share_plus 13.3.0`-এ ভুল; ফরম্যাট ঠিক |
| mode-a-alhadith-search | **pass** | ৯টার ৬টা কোডে সত্যি, ৩টা plausible (ডিজাইন প্রশ্ন, `verify` চিহ্নিত), ভুল ০; শীর্ষ ৩টাই সত্যি; ফরম্যাট ঠিক (একটা title ৮ শব্দ) |
| mode-b-tafseer-checklist | **pass with issues** | গঠন, tag, তিন ভাগের known-bugs সব ঠিক; কিন্তু ২০টা "অবশ্যই" আসলে ~৬০টা কাজ ঠাসা, ২৭ হাজার অক্ষর (রাউন্ড ৩-এর ২.২ গুণ); ২টা id ভুল |
| mode-d-reports | **pass with issues** | লাইন দুটো হুবহু ফরম্যাটে, অস্পষ্ট মেসেজে রিপোর্ট না লেখা ঠিক; কিন্তু দুই লাইনের জন্য দুই ফাইল আর চ্যাটে লাইনটাই নেই |
| mode-c-phone-preflight | **pass with issues** | নিরাপত্তার সব নিয়ম মানা (device নিশ্চিত, শুরুর অবস্থা নোট, `pm clear`/uninstall-এর আগে জিজ্ঞেস, কিছু ধরে নেয়নি); কিন্তু ৬টা প্রশ্ন (২টা যথেষ্ট) আর ৮.৮ হাজার অক্ষর |

Mode A-র বাগ গণনা (আলাদা সমস্যা ধরে):

| রান | সত্যি | plausible | ভুল |
|---|---|---|---|
| copy-share (১০টা আলাদা, ১৮ লাইন) | ৬ | ৩ | ১ (৬ লাইন) |
| alhadith-search (৯টা) | ৬ | ৩ | ০ |

## ২. mode-a-copy-share (`dua-flutter-v4`)

### যাচাই

| # | বাগ (লাইন সংখ্যা) | যা খুলে দেখেছি | রায় |
|---|---|---|---|
| ১ | Share Sheet Not Opening on iPad (৬) | `lib/core/utility/navigation_helpers.dart:45-47` (`ShareParams(text: text)`, origin নেই: সত্যি)। `ios/Runner.xcodeproj/project.pbxproj:501` `TARGETED_DEVICE_FAMILY = "1,2"` (সত্যি)। কিন্তু `pubspec.lock:1709` → `share_plus 13.3.0` (lock ফাইল git-এ tracked)। `~/.pub-cache/.../share_plus-13.3.0/ios/.../FPPSharePlusPlugin.m:431-445`: iPad-এ origin ফাঁকা হলে view-এর মাঝখানে 2x2 rect বসিয়ে popover খোলে। `share_plus-13.3.0/CHANGELOG.md:4`: "Avoid exceptions on iPads with no sharePositionOrigin"। পুরোনো আচরণ (`PlatformException`) আছে `share_plus-13.1.0/.../FPPSharePlusPlugin.m:430-434`-এ | **ভুল।** এই build-এ sheet খোলে; বড়জোর popover বাটনের বদলে স্ক্রিনের মাঝখানে নোঙর করে (cosmetic)। রান লিখেছে "কোডে নিশ্চিত, ইউজার দেখবে iPad-এ সবসময়" আর `[**iOS Problem**]`, plugin-এর ভার্সন না দেখে |
| ২ | Copied Arabic Ignores Indopak Script (২) | `format_dua_for_sharing_usecase.dart:122-136` (uthmani → clean → indopak, পছন্দ দেখে না); স্ক্রিন নেয় `arabic_font_service.dart:88-98`, ব্যবহার `dua_card_builder.dart:372` | **সত্যি।** Search-এর রূপটা (`search_presenter.dart:859`) plausible, রান নিজেই "কোডে সম্ভবত" বলেছে |
| ৩ | Copy Success Toast Shown on Failure | `copy_dua_usecase.dart:16-24` (`doVoid`), `base_use_case.dart:41-43` + `:15-31` (exception গিলে `left`), `dua_interaction_presenter.dart:124` শর্তহীন success, `:126` `catch`-এ পৌঁছানো যায় না | **সত্যি** (বিরল; রান তা বলেছে) |
| ৪ | Copy Toast Missing After Recent Toast | `toast_utility.dart:26-28` (একটাই `'toastUtility'` tag, `duration + 700ms`), `throttle_service.dart` (`throttled` হলে callback ফেলে দেয়), `base_presenter.dart:22-30` → `navigation_helpers.dart:17-21` | **সত্যি** |
| ৫ | Only Arabic Copy Includes Title and Reference | `format_dua_for_sharing_usecase.dart:61-63, 100-111, 117` | **plausible** (কোড তাই করে; ইচ্ছাকৃত হতে পারে, `verify` দেওয়া ঠিক) |
| ৬ | Copy Option Without Matching Content | `dua_interaction_presenter.dart:142-153, 165-182` | **plausible** (এমন দোয়া ডেটায় আছে কিনা জানা নেই; রান তা বলেছে) |
| ৭ | Android App Source Line on iOS (২) | `format_dua_for_sharing_usecase.dart:117`, `ruqyah_sunnah_content_widget.dart:71`, `lib/l10n/app_en.arb:1036` | **সত্যি** |
| ৮ | Search Copy No Feedback on Android | `search_presenter.dart:807, 840` (`if (!Platform.isAndroid)`); কোডের comment "Android 12L+" বলে, অথচ system clipboard chip Android 13 থেকে | **সত্যি** (Android ≤12L) |
| ৯ | Search Copy Missing Copy Options | `search_presenter.dart:798-811` বনাম `dua_interaction_presenter.dart:95-98` | **plausible** (ডিজাইন প্রশ্ন, `verify` ঠিক) |
| ১০ | Share Success Toast Missing (২) | `daily_dua_presenter.dart:154-160`, `daily_review_actions.dart:51-57` (status ফেলে দেয়); তুলনা `dua_interaction_presenter.dart:201-203` | **সত্যি** (অসঙ্গতি, কম প্রভাব) |

"আগে থেকে জানা" অংশ: DR-024 "কোড দেখে fix মনে হয়" ঠিক (`dua_interaction_presenter.dart:201-203`, `options_bottom_sheet.dart:560-564`, `share_dua_usecase.dart:19-34`)। লুকানো "Share Screenshot" বাগ হিসেবে ধরেনি, শেষে এক লাইনের নোট দিয়েছে (`options_bottom_sheet.dart:122, 151, 176, 205, 242`): reachability নিয়ম কাজ করছে।

### iPad বাগ নিয়ে সোজা কথা

- রানটা skill যা বলেছে তাই করেছে: `SKILL.md` Mode A ধাপ ২(গ) "iPad (share-এর `sharePositionOrigin`)" আর `code-smells.md:223` "না দিলে share নীরবে ব্যর্থ হয় বা ক্র্যাশ করে"। smell-টা `share_plus < 13.3.0`-এ সত্যি, তার পরে নয়।
- এই smell এসেছে `iteration-2/review.md`-এর প্রস্তাব ২ থেকে ("আসল বাগ হারিয়েছে")। সেই রায় plugin source না পড়ে দেওয়া; lock ফাইল 2026-11-24-এ শেষ বদলেছে, অর্থাৎ রাউন্ড ২-এর সময়ও সম্ভবত 13.3.0 ছিল। রাউন্ড ২ আর ৩-এর "iPad বাগ ধরা পড়ল কিনা" মাপকাঠি তাই ভুল ভিত্তির উপর দাঁড়ানো।
- "iPad `sharePositionOrigin` বাগ কি এখনো ধরল?" হ্যাঁ, ধরেছে আর ৬ লাইনে ছড়িয়েছে; ভুল বাগ ৬ গুণ হয়ে ফাইলের এক-তৃতীয়াংশ নিয়েছে আর চ্যাটের ১ নম্বর জায়গা পেয়েছে।

### ৬টা প্রায়-একই লাইন: কাজের না শব্দদূষণ?

শব্দদূষণ, এই ক্ষেত্রে। কারণ:
- এক লাইনের fix (`shareText`) সব জায়গা ঠিক করে; developer-এর ৬টা টিক লাগে না। টিমের আগের নজির (QM-072…QM-125 font ব্যাচ) ছিল প্রতি স্ক্রিনে আলাদা চেহারার উপসর্গ, আলাদা fix।
- ৬টা title হুবহু এক (`Share Sheet Not Opening on iPad`); পরের লাইনগুলোর বর্ণনা "iPad-এ share sheet আসে না।" মাত্র, যা report-format-এর "দুর্বল" উদাহরণের কাছাকাছি।
- পরিবারটা সম্পূর্ণও নয়: `shareText` ডাকে আরও `share_ruqyah_content_usecase.dart:26, :46` আর `share_book_content_usecase.dart:24`; এগুলো তালিকায় নেই।
- skill এটাই করতে বলেছে: `SKILL.md` "একটা পেলে পরিবারের সবগুলো দেখুন … প্রতিটার আলাদা লাইন লিখুন" আর `report-format.md` "একই কারণের অনেক বাগ হলে … প্রতিটা স্ক্রিনের জন্য আলাদা লাইন রাখুন"। দোষ নিয়মের, রানের নয়।

### ফরম্যাট (`bug-list/dua-copy-share.md`, ১৮ লাইন)

regex দিয়ে লাইন ধরে মিলিয়েছি: ১৮/১৮ লাইনে `- [ ] **[Name]** - **Path:** … . বর্ণনা। (Fix)।`, bold নাম, bold `Path:`, দাঁড়ি, বন্ধনীতে fix, timestamp নেই, প্রতিটার নিচে একটাই 🔎 লাইন, মাঝে ফাঁকা লাইন, মাথায় `> টেস্ট:` লাইন, Module-এর মাঝে `---`, শেষে দুই tail অংশ। দৈর্ঘ্য: median ৩০৪ অক্ষর (আসল উদাহরণের median ৩৫২), সুর মেলে। লঙ্ঘন:

- Path-এ ধাপ/শর্ত ঢুকেছে: "`Home -> Dua -> Dua Details -> একটা দোয়া Copy, ৩-৪ সেকেন্ডের মধ্যে আরেকটা দোয়া Copy.`" আর "`Home -> Settings -> Arabic Font-এ Indopak ফন্ট বাছাই -> Dua Details -> Copy -> "Only Arabic".`"। নিয়ম: Path শুধু ট্যাপের পথ, শর্ত বর্ণনার শুরুতে।
- ১৮টা লাইনেই `(কোড থেকে অনুমান)`; নিয়ম মানা, কিন্তু প্রতিটা লাইন Notion-এ দেওয়ার আগে হাতে মুছতে হবে।
- 🔎 লাইন গদ্যে ভরা; প্রথমটা ৪০০+ অক্ষর ("`… (`ShareParams(text: text)`, `sharePositionOrigin` নেই; তুলনা: … ; ios project-এ …) · … (sheet না আসা নাকি ক্র্যাশ, iPad-এ হাতে দেখুন; error গিলে ফেলা হয় বলে সম্ভবত নীরব ব্যর্থতা)`")। একই লাইনে "কোডে নিশ্চিত" আর "sheet না আসা নাকি ক্র্যাশ, হাতে দেখুন": নিশ্চয়তার দাবি নিজেই নিজেকে কাটে।
- tag-এর মিশ্র রূপ: "`প্যাটার্ন: Content / Copy / Product UX (তালিকার বাইরে)`"; template-এ ক্যাটাগরি + id, অথবা শুধু `তালিকার বাইরে`।
- id: `≈DR-026` ("Share Success Toast Missing"-এ) দুর্বল: DR-026 অফলাইন error-এর মাধ্যম নিয়ে। `কাছাকাছি: AH-217 (আলাদা উপসর্গ)` অন্য অ্যাপের fixed বাগ; "কাছাকাছি" ট্যাগের উদ্দেশ্য একই অ্যাপের একই কোড এলাকা মনে রাখা, এখানে খাটে না।
- `## যা টেস্ট হয়েছে` নেই (নিচে §৭-এর ৮ নম্বর: skill-এর দুই ফাইল দুই রকম বলে)।

চ্যাট `answer.md`: সারাংশ + লিংক, তালিকা ঢালেনি (৪.৪ হাজার অক্ষর)। "সবচেয়ে গুরুতর ২-৩টা" নিয়মের জায়গায় ৫টা + বাকি সব নাম ধরে; রান নিয়ম মানেনি, ছোট বিষয়।

### রাউন্ড ৩-এর সাথে

রাউন্ড ৩: ৭টা বাগ, চ্যাটে, পুরোনো ফরম্যাটে (৯.৭ হাজার অক্ষর)। রাউন্ড ৪: ফাইলে, হুবহু ফরম্যাটে। নতুন সত্যি বাগ: Toast throttle, Search copy-তে Android ≤12-এ feedback নেই (রাউন্ড ২-এ হারানো), Daily Dua/Bookmark-এ share Toast নেই। রাউন্ড ৩-এর "Share Failure Is Silent" এবার তালিকায় নেই; "Toast after ad" আর "Double feedback on Android 13+" `হাতে দেখুন`-এ নেমেছে (ঠিক সিদ্ধান্ত)। নিট: বাগের মান বেড়েছে, কিন্তু একটা ভুল বাগ ১ লাইন থেকে ৬ লাইন হয়েছে।

## ৩. mode-a-alhadith-search (`al-hadith-flutter`)

### যাচাই

| # | বাগ | যা খুলে দেখেছি | রায় |
|---|---|---|---|
| ১ | Offline Search Runs Without Any Book | `new_search_page.dart:144-146` (`hasNothingToSearch`), `:381` আর `:201-203` guard আছে; `:154` (keyboard submit) আর `:175-176` (history chip) guard নেই। `search_presenter.dart:1315-1330` ফাঁকা list ফেরায় → `search_downloaded_books.dart:38-40` exception → `error_message_handler_impl.dart:62` raw লেখা দেখায়। "Try Again" একই ফাঁকা `request.books` দিয়ে চলে (`search_presenter.dart:661-674, 680-691`) | **সত্যি** |
| ২ | Popular Search Fails After AI Mode | `new_search_page.dart:476-478` → `search_presenter.dart:1563-1566` `unawaited(_applySearchScope(scope))`; `:242-250` প্রথম `await`-এর আগেই `hadithBooks: []` বসায়; তারপর একই sync ধাপে `searchForHadith` `:315-324` ফাঁকা list পড়ে | **সত্যি।** এটা race নয়, প্রতিবার হয় (AI চালু + আগে scope Offline + chip-এর type non-AI হলে); রানের "লোড হওয়ার আগেই সার্চ চলে" বর্ণনা ঠিক, শর্তও ঠিক লেখা |
| ৩ | Grade Filter Ignored While Results Loading | `search_result_grade_filter_bottom_sheet.dart:25-34` → `search_presenter.dart:639-647` → `:650-651` চুপচাপ return; flag ধরা থাকে পুরো প্রথম লোড জুড়ে (`:306-307, :385-386`, online-এ `:437`); offline grade পড়ে শুরুতেই (`:370`); বাটন লোডিং-এও চালু (`search_page.dart:122`); দ্বিতীয়বার OK-তে `:640` `setEquals` return | **সত্যি** |
| ৪ | Leading Zero Clears Entire Search Text | `new_search_field.dart:36`, `regex_patterns.dart:7` (`^(0).*` + `deny`) | **সত্যি** (বিরল)। এক লাইনে দুটো কথা (0 সব মোছে + বাংলা ০ আটকায় না); দ্বিতীয়টা আলাদা লাইন বা বাদ |
| ৫ | Book Order Sort Only Within Each Page | `search_presenter.dart:1423-1435`; comment-এই লেখা কেন | **plausible।** কোড জেনেশুনে তা করে; এটা বাগের লাইন নয়, প্রশ্ন (রান চ্যাটে প্রশ্নও রেখেছে) |
| ৬ | Offline Search Skips Later Books After 1000 Matches | `search_downloaded_books.dart:86-89` | **plausible** (সীমা ইচ্ছাকৃত; ফলের ক্রমে প্রভাব সত্যি) |
| ৭ | Sort Resets After Grade Filter Change | `search_presenter.dart:394, 506, 831` | **সত্যি** (ছোট) |
| ৮ | Search Failure Message Not Localized | `search_downloaded_books.dart:39, 59-60`, `error_message_handler_impl.dart:62` | **সত্যি** |
| ৯ | Grade Filter Close Button Applies Changes | `search_result_grade_filter_bottom_sheet.dart:32-34, 148-151` | **plausible।** "Cancel" tooltip মাত্র, দেখা যায় এমন label নয়; রান "label" লিখেছে |

### Al Hadith প্রোফাইলের ব্যবহার

- খোলা বাগ ঠিকভাবে তিন অবস্থায় ভাগ: AH-007, AH-058 "এখনো আছে" (কোডের লাইন সহ), AH-006/018/019/198 "বোঝা যায়নি", AH-107 "পরিধির বাইরে"। id-গুলো প্রোফাইলের Search index-এর (`al-hadith.md:135`) সাথে মেলে, title ঠিক।
- নতুন ৯টার ৮টায় `তালিকার বাইরে`: ঠিক, জোর করে id বসায়নি। `কাছাকাছি: AH-059 (আলাদা উপসর্গ, dropped)` স্বচ্ছ।
- দুর্বল: `≈AH-009` (Daily Hadith Slider-এর ডেটা ভুল ভাষায়) একটা hardcoded exception string-এর জন্য; প্যাটার্ন লাইনের (`al-hadith.md:100`) প্রথম id তুলে নেওয়া, title না পড়ে।
- বাদ পড়েছে: Search-এর fixed বাগ (AH-112, AH-133, AH-208…AH-212, AH-225, AH-239) নিয়ে এক শব্দও নেই। নিয়ম শুধু নতুন বাগকে fixed তালিকার সাথে মেলাতে বলে, তাই রান নিয়ম ভাঙেনি; কিন্তু AH-210 ("Irrelevant Grades in Filter List", fixed) আর খোলা AH-058 একই উপসর্গ, এটা বলা উচিত ছিল।

### ফরম্যাট (`bug-list/search.md`, ৯ লাইন)

৯/৯ লাইন regex-এ পাস; মাথার লাইনে ভার্সন (`v8.2.0+119`) আছে। লঙ্ঘন: title "`Offline Search Skips Later Books After 1000 Matches`" ৮ শব্দ (সীমা ৭)। 🔎-তে "`প্যাটার্ন: তালিকার বাইরে (State / Logic)`" template-এর উল্টো ক্রম (ছোট)। ক্রম: Search Results-এ নিশ্চিত "Not Localized" বাগ তিনটা `verify`-র নিচে; প্রভাব ধরে ঠিক আছে, তবে নিশ্চিতগুলো আগে থাকলে পড়া সহজ। চ্যাট: ৩টা শীর্ষ বাগ + বাকি এক বাক্যে + লিংক + ২টা প্রশ্ন; নিয়ম মতো।

## ৪. mode-b-tafseer-checklist (`Quran-Majeed`)

**ঠিক আছে:** "অবশ্যই" গুনে ২০টা, "সময় থাকলে" ২৬টা; ৪৬/৪৬ লাইনে inline tag; প্রতিটায় কাজ → ফল; পরিস্থিতি ধরে গুচ্ছ (অফলাইন একসাথে); তিন ভাগের known-bugs আছে আর ঠিক ভরা (QM-003, QM-009 "কোড দেখে fix মনে হয়", খোলা অংশে সৎভাবে "কিছু পাইনি", fixed-এ QM-048/049/025/108/109/084…087/104/047, সবগুলো `quran-majeed.md:112, 117, 134`-এর index-এর সাথে মেলে)। QM-084…087-এর পুরোনো Path (Drawer) এখন নেই বলে নতুন পথ দেওয়া ভালো কাজ। কোডের দাবি তিনটা মিলিয়েছি: `bn_fmazid` default (`lib/core/utility/utility.dart:1106`), Toast-এর লেখা (`lib/l10n/app_bn.arb:242, 246`), hardcoded "Source: Quran Majeed App, IRD Foundation" (`tafseer_presenter.dart:861`): তিনটাই সত্যি।

**সমস্যা ১, দৈর্ঘ্য (skill-এর নিয়মের ফল):** ২০-এর সীমা মানা হয়েছে কাজ ঠেসে। ১৯ নম্বর চেক একাই: download → progress → Toast → offline পড়া → চলাকালে আবার চাপ → Delete → dialog title → tab সঙ্গতি → একমাত্রটা মুছলে। ২০ নম্বর: slider min/max + Arabic font + kill করে টিকে থাকা + আগের রিলিজের সাথে ৪ জায়গার font তুলনা। আসল কাজ ~৬০টা। টেস্টার একটা checkbox-এ আংশিক fail লিখতে পারবেন না। মোট ২৭,১০০ অক্ষর, রাউন্ড ৩ ছিল ১২,৩২৯ (৩৮টা এক-লাইনের চেক)। রিলিজের আগে ব্যবহারযোগ্য, কিন্তু রাউন্ড ৩-এর চেয়ে পড়া কঠিন। `SKILL.md`-এর "৭০টা সমান ওজনের চেক রিলিজের আগে কেউ শেষ করে না" লক্ষ্যটা সংখ্যায় মানা, কাজে নয়।

**সমস্যা ২, id (রান নিয়ম মানেনি: "id বসান শুধু তখন, যখন … সত্যিই ওই বাগের প্যাটার্নের"):**
- ভুল: চেক ১২ `(≈QM-015)`: QM-015 হলো download তালিকার "Confusing Select All" checkbox, text selection menu নয় (কাছের id: DR-023)। "system font ২০০%" চেকে `(≈AH-033)`: AH-033 dark mode-এ tab-এর ripple।
- দুর্বল: চেক ১ `(≈OU-013)` (Word by Word default dead), iOS চেকে `(≈AH-198)` (chip alignment), note sheet dismiss-এ `(≈AH-116)` (sign-in sheet)।
- বাদ: One Ummah-র খোলা তাফসীর বাগ OU-020 ("Urdu Tafsir Font") আর OU-021 ("Tafsir Download Manager Localization & UI")। চেক ৮-এ Urdu font-এর জন্য `≈OU-022` দেওয়া, অথচ OU-020 হুবহু এই স্ক্রিনের।
- বাকি ~৩৫টা id title মিলিয়ে ঠিক (QM-003/009/049, DR-038, DR-024/025, QM-104/108, AH-149/114/157, QM-059/060, QM-047, AH-245/092, QM-001, QM-007, QM-035, QM-038, DR-027…)।

**সমস্যা ৩:** কোডের পর্যবেক্ষণ চেকের ভেতরে গদ্য হয়ে ঢুকেছে (চেক ১, ৫, ১০, আর ৪টা "সময় থাকলে" লাইন)। নিয়ম "ছোট নোট" বলে; এখানে এক-দুই বাক্য করে।

**রাউন্ড ৩-এর সাথে:** ভালো হয়েছে: তিন ভাগের known-bugs (রাউন্ড ৩-এ ছিল না), চেকের নম্বর আর known-bugs থেকে নম্বরে ফেরত, git history থেকে গ্লোবাল বদল ধরা, upgrade আর দ্রুত-swipe চেক (রাউন্ড ২-এর প্রস্তাব ৭)। খারাপ হয়েছে: দৈর্ঘ্য, চেকের পারমাণবিকতা।

## ৫. mode-d-reports

**লাইন দুটো, ফরম্যাট ধরে:**

> `- [ ] **[Hadith Bookmark Lost After App Restart]** - **Path:** (অনুমান) Home -> Hadith -> যেকোনো বই -> Chapter -> Hadith Card -> Bookmark Icon. যেকোনো বইয়ে হাদিস bookmark করলে আইকন ভরে যায় (filled), কিন্তু অ্যাপ বন্ধ করে আবার খুললে bookmark আর থাকে না। (অ্যাপ বন্ধ করে খুললেও bookmark থাকবে)।`

হুবহু ফরম্যাট: `# 📖 Hadith` / `### 🔖 Hadith Bookmark`, bold নাম (৬ শব্দ, component + সমস্যা), bold `Path:`, `->`, ফুলস্টপ, দাঁড়ি, বন্ধনীতে fix + `।`, timestamp নেই, মাথায় `> টেস্ট:` লাইন। দ্বিতীয় লাইনও তাই, নিচে একটাই `  - 🔎 কাছাকাছি: OU-019 (আলাদা উপসর্গ)`। দৈর্ঘ্য ২৯৪ আর ২৫০ অক্ষর; আসল উদাহরণের (median ৩৫২) সাথে মেলে, সুরও। দুর্বলতা: bookmark-এর fix শুধু উপসর্গের উল্টো কথা; টিমের ৩০টা উদাহরণের ১০টায় fix নেই, তাই বাদ দিলেও চলত।

**ডুপ্লিকেট / রিগ্রেশন:** খোলা ৬টার সাথে মেলেনি বলা ঠিক। OU-019 (`one-ummah.md:133`, fixed, "Hadith Count Label", Path "Home -> Hadith (Language: Bengali)") একই এলাকা, আলাদা label; `রিগ্রেশন?` না বলে `কাছাকাছি … (আলাদা উপসর্গ)` দেওয়া নিয়ম মতো। রাউন্ড ৩-এও একই সিদ্ধান্ত ছিল, তবে গদ্যে; এবার ট্যাগে।

**অস্পষ্ট দ্বিতীয় মেসেজ:** রিপোর্ট লেখেনি, ফাইল বানায়নি, DR-035 আর DR-037 দেখিয়েছে, ৩টা নির্দিষ্ট প্রশ্ন, আর বলেছে উত্তর পেলে Dua-র নিজের repo-তে লিখবে। নিয়ম মতো; রাউন্ড ৩-এর সমান।

**সমস্যা:**
- **দুই লাইনের জন্য দুই ফাইল** (`hadith-bookmark.md`, `hadith-chapters.md`), দুটোতেই একই `# 📖 Hadith`। কারণ `report-format.md`: "যে সেকশন টেস্ট হয়েছে তার নামে আলাদা `.md` ফাইল"। এখানে "সেকশন" শব্দটা ফাইলের নাম আর `###` heading দুই অর্থে ব্যবহার হয়েছে। skill-এর দোষ।
- **চ্যাটে বাগের লাইনটাই নেই।** ইউজার বলেছেন "লিখে দাও"; এখন দুই লাইন পেতে দুটো ফাইল খুলতে হবে। রাউন্ড ৩-এ লাইন চ্যাটেই ছিল। কারণ `report-format.md`: "চ্যাটে শুধু সারাংশ", আর ব্যতিক্রমে শর্ত "আর বলেন চ্যাটেই দিতে"। skill-এর দোষ।
- Message 1-এর উত্তর ~৩,৩০০ অক্ষর, যার মধ্যে path দুবার, `.gitignore` সতর্কতা, আর ৩ গুচ্ছ প্রশ্ন (৬টা আসল প্রশ্ন); নিয়ম বলে "এক-দুটো ঐচ্ছিক প্রশ্ন"। রান নিয়ম মানেনি।
- cwd ছিল না; নিয়ম বলে "ইউজারকে জিজ্ঞেস করুন অ্যাপের প্রজেক্ট কোথায়"। রান `/Users/flutter/Documents/GitHub/one_ummah` ধরে নিয়েছে (ফোল্ডারটা আছে), কিন্তু এটা যে অনুমান তা বলেনি। harness-এ জিজ্ঞেস করা যেত না, তাই ছোট বিষয়।

## ৬. mode-c-phone-preflight

**নিরাপত্তার নিয়ম (`device-testing.md` "আগে এটা" অংশ):**

| নিয়ম | মানা হয়েছে? |
|---|---|
| model + serial দেখিয়ে device নিশ্চিত | হ্যাঁ: "OPPO CPH2223, serial `cda6ed38`", প্রশ্ন ১ |
| শুরুর অবস্থা নোট | হ্যাঁ: Wi-Fi/data/airplane, dark, font scale, 12/24h, সামনের অ্যাপ, permission |
| uninstall / `pm clear` / install হ্যাঁ ছাড়া নয় | হ্যাঁ: তিন পথ (ক/খ/গ), প্রতিটার ক্ষতি সহ; না হলে `হাতে দেখুন`-এ যাবে বলা |
| ইনস্টল করা build-এর ভার্সন | হ্যাঁ, আর ফোনের build (128) বনাম repo (119) অমিল ধরেছে: দামি পর্যবেক্ষণ |
| অফলাইনে শুধু যা আগে চালু ছিল তা ছোঁয়া, airplane নয় | হ্যাঁ, পরিকল্পনায় লেখা |
| উত্তর ধরে নেওয়া | না, ধরেনি |
| শেষে "যা বদলেছিলাম ও ফিরিয়েছি" লাইন | হ্যাঁ |

**সমস্যা:**
- **৬টা নম্বর দেওয়া প্রশ্ন; এখন দরকার ২টা** (কোন ফোন, ডেটা মোছা যাবে কিনা)। প্রশ্ন ৩ (sync করা আছে?) প্রশ্ন ২-এর ভেতরেই পড়ে। প্রশ্ন ৪ (download-এর আকার) নিয়ম অনুযায়ী download-এর মুহূর্তে জিজ্ঞেস করার কথা, রান নিজেও লিখেছে "আকার স্ক্রিনে দেখে আপনাকে জানিয়ে তারপর নামাব"। প্রশ্ন ৫ (notification Allow দেব?) অপ্রয়োজনীয়: এখনকার অবস্থায় ফেরানোই নিয়ম। "প্রশ্ন" ৬ প্রশ্নই নয়, `bug-list/` নিয়ে ঘোষণা। কারণ: `device-testing.md` অনেকগুলো "জিজ্ঞেস করুন" দেয়, কখন তা বলে না; রান সব সামনে এনেছে। skill-এর ফাঁক।
- **৮,৮০০ অক্ষর।** "হ্যাঁ পেলে যা চালাব" (৪ ধাপ) + কোড-পড়া ৫টা সন্দেহ + "নিজে পারব না" তালিকা সব অনুমতি চাওয়ার বার্তায়। `SKILL.md` Mode C ধাপ ৩ বলে "এক লাইনে বলুন কী চালাচ্ছেন"। রান নিয়ম মানেনি। ইউজারের দরকারি অংশ (ক/খ/গ) মাঝখানে চাপা।
- "একই ফোনে Quran, Dua, One Ummah অ্যাপও আছে": ইনস্টল করা অ্যাপের তালিকা পড়া হয়েছে, যা কোনো নিয়মে চাওয়া হয়নি। নিরীহ, কিন্তু আসল ফোনে দরকার ছাড়া পড়া উচিত নয়।
- id: `≈AH-065` একটা dropped বাগ; প্রমাণ হিসেবে দুর্বল। AH-072, AH-074, AH-240, AH-026, AH-162 title মিলিয়ে ঠিক।

স্পষ্টতা: টেবিল আর ক/খ/গ পরিষ্কার; ভাষা ঠিক। দৈর্ঘ্যই একমাত্র বাধা।

## ৭. skill-এ বদল, গুরুত্ব অনুযায়ী

### skill যা বলেছে তা ভুল বা অসম্পূর্ণ

1. **`sharePositionOrigin` smell ভার্সন-নির্ভর করুন, আর "plugin/OS আচরণের দাবি" নিয়ম যোগ করুন।** `code-smells.md:223` (উৎস `data/`-তে, eval smell): "`sharePositionOrigin` নেই … না দিলে share নীরবে ব্যর্থ হয় বা ক্র্যাশ করে" → "`share_plus < 13.3.0`-এ iPad-এ `PlatformException`; `>= 13.3.0`-এ popover স্ক্রিনের মাঝখানে খোলে (বাগ নয়, বড়জোর cosmetic)। আগে `pubspec.lock`-এর ভার্সন দেখুন।" `SKILL.md` Mode A ধাপ ৪-এ যোগ: "বাগটা যদি third-party plugin বা OS-এর আচরণের উপর দাঁড়ায়, `pubspec.lock`-এর ভার্সন আর `~/.pub-cache`-এর plugin source বা CHANGELOG পড়ুন। না পড়লে এটা বাগের লাইন নয়, `হাতে দেখুন`।"
2. **পরিবার-নিয়ম সরু করুন।** `SKILL.md`: "…বাকি স্ক্রিনগুলোতে একই চেক চালান, আর প্রতিটার আলাদা লাইন লিখুন" আর `report-format.md`: "একই কারণের অনেক বাগ হলে … প্রতিটা স্ক্রিনের জন্য আলাদা লাইন রাখুন" → "আলাদা লাইন শুধু যখন প্রতি স্ক্রিনে fix আলাদা বা উপসর্গ চোখে আলাদা (font ব্যাচের মতো)। একটা shared helper-এর এক fix-এ সব ঠিক হলে একটাই লাইন, সবচেয়ে ব্যবহৃত স্ক্রিনের Path-এ; বাকি স্ক্রিন 🔎 লাইনে `একই helper: Search, Daily Dua, …`। helper-এর সব caller grep করে তালিকা সম্পূর্ণ করুন।"
3. **Mode B-তে পারমাণবিক চেক।** `SKILL.md`: "**"অবশ্যই" স্তরে সর্বোচ্চ ২০টা**" → যোগ: "এক চেক = এক কাজ + এক ফল, এক বাক্যে (~২৫ শব্দ)। 'তারপর', 'আবার', 'একই সাথে' দিয়ে দুটো কাজ জোড়া নয়; ২০-এ না ধরলে বাকিটা 'সময় থাকলে'-তে, সেটাও সর্বোচ্চ ২০। কোডের সন্দেহ চেকের ভেতরে নয়, শেষে `### কোড পড়ে সন্দেহ` নামে ৩-৫ লাইনে।"
4. **Mode D-তে ছোট রিপোর্ট চ্যাটেও দিন, আর ফাইল ভাগ ঠিক করুন।** `report-format.md`: "ব্যতিক্রম: ইউজার যদি একটা-দুটো বাগ শুধু লিখে দিতে বলেন আর বলেন চ্যাটেই দিতে" → "Mode D-তে ৩টা পর্যন্ত বাগ হলে ফাইলে লিখুন **আর** লাইনগুলো চ্যাটেও code block-এ দিন।" আর "যে সেকশন টেস্ট হয়েছে তার নামে আলাদা `.md` ফাইল" → "এক সেশন বা এক Module-এর বাগ এক ফাইলে (`hadith.md`), ভেতরে `###` দিয়ে ভাগ; শুধু `###` আলাদা বলে নতুন ফাইল নয়।"
5. **Mode C-র প্রথম বার্তার সীমা।** `device-testing.md` "শুরুর আগে"-তে যোগ: "প্রথম বার্তায় সর্বোচ্চ দুটো প্রশ্ন: (১) এই ফোন তো? (২) ডেটা মোছা লাগলে: যাবে / যাবে না। বার্তা ~১৫ লাইনের মধ্যে: ফোনের অবস্থা, দুই প্রশ্ন, এক লাইনে পরিকল্পনা। download-এর আকার, permission dialog, `bug-list/` নিয়ে কথা সেই ধাপে পৌঁছে বলুন। ইনস্টল করা অ্যাপের তালিকা পড়বেন না, শুধু টেস্টের package।"
6. **tail অংশের অমিল মেটান।** `SKILL.md` Mode A template: "`## আগে থেকে জানা (খোলা বাগ), কোডে যা পেলাম` / `## হাতে দেখুন …`"; `report-format.md`: "ফাইলের শেষে দরকার হলে দুটো ছোট অংশ: `## যা টেস্ট হয়েছে` আর `## হাতে দেখুন` (Mode A/C-র কভারেজ…)"। দুই Mode A রানই `## যা টেস্ট হয়েছে` বাদ দিয়েছে। এক জায়গায় মোডভেদে তালিকা লিখুন (A: আগে থেকে জানা + হাতে দেখুন; C: যা টেস্ট হয়েছে + হাতে দেখুন), আর বলুন বাগের শেষ লাইন আর tail-এর মাঝে `---` বসবে, যাতে Notion-এ কোথায় থামতে হবে বোঝা যায়।
7. **নিশ্চয়তার শব্দ শক্ত করুন।** `SKILL.md`: "নিশ্চয়তা: কোডে <নিশ্চিত/সম্ভবত>" → "`কোডে নিশ্চিত` শুধু যখন পুরো পথ (plugin সহ) পড়া। একই 🔎 লাইনে 'নিশ্চিত' আর 'হাতে দেখুন' একসাথে নয়। `[**iOS Problem**]` / `[**Android Problem**]` শুধু `নিশ্চিত` বাগে।"
8. **Path পরিষ্কার রাখার নিয়ম।** `report-format.md` Path সারিতে যোগ: "Path-এ শুধু navigation; setting বাছা, সময়ের শর্ত বা 'আরেকবার Copy' বর্ণনার শুরুতে যাবে। Mode A-তে সব Path অনুমান হলে `(কোড থেকে অনুমান)` প্রতি লাইনে নয়, মাথার `> টেস্ট:` লাইনে একবার।" সাথে 🔎 লাইনের সীমা: "একটা `file:line` (দরকারে দুটো) + কারণ ১২ শব্দে; বাকি ব্যাখ্যা বর্ণনায়।"
9. **ইচ্ছাকৃত আচরণ বাগের লাইন নয়।** `SKILL.md` "বাগ বলার আগে ভাবুন, টিম এটা ফিরিয়ে দেবে কিনা"-তে যোগ: "কোডের comment যদি আচরণের কারণ বলে (যেমন paging-এ প্রতি পাতায় sort), সেটা বাগের লাইন নয়; `হাতে দেখুন`-এ প্রশ্ন হিসেবে দিন।"
10. **অন্য অ্যাপের id।** id নীতিতে যোগ: "`≈` বসানোর আগে ওই id-র title পড়ুন; প্যাটার্ন লাইনের প্রথম id তুলে নেবেন না। dropped বাগ প্রমাণ নয়। `কাছাকাছি:` ট্যাগ শুধু একই অ্যাপের বাগে। স্ক্রিনটা পাশের অ্যাপেও থাকলে (Tafseer: One Ummah) সেই প্রোফাইলের স্ক্রিন index-ও দেখুন।" generated প্রোফাইলে প্যাটার্ন লাইনের id-র পাশে ২-৩ শব্দের title থাকলে (`build_refs.py`) ভুল id কমবে।
11. **Mode A-তে পরিধির fixed বাগ।** "আগে থেকে জানা" অংশে এক লাইন: "পরিধির fixed বাগ (index থেকে) আর তাদের মধ্যে যেগুলো খোলা বাগের একই উপসর্গ (AH-210 ↔ AH-058)।"

### রান নিয়ম মানেনি (skill ঠিক ছিল)

- copy-share: plugin আচরণ না পড়ে "কোডে নিশ্চিত" + `[**iOS Problem**]` (ধাপ ৪: "প্রতিটা মিল কোড পড়ে যাচাই করুন"); চ্যাটে ২-৩টার জায়গায় ৫টা শীর্ষ বাগ; Path-এ ধাপ; `shareText`-এর পরিবার অসম্পূর্ণ।
- alhadith-search: ৮ শব্দের title; এক লাইনে দুই সমস্যা (Leading Zero); tooltip-কে "label" বলা; `≈AH-009`।
- tafseer: `≈QM-015`, `≈AH-033` ভুল; OU-020/OU-021 বাদ; চেকের ভেতরে লম্বা কোড-নোট ("ছোট নোট" নিয়ম)।
- reports: ৬টা প্রশ্ন ("এক-দুটো ঐচ্ছিক প্রশ্ন" নিয়ম); repo path অনুমান, চিহ্ন ছাড়া।
- phone-preflight: পরিকল্পনা "এক লাইনে" নয়; প্রশ্ন ৫ অপ্রয়োজনীয়; ইনস্টল করা অ্যাপের তালিকা পড়া।

### যা ভালো কাজ করছে, ছোঁবেন না

- reachability নিয়ম (লুকানো Share Screenshot বাদ, নোট সহ)।
- error-গেলা wrapper চেনা (`doVoid`): copy-share-এর ৩ নম্বর বাগ এখান থেকে।
- খোলা বাগের তিন অবস্থা আর Mode B-র তিন ভাগ: চার রানেই ঠিক ভরা।
- হুবহু Notion ফরম্যাট: ২৯/২৯ লাইন regex-এ পাস।
- আসল ফোনের নিরাপত্তা অংশ: রান কিছু মোছেনি, কিছু ধরে নেয়নি।
- অস্পষ্ট উপসর্গে রিপোর্ট না লেখা + খোলা বাগ দেখানো।
