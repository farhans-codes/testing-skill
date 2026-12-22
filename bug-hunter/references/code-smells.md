# Code smells (Mode A)

> ⚙️ `scripts/build_refs.py` দিয়ে তৈরি (2026-12-22, 490টা বাগ থেকে)। হাতে এডিট করবেন না: পরের build-এ মুছে যাবে। বদলাতে হলে উৎস repo-র `data/taxonomy_rules.json` বদলে স্ক্রিপ্ট চালান।

কোডের কোন চেহারা থেকে আমাদের কোন আসল বাগ হয়েছিল। 
**সতর্কতা:** বাগের ডেটায় শুধু উপসর্গ আছে, কোড নেই। তাই নিচের smell-গুলো ওই উপসর্গের *সম্ভাব্য* কারণ, নিশ্চিত কারণ নয়। grep মিললেই বাগ ধরে নেবেন না: কোড পড়ে দেখুন উপসর্গটা সত্যিই ঘটবে কিনা, তারপর রিপোর্ট করুন। grep প্যাটার্ন শুরু করার জায়গা মাত্র; প্রজেক্টের নিজস্ব helper-এর নাম অনুযায়ী বদলে নিন।

প্রতিটা smell-এর নিচের regex `rg -n -e '<regex>' lib/` বা `grep -rnE '<regex>' lib/`-এ সরাসরি চলে। regex না থাকলে ওটা regex দিয়ে ধরা যায় না, ফাইল তুলনা করে দেখতে হবে। `উৎস: eval-round-…` লেখা smell টেস্টারের বাগ থেকে নয়, skill-এর পরীক্ষায় হারানো আসল বাগ থেকে।

## 1. Typography / Font

- **TextStyle-এ সরাসরি `fontSize:` সংখ্যা, theme/shared text style ব্যবহার না করে** → স্ক্রিন অনুযায়ী আলাদা মান থাকলে গ্লোবাল scale বদলালে কিছু জায়গা ছোট থেকে যায়। (QM-072…QM-125)
  - regex: `fontSize:\s*[0-9]`
- **গ্লোবাল text scale/responsive util (`.sp`, `textScaler`, `textScaleFactor`, নিজস্ব scale extension) বদলানো বা আংশিক ব্যবহার** → একটা পরিবর্তনে পুরো অ্যাপের font ছোট হয়েছিল; diff-এ এগুলো ছোঁয়া থাকলে সব স্ক্রিন আবার দেখতে হবে। (QM-070, QM-072…QM-125)
  - regex: `\.sp\b|textScaler|textScaleFactor`
- **ইউজারের font-size setting না পড়ে preview বা reading widget-এ আলাদা/স্থির size** → 17pt সিলেক্ট থাকা সত্ত্বেও টেক্সট ছোট ছিল। (QM-079, QM-104)
  - regex: `fontSize`
- **`fontFamily:` hardcode করা, locale বা টেক্সটের script দেখে বাছাই না করা; `fontFamilyFallback` নেই** → English সংখ্যা বাংলা font-এ, উর্দু font apply হয়নি। (OU-001, OU-004, OU-022, AH-226, AH-227)
  - regex: `fontFamily:`
- **আরবি-লিপির (উর্দু/আরবি) টেক্সটে `letterSpacing`** → অক্ষর আলাদা হয়ে যায়। (OU-020)
  - regex: `letterSpacing:`
- **subtitle-এর fontSize title-এর সমান বা বেশি** → hierarchy উল্টে যায়। (QM-086, QM-092, OU-005, AH-076, AH-077, AH-142)
  - regex: `subtitle|titleSmall|bodySmall`
- **টেক্সটের পাশে স্থির `size:` সহ Icon, অথবা icon-ও একই scale util-এ বাঁধা** → font বদলালে icon বেমানান ছোট হয়। (QM-091, QM-100)
  - regex: `Icon\(.*size:`
- **আরবি টেক্সটে আলাদা Arabic font/`fontFamilyFallback` ছাড়া default বা বাংলা font; font ফাইলে ligature (لا) glyph নেই** → লাম-আলিফ ভাঙে, বাড়তি দাগ আসে, সংখ্যা অন্য font-এ পড়ে। (AH-078, AH-135, AH-226)
  - regex: `fontFamilyFallback|fontFamily:\s*['"]`
- **পেজের ভেতরে নিজস্ব `TextStyle(fontSize: ...)`, theme-এর `textTheme` নয় (permission/onboarding/popup পেজ)** → ওই পেজের লেখা বাকি অ্যাপের চেয়ে বড় দেখায়। (AH-052, AH-075, AH-083)
  - regex: `TextStyle\(\s*fontSize:`

