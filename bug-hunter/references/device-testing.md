# ডিভাইসে নিজে টেস্ট (Mode C)

> হাতে লেখা ফাইল, `build_refs.py` এটা বানায় না।
> কৌশলের নম্বর (T1…T52) `test-playbook.md`-এর সাথে মেলে। ঝুঁকির তালিকা আর আসল বাগ id ওখান থেকে নিন; এই ফাইল শুধু বলে **কীভাবে নিজে** কৌশলটা চালাবেন।

## আগে এটা: ডিভাইসের ধরন আর নিরাপত্তা

ডিভাইস দুই রকম, নিয়ম আলাদা। কারণ emulator-এ যা নির্দোষ, কারো নিজের ফোনে তা তার bookmark, note, login মুছে দিতে পারে বা ফোনটা অফলাইনে ফেলে রাখতে পারে।

| | Emulator / Simulator | **আসল ফোন (USB)** |
|---|---|---|
| অ্যাপ uninstall, `pm clear`, নতুন build install, `flutter run` | চলবে | **শুধু ইউজারের স্পষ্ট হ্যাঁ পেলে**; না পেলে ইনস্টল করা build-এই টেস্ট, আর fresh-install লাগে এমন চেক "হাতে দেখুন"-এ |
| অফলাইন | airplane mode চলবে | শুধু `svc wifi disable` / `svc data disable` (airplane নয়, call/SMS বন্ধ হয়); আগে থেকে বন্ধ ছিল এমন কিছু চালু করবেন না |
| system setting (dark, font scale, 12/24h) | চলবে | চলবে, তবে চেক শেষ হলেই ফেরান; timezone আর তারিখ বদল নয় |
| notification shade, clipboard পড়া | চলবে | অনুমতি নিয়ে; এগুলো ইউজারের ব্যক্তিগত তথ্য |
| `am force-stop` (অ্যাপ জোর করে বন্ধ) | চলবে | **নিষেধ**: অ্যাপের সব scheduled alarm মুছে যায় (একবার এতে ইউজারের নিজের reminder মুছে গিয়েছিল)। "বন্ধ করে আবার খোলা" চেক = back দিয়ে অ্যাপ থেকে বের হয়ে আবার খোলা; তাতে না হলে `হাতে দেখুন` |
| ফেরানো যায় না এমন in-app বদল (location সেট, login, onboarding-এর একবারের পছন্দ, banner বা tutorial dismiss) | চলবে | **নিষেধ**; ওই স্ক্রিনগুলো `হাতে দেখুন`-এ দিন |
| ব্যবহারে যা জমে (search history, recently read, quiz/streak/পড়ার stats, clipboard) | চলবে | এড়ানো যায় না, তাই যত কম সম্ভব; শেষ বার্তার "ফেরাতে পারিনি"-তে তালিকা দিন |

**আসল ফোনে প্রথম বার্তা ছোট রাখুন।** নিচের ১-৩ নম্বরের পড়ার কমান্ডগুলো (read-only) আগে চালিয়ে নিন, তারপর ইউজারকে সর্বোচ্চ ২টা প্রশ্ন: (১) এই ফোনেই টেস্ট হবে তো (model + serial)? (২) চাওয়া টেস্টে fresh অবস্থা লাগলে: অ্যাপের ডেটা মোছা বা নতুন build বসানো যাবে? সাথে এক-দুই লাইনে কী করবেন, আর না বললে কী বাদ যাবে। মোট ~১৫ লাইন। download, permission, `bug-list/` নিয়ে প্রশ্ন সেই ধাপে পৌঁছে; ফোনের অন্য অ্যাপের তালিকা বা অপ্রাসঙ্গিক তথ্য পড়বেন না, দেখাবেনও না। ইউজার অফলাইন টেস্ট চাইলে wifi/data বন্ধ করার জন্য আলাদা অনুমতি লাগে না (চাওয়াটাই অনুমতি), শুধু শেষে ফেরান।