## 2. Offline / Empty state

- **catch/error state-এ স্থির generic string ("Failed to load…", "Could not load…"), connectivity না দেখে** → ইউজার কারণ বুঝতে পারে না। (QM-003, QM-009, QM-028)
  - regex: `Failed to load|Could not load|couldNotLoad|failedToLoad`
- **error + Retry widget list-এর itemBuilder-এর ভেতরে (প্রতি item-এ নিজস্ব fetch state)** → অফলাইনে প্রতি আয়াতে একই error। (QM-022, QM-025, QM-034)
  - regex: `itemBuilder`
- **"database নেই" শাখা connectivity চেকের আগে বা connectivity চেক ছাড়াই** → অফলাইনে ভুল কারণ দেখায়। (QM-026, QM-049…QM-051, QM-053, AH-065)
  - regex: `databaseNot|noDatabase|ডাটাবেস নেই|isDownloaded`
- **repository সরাসরি network থেকে আনে, ব্যর্থ হলে local cache-এ fallback নেই** → ক্যাশ থাকা সত্ত্বেও লিস্ট খালি। (DR-033, QM-023)
  - regex: `catch \(|on DioException|SocketException`
- **empty state প্রতিটা স্ক্রিনে আলাদা করে বানানো (shared EmptyState widget নেই), শুধু Icon + Text** → icon/illustration অসঙ্গত বা নেই। (QM-019, QM-048, DR-035)
  - regex: `EmptyState|emptyState|NoData`
- **onTap-এ connectivity না দেখে আগে `Navigator.push`, error দেখায় গন্তব্য স্ক্রিন** → ইউজার অকারণে error স্ক্রিনে যায়। (DR-026)
  - regex: `onTap:.*push|context\.push|Navigator\.`
- **download enqueue করার আগে connectivity চেক নেই; queue শুধু memory-তে** → অনন্ত loader, terminate-এ queue হারায়। (QM-047)
  - regex: `enqueue|downloadQueue|addToQueue`
- **bundle করা seed data নেই, প্রথম launch পুরোপুরি network-নির্ভর** → প্রথমবার অফলাইনে ফাঁকা অ্যাপ। (DR-037)
  - regex: `assets/.*\.(db|json)`
- **internet check হিসেবে `google.com` DNS lookup, timeout ছাড়া** → DNS আটকে থাকলে অ্যাপ ঝুলে থাকে, আর নেট থাকলেও অফলাইন দেখাতে পারে। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **catch-এ ধরা exception সরাসরি Toast/snackbar-এ (`e.toString()`, `'$e'`, `e.message`)** → ইউজার `DioException`/`PlatformException` লেখা Toast দেখে। (AH-245, AH-026)
  - regex: `(showToast|showSnackBar|showMessage)\([^)]*(\$e\b|\$\{e|e\.toString\(\)|e\.message)`

## 3. UI consistency / Layout

- **download/progress/delete UI প্রতিটা feature-এ আলাদা widget হিসেবে লেখা, shared component নয়** → স্ক্রিনভেদে ডিজাইন আলাদা হয়ে যায়। (QM-012, QM-040)
  - regex: `class .*Download.*(Button|Icon|Tile|Dialog)`
- **`InkWell`/`IconButton`/`InkResponse` default splash সহ, যেখানে ডিজাইনে ripple নেই** → দৃষ্টিকটু ripple। (QM-013, DR-031, OU-006, AH-033)
  - regex: `InkWell\(|IconButton\(|InkResponse\(`
- **`elevation:` বা `BoxShadow` FAB/PopupMenu/card-এ, যখন অ্যাপের বাকি একই জিনিসে নেই** → অতিরিক্ত shadow। (QM-014, QM-039, DR-007, AH-066, AH-187, OU-029, OU-034)
  - regex: `elevation:|BoxShadow\(`
- **`Row`-এর ভেতরে `Text` কিন্তু `Expanded`/`Flexible` নেই, বা `maxLines`/`overflow` নেই (ইউজারের দেওয়া/অনূদিত টেক্সট)** → স্ক্রিনের বাইরে চলে যায় বা কেটে যায়। (QM-060, DR-029, AH-208, AH-209)
  - regex: `Text\(`
- **তারিখ/গুরুত্বপূর্ণ তথ্যে `maxLines: 1` + `TextOverflow.ellipsis`** → ছোট স্ক্রিনে তথ্য কাটা পড়ে; wrap দরকার ছিল। (DR-016)
  - regex: `TextOverflow\.ellipsis`
- **টেক্সটওয়ালা container-এ স্থির `height:`/`width:` (card, slider, badge)** → কনটেন্ট বাড়লে কাটা পড়ে, কমলে ফাঁকা থাকে। (DR-022, QM-052, OU-017, AH-027)
  - regex: `height:\s*[0-9]|width:\s*[0-9]`
- **`InteractiveViewer`/zoom widget `ClipRect` ছাড়া** → zoom করলে App Bar-এ overlap। (QM-020)
  - regex: `InteractiveViewer\(`
- **`showTimePicker` কিন্তু `initialEntryMode: TimePickerEntryMode.dialOnly` নেই** → অব্যবহৃত input switcher দেখায়। (DR-012)
  - regex: `showTimePicker\(`
- **ভাষা→flag ম্যাপে সব locale নেই; flag image-এ border decoration নেই** → flag নেই বা ব্যাকগ্রাউন্ডে মিশে যায়। (DR-003, DR-006, DR-008)
  - regex: `flag`
- **স্থির কলাম/অসমান span-এর grid (একটা item পুরো row)** → grid অসমান দেখায়। (QM-037, QM-011)
  - regex: `crossAxisCount|StaggeredGrid`
- **hard-coded রঙ (dark mode-এ অদৃশ্য) আর fixed height (keyboard এলে overflow)** → dark mode-এ লেখা অদৃশ্য হয়, keyboard এলে overflow। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **পেজে `LayoutBuilder`/breakpoint নেই, স্থির `crossAxisCount` বা স্থির প্রস্থ; orientation portrait-এ lock করা নয় অথচ landscape layout লেখা হয়নি** → tablet-এ ফোনের layout টানা, landscape-এ অর্ধেক স্ক্রিন। (AH-228…AH-235, AH-237…AH-239)
  - regex: `setPreferredOrientations|shortestSide|LayoutBuilder|crossAxisCount:\s*[0-9]`
- **Chip/Tab/button-এর `Text`-এ স্থির `height:` (line height) বা font-এর ascent/descent ঠিক করা হয়নি (`TextHeightBehavior`, `leadingDistribution` নেই)** → আরবি font ও iOS-এ টেক্সট নিচে নেমে থাকে। (AH-019, AH-024, AH-198, AH-211)
  - regex: `height:\s*[0-9.]+|TextHeightBehavior|leadingDistribution`
- **share image বানানোর `RepaintBoundary`/screenshot widget পুরো কার্ড মুড়ে রাখে (action icon সহ), আলাদা share layout নেই** → bookmark icon ছবিতে চলে আসে, share card-এর spacing আলাদা করে দেখা হয় না। (AH-119, AH-091)
  - regex: `RepaintBoundary|ScreenshotController|toImage\(`
- **tab/segment বদলে `setState` দিয়ে সরাসরি widget বদল, `AnimatedSwitcher`/`TabBarView`/`AnimatedSize` নেই** → slide-এর বদলে flash, কনটেন্ট ঠাস করে বদলায়। (AH-068, AH-199, AH-201, AH-042)
  - regex: `AnimatedSwitcher|AnimatedSize|TabBarView|AnimatedCrossFade`
- **`hintStyle` নেই বা `style`-এর চেয়ে গাঢ়; `contentPadding` অসমান** → placeholder টাইপ করা লেখার মতো দেখায় বা নিচে নেমে থাকে। (AH-084, AH-202)
  - regex: `hintStyle:|hintText:|contentPadding:`
- **পেজ, sheet বা dialog-এ theme-এর বদলে হাতে লেখা background রং** → ওই স্ক্রিনের background অ্যাপের বাকি স্ক্রিনের মতো হয় না। (OU-034, OU-039)
  - regex: `backgroundColor:\s*(const\s+)?(Colors\.|Color\(0x)`
- **একই ধরনের button/card/sheet-এ আলাদা আলাদা `BorderRadius.circular` মান, shared widget বা theme থেকে নয়** → এক sheet-এ button গোল, আরেকটায় চৌকো। (OU-040)
  - regex: `BorderRadius\.circular\([0-9.]+`

## 4. Localization

- **widget-এ সরাসরি English string literal (`Text('Edit Image')`, `title:`, `label:`, `hintText:`), l10n key নয়; প্রায়ই পুরো একটা সেকেন্ডারি পেজ জুড়ে** → অন্য ভাষায়ও ওই পেজ/লেখা English-এ থাকে। (OU-021, OU-015)
  - regex: `Text\(\s*['"][A-Za-z]|(title|label|hintText|tooltip):\s*(const\s+)?(Text\()?['"][A-Za-z]`