**fresh install আসল ফোনে:** Play Store-এর build থাকলে uninstall করলে অফলাইনে আর বসানো যায় না, আর repo-র build-এর signature আলাদা। তাই fresh অবস্থার পথ হলো `pm clear <pkg>` (হ্যাঁ পেলে); installed build repo-র চেয়ে আলাদা ভার্সন হলে কোড দেখে পাওয়া সন্দেহ `সম্ভবত` ধরুন।

**শুরুর আগে (সব ডিভাইসে):**
1. `adb devices -l` / simulator তালিকা দেখুন। একাধিক ডিভাইস থাকলে, বা ডিভাইসটা আসল ফোন হলে, ইউজারকে model আর serial দেখিয়ে একবার নিশ্চিত হোন কোনটায় টেস্ট হবে। এরপর **প্রতিটা adb কমান্ডে `-s <serial>`**।
2. শুরুর অবস্থা পড়ে নোট করুন, যাতে ঠিক সেখানেই ফেরানো যায়: `settings get global wifi_on`, `settings get global mobile_data`, `settings get global airplane_mode_on`, `cmd uimode night`, `settings get system font_scale`, `settings get system time_12_24`; অ্যাপের ভেতরে যে setting বদলাবেন তার আগের মান।
3. অ্যাপের ভাষা (স্ক্রিন দেখে) আর ইনস্টল করা build-এর `versionName`/`versionCode`/`lastUpdateTime` (`dumpsys package <pkg>`) নোট করুন, repo-র `pubspec.yaml` আর branch/commit-এর সাথে মেলান; মিল না থাকলে কোডের সন্দেহ ডিভাইসে না মিলতেও পারে, ফাইলের মাথায় দুটোই লিখুন। অ্যাপ যে ভাষায় খোলা সেই ভাষাতেই টেস্ট করুন (ভাষা বদলালে শেষে ফেরান)।
4. টেস্টের অ্যাপের package জেনে নিন। **প্রতিটা ট্যাপ-ব্যাচের আগে** `dumpsys window | grep mCurrentFocus` দিয়ে দেখুন সামনে সেই অ্যাপই আছে; call, অন্য অ্যাপের notification বা share sheet সামনে এলে ট্যাপ সেখানে পড়বে, তাই না মিললে থামুন, back দিয়ে ফিরুন।

**চলার সময়:**
- প্রতিটা system setting বা নেটওয়ার্ক বদল সেই চেকগুলো শেষ হলেই ফেরান; সেশনের শেষের জন্য জমাবেন না। সেশন মাঝপথে থামলে ফোন অফলাইনে পড়ে থাকবে, ইউজার টেরও পাবেন না।
- অ্যাপের বাইরে নিয়ে যায় বা বাইরে কিছু পাঠায় এমন কিছু চাপবেন না: share sheet-এ target বাছা, Donate, Rate, login, purchase, feedback/report submit (খালি form-এ validation দেখার জন্যও নয়: validation কোড পড়ে যাচাই করুন)। sheet বা পেজ খোলে কিনা দেখে back করুন।
- **অজানা বাটন চাপার আগে কোডে তার `onTap` দেখুন:** `launchUrl`, store/market intent, `Share`, maps বা social link থাকলে চাপবেন না। এমন control আছে এমন স্ক্রিনে প্রতিটা ট্যাপের ঠিক আগে নতুন স্ক্রিনশট/UI dump, আর পরে focus দেখুন; অন্য অ্যাপ খুলে গেলে সাথে সাথে back, আর শেষ বার্তায় জানান।
- **system navigation bar-এর এলাকায় (স্ক্রিনের নিচের ~১০%) কখনো ট্যাপ বা সোয়াইপ নয়।** অ্যাপের নিজের bottom bar ওখানে থাকলে শুধু UI dump-এর coordinate দিয়ে ট্যাপ করুন, আন্দাজে নয়।
- test item মোছার পর তার পার্শ্বপ্রতিক্রিয়াও মিলিয়ে নিন (যেমন reminder-ওয়ালা plan মুছলে তার alarm গেছে কিনা, নিচে "alarm যাচাই")।
- file picker, share sheet বা যেকোনো system dialog-এর স্ক্রিনশট রাখবেন না (ইউজারের ফাইল/contact দেখা যায়); লেখায় বর্ণনা করুন।
- ইউজারের আগের ডেটা (bookmark, note, download) মুছবেন বা বদলাবেন না; CRUD টেস্ট নিজের বানানো test item দিয়ে, শেষে সেগুলো মুছে দিন।
- ডেটা খরচ হয় এমন download-এর আগে আকার বলে জিজ্ঞেস করুন; অ্যাপ আকার না দেখালে download করবেন না, `হাতে দেখুন`-এ দিন।
- স্ক্রিনশট সেভ করার আগে দেখুন তাতে ব্যক্তিগত কিছু (অন্য অ্যাপের notification, মেসেজ, নাম) আছে কিনা; থাকলে `bug-list/`-এ রাখবেন না।
- পরিধি না দেওয়া থাকলে একটা module-এ সীমিত থাকুন বা জিজ্ঞেস করুন; পুরো অ্যাপ ঘোরা শুরু করবেন না।