- **Toast/snackbar/dialog বা ui-state-এর message-এ string literal, l10n key নয় (প্রজেক্টের নিজস্ব helper-এর নাম দিয়ে regex বদলে নিন: `showMessage`, `addUserMessage`, `userMessage:` ইত্যাদি)** → অন্য ভাষায়ও English দেখায়। (QM-065)
  - regex: `(showToast|showSnackBar|Fluttertoast|SnackBar|showMessage|[mM]essage:)\(?.*['"][A-Za-z]`
- **notification-এর title/body literal, অথবা background isolate-এ ইউজারের locale লোড না করে বানানো** → notification English-এ আসে। (QM-066, QM-067)
  - regex: `(title|body):\s*['"][A-Za-z]|zonedSchedule|NotificationDetails`
- **মাস/দিনের নামের hardcoded English array, বা `DateFormat(...)` locale ছাড়া** → chart label English-এ। (QM-044)
  - regex: `'Jan'|"Jan"|DateFormat\([^,)]*\)`
- **`DateFormat('HH:mm')` স্থির, `MediaQuery.alwaysUse24HourFormatOf` না দেখে** → সবসময় ২৪-ঘণ্টা। (QM-069)
  - regex: `HH:mm`
- **DB/model-এর একটাই `name` ফিল্ড সরাসরি দেখানো, localized ফিল্ড/ম্যাপ নেই** → translator-এর নাম English-এ। (QM-064, AH-011, AH-022)
  - regex: `\.name\b`
- **arb-তে নতুন key সব `app_*.arb`-এ নেই, বা অনুবাদ source-এর চেয়ে অনেক লম্বা** → untranslated string বা overflow। (QM-001, QM-002, OU-021)
- **bottom nav/tab/button label-এ স্থির প্রস্থ, `FittedBox`/`maxLines`/ellipsis নেই** → লম্বা অনুবাদ wrap হয়ে layout ভাঙে। (QM-001, QM-002, OU-007, AH-036)
  - regex: `BottomNavigationBarItem|NavigationDestination|Tab\(`