**runtime অবস্থা যা টেস্টে চালু হয়ে থেকে যায়** (যেমন screen-on flag, চলমান audio, খোলা sheet): back দিয়ে বের হয়ে ফেরানোর চেষ্টা করুন; না গেলে শেষ বার্তায় ইউজারকে বলুন কী থেকে গেল আর কীভাবে ঠিক হবে (যেমন "অ্যাপটা recent apps থেকে সরিয়ে দিন")।

**শেষে:** যা বদলেছেন তা নোটের সাথে মিলিয়ে ফেরান, আবার পড়ে যাচাই করুন, আর শেষ বার্তায় সবসময় এক লাইন: "যা বদলেছিলাম ও ফিরিয়েছি: … · ফেরাতে পারিনি: …"।

## টুল

সব কমান্ড সাধারণ shell-এর (`adb`, `xcrun simctl`, `flutter`), তাই যেকোনো AI agent চালাতে পারে যার shell আর ছবি দেখার ক্ষমতা আছে। আপনার পরিবেশে simulator/browser চালানোর নিজস্ব টুল থাকলে সেটা ব্যবহার করুন; নিচের `zoom` মানে স্ক্রিনশটের অংশ বড় করে দেখা (টুল না থাকলে `sips -c` বা ছবি crop করে)।