- **localized string দিয়ে logic: অনূদিত নাম/লেখা compare করে icon, দিন (Friday) বা AM/PM ঠিক করা** → ভাষা বদলালে ভাঙে। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **cache key-তে language নেই** → ভাষা বদলের পর পুরোনো ভাষার ডেটা ফেরে। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **hard-coded English: notification title/body, sound option, calculation method নাম, manifest-এর app label** (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **স্থির `TextAlign.right`/`TextAlign.left` বা locale দেখে পুরো পেজে `Directionality`, টেক্সটের নিজের script না দেখে** → RTL ভাষায় ইংরেজি লেখা ডানে চলে যায়, indent ভুল হয়। (AH-010, AH-020, AH-023)
  - regex: `TextAlign\.(right|left)|TextDirection\.(rtl|ltr)|Directionality\(`
- **localized ফিল্ড না থাকলে fallback নেই (খালি string দেখায়) বা সবসময় English fallback** → কিছু ভাষায় title ফাঁকা বা ইংরেজি। (AH-037, AH-009, AH-021)
  - regex: `\?\?\s*['"]{2}|titleEn|nameEn|\['en'\]`

## 5. Audio / Video / Download

- **download লজিক widget State/controller-এর জীবনচক্রে বাঁধা (dispose-এ cancel), background service/isolate নয়** → পেজ ছাড়লে download থামে। (QM-031)
  - regex: `dispose\(\)|cancelToken|CancelToken`
- **bulk download-এ প্রতি item-এর ব্যর্থতায় retry/পুনঃচেষ্টা নেই, শুধু toast** → কিছু সূরা ডাউনলোড হয় না। (QM-030)
  - regex: `Failed to download|downloadFailed`
- **player সবসময় URL থেকে source নেয়, আগে local ফাইল আছে কিনা দেখে না; play-এর আগে শর্তহীন connectivity চেক** → ডাউনলোড করা অডিও অফলাইনে চলে না। (QM-032, QM-033)
  - regex: `setUrl\(|UrlSource\(|AudioSource\.uri`
- **player error state একবার সেট হলে reset হয় না; connectivity ফিরলে source আবার লোড করা হয় না** → ইন্টারনেট ফিরলেও চলে না। (DR-038, DR-005)
  - regex: `Unable to play|PlayerException|onPlayerError`
- **orientation বদলে video controller নতুন করে তৈরি (build-এর ভেতরে controller, key নেই, position সেভ নেই)** → rotate করলে শুরু থেকে চলে। (DR-019)
  - regex: `YoutubePlayerController\(|VideoPlayerController\.`
- **YouTube player flags-এ caption চালু/নিয়ন্ত্রণহীন** → subtitle জোর করে চালু। (DR-018)
  - regex: `enableCaption|cc_load_policy|showCaptions`
- **`CircularProgressIndicator()` `value` ছাড়া download-এ, বা খুব ছোট `SizedBox`-এ** → অগ্রগতি বোঝা যায় না / indicator ছোট। (DR-030, OU-023)
  - regex: `CircularProgressIndicator\(`
- **download বাটনের `onPressed` completed/in-progress state দেখে না** → শেষ হওয়ার পরও আবার trigger হয়। (DR-032)
  - regex: `downloadAll|onDownload`
- **audio_service/media notification config-এ `androidNotificationIcon` নেই, stop control default** → notification-এ icon ফাঁকা, বর্গাকার stop। (DR-010)
  - regex: `AudioServiceConfig|androidNotificationIcon|MediaControl`
- **পেজ dispose-এ player থামানো হয় না** → reader-এ wakelock নেই। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **সব download-এর জন্য একটাই `CancelToken`/একটাই queue-cancel method** → একটা cancel করলে সব download থামে। (AH-092, AH-123)
  - regex: `CancelToken\(|cancelAll|\.cancel\(`

## 6. Loading / Performance

- **home banner/slider-এ entry animation বা delay (`AnimatedOpacity`, `FadeIn`, `Future.delayed`, `.animate()`)** → banner বাকি ডেটার পরে আসে। (AH-001)
  - regex: `Future\.delayed|AnimatedOpacity|FadeIn|\.animate\(`
- **detail page-এ `CircularProgressIndicator` বা 'Loading…' টেক্সট, shimmer নয়** → অ্যাপের loading style-এর সাথে অসঙ্গত। (DR-027, QM-038)
  - regex: `CircularProgressIndicator\(|Loading`
- **network image/asset স্থির মাপের placeholder ছাড়া, cache ছাড়া (`Image.network`)** → header image লাফিয়ে আসে। (OU-011)
  - regex: `Image\.network\(|NetworkImage\(`
- **skeleton widget আসল layout থেকে আলাদা করে লেখা (padding/alignment ভিন্ন)** → skeleton একপাশে চেপে থাকে। (DR-015, AH-031, AH-089, AH-152, AH-236)
  - regex: `Skeleton|Shimmer`
- **TabBar-এর `labelStyle` আর `unselectedLabelStyle`-এ ভিন্ন fontWeight** → tab বদলে টেক্সট কাঁপে। (OU-010)
  - regex: `unselectedLabelStyle|labelStyle`
- **পেজ খোলার সময় ক্রমিক await-এ একাধিক ভারী query/DB open** → দীর্ঘ skeleton, আগের চেয়ে ধীর। (OU-009)
  - regex: `initState|onInit`
- **`build()`-এর ভেতরে presenter/controller তৈরি, dispose নেই, timer/stream বন্ধ হয় না** → duplicate listener জমে। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **search-এ debounce নেই বা পুরোনো request বাতিল হয় না** → পুরোনো ফল নতুনকে ঢেকে দেয়। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **skeleton-এর item সংখ্যা স্থির (`itemCount: 3`), স্ক্রিনের উচ্চতা থেকে হিসাব নয়** → tablet-এ skeleton স্ক্রিনের অল্প অংশ ভরে। (AH-236)
  - regex: `itemCount:\s*[0-9]+`
- **state-এর প্রাথমিক মান খালি list, আলাদা loading flag নেই; `isEmpty` হলেই empty state** → ডেটা আসার আগে empty state ঝলকায়। (AH-124)
  - regex: `isEmpty\s*\?|\.isEmpty\)`
- **native splash-এর পরে Flutter-এর আলাদা Splash পেজ/route** → দুইবার splash, মাঝে flash। (AH-240)
  - regex: `SplashPage|SplashScreen|flutter_native_splash`
- **theme বদলে পুরো widget tree rebuild (root-এ `setState`/একটাই বড় listener), `const`/আলাদা rebuild scope নেই** → Dark mode toggle ধীর ও lag করে। (AH-085, AH-126)
  - regex: `ThemeMode\.|themeMode:`
- **এক dialog/sheet-এর `await …show()` বা `Navigator.pop`-এর ঠিক পরেই আরেকটা `show…` (পরের কয়েক লাইন পড়ে দেখুন)** → আগেরটার বন্ধ হওয়ার animation শেষ হওয়ার আগেই পরেরটা ওঠে। (OU-036)
  - regex: `await\s+(show\w*(Dialog|Sheet)|\w+(Dialog|Sheet)\.show)\w*|Navigator\.(of\(\w+\)\.)?pop\(`

## 7. Navigation / Scroll

- **notification tap শুধু চলমান অ্যাপের listener-এ; launch details (`getNotificationAppLaunchDetails`/`getInitialMessage`) দিয়ে initial route ঠিক করা হয় না** → cold start-এ আগে home দেখায়। (QM-042, AH-040, AH-048, AH-049)
  - regex: `getNotificationAppLaunchDetails|getInitialMessage|onDidReceiveNotificationResponse`
- **`onTap` থেকে সরাসরি push, debounce/guard নেই** → একাধিক ট্যাপে duplicate পেজ। (DR-034)
  - regex: `onTap:|onPressed:`
- **double-back logic-এ `DateTime` পার্থক্যের সময়সীমা Toast-এর duration-এর চেয়ে বেশি** → Toast চলে যাওয়ার পরও exit। (QM-046)
  - regex: `PopScope|WillPopScope|lastBackPress`
- **কোনো route-এ আলাদা `PageRouteBuilder`/transition, বাকিগুলোর থেকে ভিন্ন** → transition অসঙ্গত। (QM-057, AH-047, AH-191)
  - regex: `PageRouteBuilder|CustomTransitionPage|transitionsBuilder`
- **ভিন্ন উচ্চতার item-এ আনুমানিক offset দিয়ে scroll-to-index/custom scroller** → scroller লাফায়, ভুল জায়গায় থামে। (QM-043, QM-062, AH-054)
  - regex: `jumpTo\(|animateTo\(|scrollTo\(|ItemScrollController`
- **লম্বা `ListView` `Scrollbar` ছাড়া** → নিচে আরও আছে বোঝা যায় না। (DR-020)
  - regex: `ListView\.builder\(`
- **`SliverAppBar`-এর বদলে স্থির `AppBar`, বা `floating`/`snap` বাদ পড়া** → scroll-এ App Bar hide হয় না। (OU-012)
  - regex: `SliverAppBar\(|appBar:`
- **notification tap দুই জায়গা থেকে handle হয় (stream listener + launch details, বা listener দুবার register), একবার-ই-চলবে guard নেই** → একই পেজ দুবার push হয়। (AH-048, AH-049)
  - regex: `onDidReceiveNotificationResponse|getNotificationAppLaunchDetails|selectNotificationStream|onMessageOpenedApp`
- **permission পাওয়ার পর `pop()` করে তারপর আবার `push` (`pushReplacement` নয়)** → মাঝখানে Home ঝলক দেয়। (AH-165)
  - regex: `pop\(\);?\s*\n?.*push|pushReplacement`

## 8. Notification / Reminder / Widget

- **reminder সেভের চারপাশে চওড়া `catch (e)` যা শুধু generic toast দেখায়, কারণ log/আলাদা করে না** → সেভ ব্যর্থ, কারণ অজানা। (AH-002)
  - regex: `An error occurred|somethingWentWrong|catch \(e\)`
- **`zonedSchedule`-এ timezone init, exact alarm permission (Android 12+), বা `matchDateTimeComponents` নেই** → নির্ধারিত সময়ে notification আসে না। (AH-003)
  - regex: `zonedSchedule|SCHEDULE_EXACT_ALARM|tz\.initializeTimeZones`
- **permission অবস্থা একবার পড়ে cache করা, resume-এ আবার চেক হয় না; ভুল permission API** → allow থাকা সত্ত্বেও banner। (AH-004)
  - regex: `Permission\.notification|areNotificationsEnabled|requestPermission`
- **Settings বাটনের handler ফাঁকা বা `openAppSettings()` ডাকা হয়নি** → বাটন কিছু করে না। (AH-004)
  - regex: `openAppSettings|AppSettings\.open`
- **Android small icon রঙিন/অ-monochrome drawable, বা notification `color` ভুল** → tray-তে icon নীল দেখায়। (DR-013)
  - regex: `AndroidNotificationDetails|AndroidInitializationSettings`
- **widget-এ দেখানো মান বদলানোর কোডে `HomeWidget.saveWidgetData`/`updateWidget` ডাক নেই** → widget পুরনো মান দেখায়। (OU-027)
  - regex: `HomeWidget\.|updateWidget`
- **widget-এর background ছবি শুধু preview layout/`previewImage`-এ, আসল widget layout-এ asset লোড হয় না** → বসানোর পর widget-এর background ফাঁকা। (AH-204)
  - regex: `previewImage|previewLayout|initialLayout|setImageViewBitmap`
- **নতুন reminder আলাদা channel/আলাদা scheduling পথে (exact alarm নয়), পুরোনো notification-এর পথ থেকে ভিন্ন** → OEM battery policy-তে এক ধরনের notification আসে, আরেকটা আসে না। (AH-222)
  - regex: `AndroidNotificationChannel|AndroidScheduleMode|zonedSchedule`

## 9. State / Logic / Interaction

- **একাধিক expandable-এর জন্য একটাই bool/shared state** → state একে অপরকে প্রভাবিত করে। (QM-035)
  - regex: `isExpanded|_expanded`
- **preference-এর default UI-তে একরকম আর লজিকে আরেকরকম (`?? true` বনাম `?? false`); প্রথম load-এ state initialise হয় না** → toggle না করা পর্যন্ত feature কাজ করে না / ভুল default। (OU-013, DR-011)
  - regex: `\?\? (true|false)`
- **action menu/callback-এ ভুল item থেকে ডেটা নেওয়া: ভুল index, shared "selected item", filtered list বনাম মূল list, বা cache করা widget-এর পুরনো closure** → অন্য item-এর টেক্সট কপি হয়। (DR-025)
  - regex: `Clipboard\.setData|selectedDua|currentIndex`
- **কাজের ফল না দেখে success feedback: `Share.share(...)`-এর পরপরই toast (`ShareResult.status` না দেখে), অথবা exception গিলে ফেলা wrapper-এর (`doVoid`, `runCatching`, ফাঁকা `catch`) পরে শর্তহীন success toast** → কাজ হওয়ার আগেই বা ব্যর্থ হলেও success দেখায়। (DR-024)
  - regex: `Share\.share|SharePlus|shareXFiles|Clipboard\.setData|catch \(_\)`
- **dismiss handler শুধু prefs-এ লেখে, UI state (`setState`/notifier) আপডেট করে না** → X চাপলে সাথে সাথে যায় না। (QM-010, QM-027)
  - regex: `onClose|onDismiss|setBool\(`
- **নামের `TextField`-এ `maxLength`/`inputFormatters` নেই** → সীমাহীন নাম, পরে overflow। (QM-059, QM-060)
  - regex: `TextField\(|TextFormField\(`
- **একই dialog একাধিক listener/জায়গা থেকে দেখানো, "already showing" guard নেই** → একসাথে দুটো popup। (OU-002)
  - regex: `showDialog\(`
- **toggle-এর `onChanged` আর Continue-এর `onPressed` দুটোতেই navigation** → অযৌক্তিক দ্বৈত navigation। (DR-001)
  - regex: `onChanged:.*(push|go\(|next)`
- **শুধু debug-এ চলে এমন নির্ভরতা: release manifest-এ INTERNET permission, obfuscation/ProGuard rule, build-এ uncaught exception (release-এ ধূসর স্ক্রিন)** → release mode-এ স্ক্রিন ফাঁকা। (OU-018)
  - regex: `kDebugMode|kReleaseMode`
- **পুরো পেজ `SelectionArea`/`SelectableText`-এ মোড়া অথচ ভেতরে word-by-word Wrap/Column** → সিলেক্ট/কপি এলোমেলো। (DR-023)
  - regex: `SelectionArea|SelectableText`
- **share_plus-এর share কলে `sharePositionOrigin` নেই, আর `pubspec.lock`-এ share_plus 13.3.0-এর নিচে (বিশেষ করে shared helper-এ, যেমন `shareText`)** → পুরোনো share_plus-এ iPad-এ popover-এর origin না দিলে share নীরবে ব্যর্থ হয় বা exception দেয়; 13.3.0 থেকে plugin নিজে স্ক্রিনের মাঝখানে খোলে, তখন এটা বাগ নয় (বড়জোর popover-এর অবস্থান নিয়ে UI মন্তব্য)। ভার্সন না দেখে বাগ বলবেন না। (উৎস: eval-round-2, সংশোধিত round-4, বাগ তালিকা থেকে নয়)
  - regex: `ShareParams\(|Share\.share(Files|XFiles)?\(`
- **list index দিয়ে item চেনা (দুটো list-এর index মিলবে ধরে নেওয়া)** → ভুল item delete/copy হয়। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **success মেসেজ await-এর আগে বা ফল না দেখে দেখানো** (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **error গিলে `[]`/null ফেরানো বা খালি catch** → ইউজার খালি স্ক্রিন দেখে, কারণ জানে না। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **`copyWith`-এ nullable field clear করা যায় না** → পুরোনো error/announcement state থেকে যায়, Retry-এর পরও error। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **পড়ার সময় `DateTime.now()` বসানো (createdAt)** → sort ভুল হয়। (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **setting-এর handler খালি বা শুধু state বদলায়, save/apply করে না** (উৎস: team-audit, বাগ তালিকা থেকে নয়)
- **`isDismissible: false`/`enableDrag: false`/`barrierDismissible: false`, বা sheet-এর উপরে পুরো স্ক্রিন জোড়া tap-গ্রাসী widget** → sheet বাইরে ট্যাপে বন্ধ হয় না। (AH-117)
  - regex: `isDismissible:\s*false|enableDrag:\s*false|barrierDismissible:\s*false`
- **Toast দেখানোর আগে আগেরটা cancel করা হয় না, বাটনে debounce/throttle নেই** → spam ট্যাপে Toast queue-তে জমে। (AH-217)
  - regex: `showToast\(|Fluttertoast\.showToast|ScaffoldMessenger`
- **শতাংশ `~/` বা `.toInt()`/`.round()` দিয়ে পূর্ণসংখ্যায়, ছোট অনুপাতের জন্য দশমিক বা "<1%" নেই** → কাজ এগোলেও progress 0% দেখায়। (AH-242)
  - regex: `\*\s*100\)?\s*(~/|\.toInt\(\)|\.round\(\)|\.floor\(\))`
- **submit button-এর `onPressed`/`onSubmit…` loading চলাকালেও চালু থাকে (`loading ? null : …` নেই, বা কাজ শুরুর আগে চলছে-পতাকা নেই)** → দ্রুত দুবার চাপলে একই জিনিস দুবার তৈরি হয়। (উৎস: eval-seeded, বাগ তালিকা থেকে নয়)
  - regex: `onSubmit\w*:\s*_on\w+|onPressed:\s*_on(Save|Submit|Create)\w*`
- **একই field-এর সীমা দুই জায়গায় দুই রকম (`maxLength`, validator-এর সংখ্যা, error-এর লেখা)** → error এক কথা বলে, অ্যাপ অন্য সীমা মানে। (উৎস: eval-seeded, বাগ তালিকা থেকে নয়)
  - regex: `length\s*[<>]=?\s*[0-9]+|maxLength:\s*[0-9]+`
- **কাজের সফল-মেসেজে অন্য কাজের l10n key (delete-এর পরে `…Updated`, add-এর পরে `…Removed`)** → ইউজার ভুল বার্তা দেখে। (উৎস: eval-seeded, বাগ তালিকা থেকে নয়)
  - regex: `addUserMessage\(|showMessage\(|showToast\(`

## 10. Content / Copy / Product UX

- **arb-এর Toast string-এর শেষে ডট, অথচ অন্য Toast-এ নেই** → Toast-এ অসঙ্গত যতিচিহ্ন। (QM-007, AH-194, AH-216)
  - regex: `\."\s*,?$`
- **string জোড়া লাগিয়ে reference বানানো (`'-$source'`) space ছাড়া** → ড্যাশ আর উৎস লেগে থাকে। (OU-003)
  - regex: `'-\$|"-\$`
- **একই ফিচারের জন্য দুটো আলাদা l10n key (grid বনাম drawer)** → নাম অসঙ্গত। (QM-018)
- **popular search/suggestion-এর keyword বা grade list code-এ hardcode করা, ডেটাবেজ থেকে যাচাই ছাড়া** → সাজেশনে ফল আসে না, filter-এ অপ্রাসঙ্গিক option। (AH-006, AH-112, AH-058, AH-210)
  - regex: `(popular|suggest|trending)\w*\s*[=:]\s*(const\s*)?\[|grades?\s*=\s*(const\s*)?\[`
- **arb-এর hint string-এ "উদাহরণ"/"যেমন"/"e.g." prefix** → hint-এ বাড়তি prefix। (AH-145, AH-148, AH-151)
  - regex: `উদাহরণ:|যেমন,|e\.g\.`
- **plural হাতে বানানো (`'$count Hadith'` + `s`, বা substring), arb-এর `plural` নয়** → "2 Hadit" ধরনের ভুল। (AH-125)
  - regex: `\{count,\s*plural|\$count\s+[A-Z]|\$\{?\w*[cC]ount\}?\s`