| কাজ | iOS Simulator | Android Emulator (`adb`) |
|---|---|---|
| চালু করা | `flutter run -d <udid>` (background), বা build করে `xcrun simctl install <d> <app>` + `xcrun simctl launch <d> <bundle>` | `flutter run -d emulator-5554` |
| স্ক্রিনশট / ট্যাপ / সোয়াইপ / টাইপ | স্ক্রিনশট: `xcrun simctl io <d> screenshot s.png`। ট্যাপ/সোয়াইপ/টাইপ: আপনার পরিবেশের simulator টুল (থাকলে) বা `idb ui tap x y`; কোনোটাই না থাকলে iOS-এ শুধু স্ক্রিনশট দেখা যায়, বাকিটা "হাতে দেখুন" | `adb exec-out screencap -p > s.png`, `adb shell input tap x y`, `input swipe`, `input text` |
| dark mode | tool `set_appearance` বা `xcrun simctl ui <d> appearance dark` | `adb shell cmd uimode night yes` |
| বড় সিস্টেম font | `xcrun simctl ui <d> content_size accessibility-extra-extra-extra-large` | `adb shell settings put system font_scale 2.0` |
| ভাষা / RTL | অ্যাপের নিজের ভাষা setting ব্যবহার করুন (ইউজার যেভাবে বদলায়) | একই |
| অফলাইন | **সিমুলেটর Mac-এর নেট ব্যবহার করে, Mac-এর নেট বন্ধ করবেন না।** অফলাইন টেস্ট Android-এ করুন | emulator: `adb shell cmd connectivity airplane-mode enable` / `disable` · আসল ফোন: `svc wifi disable` + `svc data disable` |
| fresh install | `xcrun simctl uninstall <d> <bundle>` তারপর আবার install | emulator: `adb uninstall <pkg>` · আসল ফোনে হ্যাঁ ছাড়া নয় |
| notification | `xcrun simctl push <d> <bundle> file.apns` | `adb shell cmd notification post …` (সীমিত) |
| ছোট স্ক্রিন | iPhone SE / mini simulator | ছোট AVD (যেমন 4.7") |
| ট্যাবলেট | iPad simulator | tablet AVD |
| log | `flutter run`-এর output পড়ুন: exception, overflow ("RenderFlex overflowed"), null error | একই |

## প্রতিটা কৌশল নিজে কীভাবে

চিহ্ন: ✅ পুরোপুরি নিজে পারবেন · ⚠️ আংশিক, রিপোর্টে বলুন কী বাদ গেল · ❌ নিজে পারবেন না, "হাতে দেখুন"-এ দিন।

| কৌশল | অবস্থা | কী করবেন, কী দেখবেন |
|---|---|---|
| T1 প্রথমবার অফলাইনে খোলা | ✅ emulator · আসল ফোনে হ্যাঁ পেলে | uninstall → অফলাইন → install → খুলুন। প্রতিটা মূল tab-এ স্ক্রিনশট। খালি/সাদা স্ক্রিন, চিরকাল লোডিং, ইংরেজি raw error খুঁজুন। |
| T2 ডেটা-স্ক্রিন অফলাইনে | ✅ Android | প্রতিটা API স্ক্রিনে empty state-এর বার্তা, illustration, Retry আছে কিনা। স্ক্রিনগুলোর মধ্যে বার্তা একরকম কিনা মিলিয়ে দেখুন। |
| T3 মাঝপথে নেটওয়ার্ক বদল | ✅ Android | স্ক্রিনে থাকা অবস্থায় নেট বন্ধ/চালু; Retry চাপলে ঠিক হয় কিনা। |
| T4 ডাউনলোড অফলাইনে | ⚠️ | ছোট কনটেন্ট ডাউনলোড করুন (ইউজারের ডেটা খরচ, বড় হলে জিজ্ঞেস করুন), তারপর অফলাইনে খুলুন। অডিও শোনা যায় না: play state/progress UI দেখে বিচার করুন। |
| T5 ভাষা বদলে ঘোরা | ✅ | প্রতিটা ভাষায় একই পথ। বাংলা স্ক্রিনে ইংরেজি শব্দ, কাটা লেখা, RTL-এ উল্টো না হওয়া icon/padding। |
| T6 Typography হাঁটা | ✅ | স্ক্রিনশটে App Bar → search → card → sheet → dialog → empty state। একই ভূমিকার লেখা স্ক্রিনভেদে আলাদা size/weight/font হলে বাগ। দরকার হলে `zoom` করে দেখুন। |
| T7 Font setting বনাম লেখা | ✅ | অ্যাপের font slider সর্বনিম্ন ও সর্বোচ্চ; preview আর আসল পেজ মেলান। তারপর সিস্টেম font সবচেয়ে বড় করে overflow খুঁজুন। |
| T8 ছোট স্ক্রিন | ✅ | ছোট ডিভাইসে একই স্ক্রিন; log-এ "overflowed" খুঁজুন। |
| T9 চরম ইনপুট | ✅ | search-এ খালি, শুধু space, ২০০ অক্ষর, ইমোজি, আরবি। |
| T10 দ্রুত বারবার ট্যাপ | ⚠️ | পরপর কয়েকটা `tap` পাঠান (একদম একসাথে হয় না)। দুটো স্ক্রিন খুললে বা দুবার toast এলে বাগ। |
| T11 Download চাপ | ⚠️ | ডাউনলোড চলাকালে cancel, back, নেট বন্ধ। বড় ডাউনলোডের আগে জিজ্ঞেস করুন। |
| T12 মিডিয়া চলাকালে বিঘ্ন | ⚠️ | play অবস্থায় background/foreground, স্ক্রিন বদল। শব্দ শোনা যায় না, তাই UI অবস্থা দেখেই বিচার। |
| T13 Notification সময় ধরে | ⚠️ | সিমুলেটরে push পাঠিয়ে চেহারা/ট্যাপ করলে কোথায় যায় দেখুন। নির্দিষ্ট সময়ে আসে কিনা তা ❌ (ঘণ্টা অপেক্ষা)। |
| T14 Fresh install-এর default | ✅ emulator · আসল ফোনে হ্যাঁ পেলে | uninstall → install → settings-এর প্রতিটা default মান স্ক্রিনশট। |
| T15 একই component পাশাপাশি | ✅ | একই ধরনের card/sheet/button কয়েক স্ক্রিন থেকে স্ক্রিনশট নিয়ে মেলান। |
| T16 আগের রিলিজের সাথে তুলনা | ⚠️ | আগের রিলিজের স্ক্রিনশট থাকলে মেলান; না থাকলে git-এর আগের tag build করা যায় (সময় লাগে, জিজ্ঞেস করুন)। |
| T17 অ্যাপ বনাম home widget | ❌ | widget যোগ করা সিমুলেটর tool দিয়ে নির্ভরযোগ্য নয়। হাতে দেখুন। |
| T18 Copy / Share | ⚠️ | copy-র পর `xcrun simctl pbpaste <d>` (Android: অ্যাপের নিজের search field-এ পেস্ট করে দেখুন) দিয়ে কপি হওয়া লেখা যাচাই; মনে রাখুন copy ইউজারের clipboard বদলে দেয়। share sheet খোলে কিনা দেখুন, **iPad-এও**। অন্য অ্যাপে পাঠানো ❌। |
| T19 Back ও dismiss | ✅ | Android-এ `adb shell input keyevent 4` (back), iOS-এ বাঁ কিনারা থেকে swipe। sheet-এর বাইরে ট্যাপ। ভুল জায়গায় ফেরা বা অ্যাপ বন্ধ হওয়া খুঁজুন। |
| T20 বড় কনটেন্টে scroll | ✅ | লম্বা সূরা/অধ্যায় দ্রুত scroll, শেষ পর্যন্ত। ঝাঁকুনি, ফাঁকা অংশ, ভুল জায়গায় ফেরা। |

### T21-এর পরের কৌশল

| কৌশল | অবস্থা | নিজে কীভাবে |
|---|---|---|
| T21 মেসেজ কি সত্যি | ✅ | মেসেজ যা বলে তাই করুন, ফল মেলান। UI dump থেকে হুবহু লেখা নিন। |
| T22 বেরিয়ে আবার ঢোকা | ✅ | back → `input keyevent 3` (home) → back দিয়ে অ্যাপ থেকে বের হয়ে আবার খোলা; প্রতিটার পর স্ক্রিনশট। আসল ফোনে `am force-stop` নয় (alarm মোছে); emulator-এ চলবে। |
| T23 সব পথ দিয়ে ঢোকা | ✅ | drawer, grid, bottom nav, Quick Tools, search; notification tap ⚠️। |
| T24 setting × feature | ✅ | একটা করে toggle, তারপর একই কাজগুলো আবার। |
| T25 ০ / ১ / অনেক | ⚠️ | ১৫-২০টা বানানো ধীর; ইউজারের আসল ডেটায় বানানোর আগে জিজ্ঞেস করুন, পরে মুছে দিন। |
| T26 পাশের অ্যাপ | ⚠️ | অন্য অ্যাপ ফোনে ইনস্টল থাকলে তবেই। |
| T27 উপাদান ধরে ধরে | ✅ | `zoom` করে; আগের রিলিজের স্ক্রিনশট না থাকলে শুধু অ্যাপের ভেতরের তুলনা। |
| T28 অ্যাপের বাইরের surface | ⚠️ | share sheet খোলে কিনা ✅ (target বাছবেন না); notification shade (`cmd statusbar expand-notifications`) আসল ফোনে অনুমতি নিয়ে; lock screen, widget ❌। |
| T29 system setting | ⚠️ | dark `cmd uimode night yes`, 24h `settings put system time_12_24 24`; কিছু ফোন (Oppo) আটকায়। timezone আর তারিখ বদল: emulator-এ ✅, আসল ফোনে ❌। |
| T30 permission | ✅ | `pm revoke/grant <pkg> android.permission.ACCESS_FINE_LOCATION`; fresh অবস্থা চাইলে `pm clear` (সব ডেটা মুছে যায়: emulator-এ চলবে, আসল ফোনে হ্যাঁ ছাড়া নয়)। `pm revoke` অ্যাপ বন্ধ করে দেয়, সেটা বাগ নয়। |
| T31 animation | ⚠️ | স্থির স্ক্রিনশটে ধরা কঠিন; `screenrecord` করে frame দেখুন, নইলে "হাতে দেখুন"। |
| T32 তারিখ / মধ্যরাত | ❌ | ফোনের তারিখ বদল ইউজারের অন্য অ্যাপে প্রভাব ফেলে; শুধু আজকের তারিখ মিলিয়ে দেখুন। |
| T33 notification স্থায়িত্ব | ❌ | reboot/দিন পেরোনো লাগে। `dumpsys alarm | grep <pkg>` দিয়ে alarm schedule আছে কিনা দেখা যায় ✅। |
| T34 upgrade, T35 login/sync | ❌ | পুরোনো build বা আসল account লাগে; ইউজার দিলে তবেই। |
| T36 Create/Edit/Delete | ✅ | নিজে বানানো test item দিয়ে; ইউজারের আগের ডেটা মুছবেন না। |
| T37 search | ✅ | `input text` বাংলা/emoji পাঠাতে পারে না; সেগুলো "হাতে দেখুন"। |
| T38 audio কার্যকারিতা | ⚠️ | UI অবস্থা আর `dumpsys media_session` দিয়ে playing/paused ✅; শব্দ ❌। |
| T39 download ভাঙা | ⚠️ | ডেটা খরচ, আগে জিজ্ঞেস করুন। |
| T40 release-এ debug জিনিস | ✅ | ইনস্টল করা build release হলে। |
| T41 dark / tablet / touch target | ⚠️ | dark ✅; tablet ডিভাইস থাকলে; ছোট target UI dump-এর bounds থেকে মাপা যায় (৪৮dp-এর কম)। |
| T42 ভাষা বদলের বাসি ডেটা | ✅ | অ্যাপের ভেতর থেকে ভাষা বদলে restart ছাড়া ঘোরা। |
| T43 sensor / বাইরের অ্যাপ | ⚠️ | GPS বন্ধ ✅; compass-এর দিক ❌। |
| T44 দীর্ঘ ব্যবহার | ⚠️ | ১০ বার খোলা-বন্ধ ✅ (`dumpsys meminfo <pkg>` আগে-পরে); ৩০ মিনিট ❌। |
| T45 setting টিকে থাকে | ✅ | বদল → back দিয়ে বের হয়ে আবার খোলা → মেলানো। process-kill লাগলে emulator-এ `am force-stop`; আসল ফোনে `হাতে দেখুন`। |

| T46 iOS-এ আলাদা pass | ✅ simulator | iOS simulator-এ একই স্ক্রিন; chip/placeholder-এর vertical alignment `zoom` করে। আসল iPhone ❌। |
| T47 Share image আলাদা স্ক্রিন | ⚠️ | share preview/তৈরি ছবি পর্যন্ত ✅; কাউকে পাঠানো নয়। |
| T48 Skeleton বনাম আসল কার্ড | ⚠️ | `screenrecord` করে frame; দ্রুত লোড হলে ধরা কঠিন, তখন "হাতে দেখুন"। |
| T49 Redesign parity sweep | ⚠️ | পুরোনো build বা স্ক্রিনশট থাকলে তবেই। |
| T50 Input field sweep | ✅ | প্রতিটা TextField-এ hint, খালি submit, লম্বা লেখা; বাংলা টাইপ ❌। |
| T51 RTL (আরবি) চার জিনিস | ✅ | অ্যাপের ভাষা Arabic করে ঘোরা; শেষে আগের ভাষায় ফেরান। |
| T52 Action-এর পর feedback | ✅ | action → ৩ সেকেন্ড পর স্ক্রিনশট আর UI dump মেলানো; নিজের test item দিয়ে। |

## স্ক্রিন পড়া, কপি যাচাই, alarm যাচাই

**UI dump (লেখা আর বাটনের জায়গা পড়া):**
- প্রতিবার আলাদা নামের ফাইলে: `adb -s <serial> shell rm -f /sdcard/u-<n>.xml; adb -s <serial> shell uiautomator dump /sdcard/u-<n>.xml`, তারপর output-এ "dumped" এসেছে কিনা দেখে তবেই পড়ুন। পুরোনো dump কখনো পড়বেন না: স্ক্রিন বদলে গেলেও পুরোনো লেখা দেখাবে।
- "null root node" বা ব্যর্থ হলে ১ সেকেন্ড পরে একবার আবার; তাও না হলে শুধু স্ক্রিনশট দেখে কাজ করুন (কিছু অ্যাপে dump কখনো কাজ করে না)। স্ক্রিনশট ছোট করে দেখলে ট্যাপের coordinate সেই অনুপাতে বড় করুন।

**কপি হওয়া লেখা যাচাই:** অ্যাপের কোনো text field-এ long-press → Paste → UI dump থেকে field-এর লেখা পড়ুন। single-line বা অক্ষর-সীমা থাকা field লেখা কেটে দেয়: বহু লাইনের লেখার জন্য multi-line field (note) খুঁজুন, বা অ্যাপের search-এ paste করে ফলাফলের header পড়ুন (search history-তে যোগ হয়: নোট করুন)। কিছুই না গেলে 🔎-এ লিখুন কতটুকু মেলানো গেছে।

**alarm/notification যাচাই:** `dumpsys alarm`-এর যে লাইনে `<pkg>` আছে সেগুলোর `origWhen` আগে আর পরে নিয়ে diff করুন (শুধু `grep -c` নয়, অপ্রাসঙ্গিক লাইনও গোনে)। test item বানানো/মোছার পর alarm-এর তালিকা শুরুর মতো হয়েছে কিনা মেলান।

**release build-এর error:** `adb -s <serial> logcat -d --pid=$(adb -s <serial> shell pidof <pkg>)` (শুধু এই অ্যাপের; ফিল্টার ছাড়া logcat অন্য অ্যাপের ব্যক্তিগত তথ্য দেখায়)। media, notification বা "কিছুই হলো না" ধরনের কাজের পরে দেখুন।

## স্ক্রিনশট পড়ার নিয়ম

- প্রতিটা স্ক্রিনশটে এই প্রশ্নগুলো জিজ্ঞেস করুন (আমাদের বাগের বেশিরভাগ এখান থেকে): লেখা কাটা বা overflow? ভুল ভাষার শব্দ? font/size অন্য স্ক্রিনের মতো? spacing/alignment অসমান? dark mode-এ পড়া যায় না এমন রঙ? খালি জায়গায় কিছু থাকার কথা ছিল?
- ছোট লেখা নিশ্চিত না হলে `zoom` করুন। অনুমান করে বাগ বানাবেন না।
- প্রতিটা বাগের প্রমাণ হিসেবে সেই মুহূর্তের স্ক্রিনশট `bug-list/screenshots/<module>-NN-<ছোট-নাম>.jpg`-এ সেভ করুন (JPG, লম্বা দিক ~১২৮০px), আর বাগের নিচে 📸 লাইনে ছবি হিসেবে বসান (`report-format.md`)। বাগ নয় এমন কাজের স্ক্রিনশট scratchpad বা temp ফোল্ডারে রাখুন, প্রজেক্টে নয়।
- log-এর error আর স্ক্রিনের বাগ আলাদা জিনিস: log-এ exception থাকলেও স্ক্রিন ঠিক দেখালে "কার্যকারিতা"-য় নয়, "নিশ্চয়তা: log-এ exception, স্ক্রিনে দেখা যায়নি" লিখুন।

## আসল ফোনে (প্রথম রান থেকে শেখা, 2026-12-02)

- USB-তে লাগানো Android ফোনে উপরের "আসল ফোন" নিয়ম খাটে; ইনস্টল করা build-এ টেস্ট করুন (`adb shell dumpsys package <pkg> | grep versionName` দিয়ে ভার্সন রিপোর্টে লিখুন)। নতুন build install করার আগে জিজ্ঞেস করুন।
- ট্যাপের জায়গা আন্দাজ না করে `adb shell uiautomator dump` থেকে লেখা আর bounds পড়ুন। Flutter-এর Semantics label সেখানে আসে, আর filter-এর পরে সংখ্যা ঠিক আছে কিনা এমন বাগও সরাসরি ধরা যায়।
- নেট বন্ধ: `adb shell svc wifi disable` + `svc data disable`; চেক শেষ হলেই শুরুর অবস্থায় ফেরান (যা আগে চালু ছিল শুধু সেটাই চালু)।
- কিছু ফোন (যেমন Oppo) `settings put system font_scale` আটকায় (WRITE_SETTINGS)। তখন সেটা "হাতে দেখুন"-এ দিন।
- অ্যাপের ভেতরের slider বদলালে শেষে আগের মানে ফেরান আর মিলিয়ে দেখুন।
- একবার দেখা অদ্ভুত আচরণ আবার করে না মিললে বাগ হিসেবে নয়, "হাতে দেখুন"-এ লিখুন।

## পূর্ণ টেস্টের প্রথম রান থেকে শেখা (Dua Copy/Share, 2026-12-02)

- **নেট আগে দেখুন।** শুরুর অবস্থায় wifi আর data দুটোই বন্ধ থাকলে, আর ফিচারটা নেট-নির্ভর হলে (কনটেন্ট খোলে না), প্রথম বার্তার প্রশ্নেই জিজ্ঞেস করুন: "নেট বন্ধ; আমি wifi চালু করব, শেষে আবার বন্ধ করে দেব?" নইলে অর্ধেক পথ গিয়ে থামতে হয়।
- **ট্যাপে কিছু না হলে আগে toast ধরুন।** toast ২-৩ সেকেন্ডে চলে যায়; ট্যাপের ০.৫ সেকেন্ড পরে স্ক্রিনশট নিন। "সাড়া দিচ্ছে না" মনে হওয়া জিনিস প্রায়ই একটা toast দেখিয়ে থেমে যাওয়া (যেমন offline বার্তা)। তারপর কোডে handler পড়ে কারণ মিলান।
- **toast-এর পরীক্ষায় সময় মাপুন:** দুটো কাজের মাঝের ফাঁক লিখে রাখুন (যেমন ২ সেকেন্ড বনাম ৫ সেকেন্ড), কারণ throttle-এর বাগ ফাঁকের উপর নির্ভর করে।
- **কিবোর্ড উঠলে বা suggestion এলে layout সরে যায়।** ট্যাপের ঠিক আগে UI dump থেকে বাটনের জায়গা আবার পড়ুন; বাটন পর্দার বাইরে গেলে keyboard-এর Enter (`input keyevent 66`)।
- **কপি হওয়া লেখা যাচাই:** অ্যাপের কোনো text field-এ long-press (`input swipe x y x y 900`) → "Paste" → UI dump থেকে field-এর লেখা পড়ুন। `keyevent 279` Flutter field-এ কাজ করে না। আরবি লিপির পার্থক্য চোখে নয়, অক্ষর ধরে মেলান (`لِلّٰهِ` বনাম `لِلَّهِ`)।
- **log শুধু নিজের অ্যাপের:** `adb logcat --pid=$(adb shell pidof <pkg>)`। ফিল্টার ছাড়া `logcat` ফোনের অন্য অ্যাপের লাইন দেখায়, যা ইউজারের ব্যক্তিগত তথ্য।
- **অ্যাপের ভেতরের setting বদলালে** (font, ভাষা) আগের মান নোট করুন, শেষে ফেরান, আর UI dump-এ মানটা পড়ে নিশ্চিত হোন।
