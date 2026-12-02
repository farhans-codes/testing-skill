## টেস্ট চেকলিস্ট: Tafseer স্ক্রিন (Quran Majeed)

কোডে কোনো পরিবর্তন করিনি। চেকলিস্ট বানাতে পড়েছি `lib/presentation/tafseer/ui/tafseer_page.dart`, `widgets/view_tafseer_details.dart`, `widgets/custom_speed_dial.dart`, `widgets/create_note_bottom_sheet.dart` আর `presenter/tafseer_presenter.dart` (ইউজার যেগুলো চালায় সেই method আর Toast)।

প্রস্তুতি:
- একটা ছোট স্ক্রিনের ফোন, একটা tablet (কোডে tablet-এর আলাদা layout আছে)। release build।
- আগের রিলিজের বিল্ড আরেকটা ডিভাইসে পাশে রাখুন (font আর layout মেলানোর জন্য)।
- অ্যাপের ভাষা: English দিয়ে শুরু, পরে বাংলা আর উর্দু।
- অন্তত একটা tafseer ডাউনলোড করা থাকবে, আর একটা শুধু অনলাইনে পড়ার tafseer।
- যাওয়ার পথ: Home -> Surah -> Surah Reading Page -> Ayah -> Tafseer
- প্রশ্ন: এই রিলিজে font বা theme-এ কোনো গ্লোবাল বদল আছে? আমি ধরে নিয়েছি থাকতে পারে, কারণ এই স্ক্রিনে আগের font-এর বাগ (QM-108, QM-109) এসেছিল; তাই Typography-র দুটো চেক "অবশ্যই"-তে রেখেছি। বদল না থাকলে ওগুলো "সময় থাকলে"-তে নামিয়ে দিন।

### অবশ্যই (২০টা)

#### অনলাইন, মূল পড়া
- [ ] Ayah 5 থেকে Tafseer খুলুন → উপরে Ayah 5-এর আরবি আর অনুবাদ, নিচে selected tafseer-এর লেখা আসবে। সূরার নাম অ্যাপের ভাষায় দেখাবে।  (তালিকার বাইরে)
- [ ] ডানে-বামে swipe করে পরের আর আগের ayah-তে যান → উপরের ayah আর নিচের tafseer দুটোই একসাথে বদলাবে। প্রথম ayah-র আগে আর শেষ ayah-র পরে আর যাবে না।  (তালিকার বাইরে)
- [ ] আল-বাকারার শেষ ayah (286) থেকে Tafseer খুলে কয়েকবার swipe করুন → ঠিক ayah আসবে, ক্র্যাশ বা ফাঁকা পেজ হবে না।  (তালিকার বাইরে)
- [ ] দুই-তিনটা tafseer-এর tab থাকলে প্রতিটা tab-এ ট্যাপ করুন → সেই tafseer-এর লেখা আসবে, আর active tab-টা highlight থাকবে।  (তালিকার বাইরে)
- [ ] যে ayah-তে tafseer নেই এমন একটা খুলুন (নাহলে ছোট/কম পরিচিত tafseer বেছে কয়েকটা ayah ঘুরে দেখুন) → "No tafseer found for this ayah" ধরনের মেসেজ আসবে, ফাঁকা সাদা জায়গা নয়।  (তালিকার বাইরে)

#### Tafseer বাছাই (Add More / Download পেজ)
- [ ] tab bar-এর শেষে "Add More"-এ ট্যাপ করে নতুন একটা tafseer select করে ফিরে আসুন → নতুন tab যোগ হবে আর তার লেখা দেখাবে।  (তালিকার বাইরে)
- [ ] ৫টা tafseer select করে ৬ নম্বরটা select করার চেষ্টা করুন → "সর্বোচ্চ ৫টা" ধরনের Toast আসবে, ৬ নম্বরটা যোগ হবে না।  (তালিকার বাইরে)
- [ ] শুধু ১টা tafseer select থাকা অবস্থায় সেটা unselect করুন, অথবা tab-এর X চাপুন → "অন্তত ১টা select থাকতে হবে" ধরনের Toast আসবে, tab সরবে না।  (তালিকার বাইরে)
- [ ] মাঝের বা শেষের tab-এর X চাপুন → শুধু সেই tab সরবে, বাকি tab-গুলোর নাম আর লেখা ঠিক থাকবে। অ্যাপ বন্ধ করে আবার খুললেও একই selection থাকবে।  (তালিকার বাইরে)

#### Copy / Share / Note (speed dial)
- [ ] দ্বিতীয় tab-এ গিয়ে Ayah 7-এ speed dial থেকে "Copy Tafseer" চাপুন, তারপর অন্য অ্যাপে paste করুন → যে tab খোলা আছে সেই tafseer-এর লেখাই আসবে, আর Ayah 7-এর। প্রথম tab বা প্রথম ayah-র লেখা আসবে না।  (≈DR-025)
  নোট: copy আর share দুটোই `activeTabIndex` থেকে tafseer নেয়, আর tafseer যোগ বা সরালে এটা 0-তে ফেরে (`tafseer_presenter.dart:604`)। তাই tab বদলের পর বিশেষ করে দেখুন।
- [ ] Share চেপে share sheet খুলে কিছু না করে বাতিল করুন → কোনো success Toast আসবে না, আর স্ক্রিন যেমন ছিল তেমনই থাকবে।  (≈DR-024)
- [ ] speed dial থেকে "Create Note" খুলে title ফাঁকা রেখে Save চাপুন → title দিতে বলবে। তারপর title, রং আর বর্ণনা দিয়ে Save করুন → ayah-র নিচে note দেখাবে, আর speed dial-এর label "Edit Note" হয়ে যাবে।  (তালিকার বাইরে)
- [ ] note-এর option থেকে Edit করুন, তারপর Delete করুন → বদল সাথে সাথে দেখাবে। delete-এর পর note-এর অংশ চলে যাবে আর label আবার "Create Note" হবে।  (তালিকার বাইরে)

#### অফলাইন (এখান থেকে airplane mode চালু করে সব একসাথে করুন)
- [ ] যে tafseer শুধু অনলাইনে পড়া যায় সেটা অফলাইনে খুলুন → ইন্টারনেট চালু করতে বলা স্পষ্ট মেসেজ আর ঠিক style-এর Retry আসবে। শুধু generic "Failed to load tafseer" বা style ছাড়া ভাঙা UI এলে বাগ।  (QM-003, QM-009)
- [ ] ডাউনলোড করা tafseer অফলাইনে খুলে কয়েকটা ayah swipe করুন → লেখা পুরোপুরি আসবে, কোনো error দেখাবে না।  (≈QM-023)
- [ ] অনলাইনে একটা tafseer খুলে রেখে ইন্টারনেট বন্ধ করুন, তারপর পরের ayah-তে যান → এর মধ্যে লোড হয়ে যাওয়া লেখা থেকে যাবে। নতুন ayah-তে অফলাইনের মেসেজ আসবে।  (≈DR-033)
- [ ] অফলাইনে error পাওয়ার পর পেজ না ছেড়ে ইন্টারনেট চালু করে Retry চাপুন → লেখা লোড হবে, পেজ ছেড়ে আবার ঢুকতে হবে না।  (≈DR-038)
- [ ] অফলাইনে Add More-এ গিয়ে ডাউনলোড না করা একটা অনলাইন tafseer select করুন → "No internet connection" Toast আসবে, tab যোগ হবে না।  (তালিকার বাইরে)

#### Typography (font-এর গ্লোবাল বদল থাকলে)
- [ ] App Bar-এর "Tafseer" title, সূরার title আর tafseer-এর body আগের রিলিজের সাথে পাশাপাশি মেলান → size কমে যাবে না।  (QM-108)
- [ ] Add More পেজে ভাষার header, tafseer-এর title, subtitle আর "Search Here" placeholder মেলান → আগের মতো size, আর title subtitle-এর চেয়ে বড় থাকবে।  (QM-109, QM-084, QM-086)

### সময় থাকলে

#### Font setting
- [ ] App Bar-এর settings icon থেকে font drawer খুলে tafseer আর আরবির font slider সর্বনিম্ন থেকে সর্বোচ্চ পর্যন্ত নিন → লেখা সাথে সাথে বদলাবে, wrap ঠিক থাকবে, কিছু কাটা পড়বে বা overflow হবে না।  (≈QM-079, QM-104)
- [ ] font সবচেয়ে বড় রেখে আরবি font family বদলান → tafseer-এর ভেতরের আরবি অংশও নতুন font-এ দেখাবে।  (তালিকার বাইরে)

#### ভাষা (বাংলা, তারপর উর্দু, তারপর German)
- [ ] প্রতিটা ভাষায় tab-এর নাম, "Add More", speed dial-এর label আর Toast দেখুন → সব অনূদিত থাকবে, আর লম্বা নাম কাটা পড়বে না।  (≈QM-001, QM-065)
- [ ] উর্দুতে (RTL) swipe-এর দিক আর tab-এর ক্রম দেখুন → ঠিক ayah-তে যাবে, layout উল্টে ভাঙবে না।  (তালিকার বাইরে)
- [ ] Add More লিস্টে database থেকে আসা tafseer আর লেখকের নাম অ্যাপের ভাষায় আসছে কিনা দেখুন → অনুবাদ থাকলে ভাষা অনুযায়ী দেখাবে।  (≈QM-064)

#### Layout / ডিভাইস
- [ ] tablet-এ খুলুন, তারপর portrait আর landscape বদলান → tablet layout আসবে, ayah আর tab একই থাকবে, speed dial ঠিক জায়গায় থাকবে।  (তালিকার বাইরে)
- [ ] ছোট ফোনে খুব লম্বা নামের tafseer সহ ৫টা tab রাখুন → tab bar scroll হবে, X চাপা যাবে, নাম ellipsis হবে।  (≈QM-060)
- [ ] খুব লম্বা tafseer (আল-ফাতিহা Ayah 1, Ibn Kathir) শেষ পর্যন্ত scroll করুন → উপরের ayah অংশ ঠিকভাবে লুকাবে আর ফিরে আসবে। শেষের লেখা speed dial-এর নিচে চাপা পড়বে না।  (তালিকার বাইরে)
- [ ] dark আর light theme দুটোতে tab, error state আর note card দেখুন → লেখা পড়া যাবে, রং ঠিক থাকবে।  (তালিকার বাইরে)

#### লোডিং ও আচরণ
- [ ] অনলাইনে নতুন ayah খোলার মুহূর্ত screen record করুন → "Loading" অবস্থা থেকে লেখায় যাওয়ার সময় কনটেন্ট লাফাবে না।  (≈QM-038, DR-027)
- [ ] "Add More"-এ দ্রুত ৩-৪ বার ট্যাপ করে back গুনুন → একবার back চাপলেই Tafseer-এ ফিরবেন।  (≈DR-034)
- [ ] Tafseer খোলা রেখে অ্যাপ background-এ নিয়ে কিছুক্ষণ পরে ফিরে আসুন → একই ayah আর tab থাকবে, লেখা ঠিক থাকবে।  (তালিকার বাইরে)
- [ ] Download পেজে একটা tafseer ডাউনলোড শুরু করে মাঝপথে পেজ ছাড়ুন, তারপর আবার ঢুকুন → অগ্রগতি দেখাবে বা ঠিক অবস্থা দেখাবে। শেষ হলে বাটন "downloaded" অবস্থায় যাবে।  (≈QM-031, DR-032)
- [ ] Download পেজে ডাউনলোড করা tafseer delete করুন → dialog আসবে। delete-এর পর যদি সেটা selected ছিল, Tafseer পেজে tab ঠিকমতো সরবে, ফাঁকা tab থাকবে না।  (তালিকার বাইরে)
- [ ] পরিচিত একটা ayah-র (আল-ফাতিহা 1) tafseer পড়ে মিলিয়ে দেখুন → ঠিক tafseer, ঠিক ayah-র লেখা।  (≈QM-024)

### তালিকার বাইরে (এই স্ক্রিনের নিজস্ব, আসল বাগের প্যাটার্নে নেই)
উপরের চেকগুলোতেই `(তালিকার বাইরে)` চিহ্ন দেওয়া আছে: swipe করে ayah বদল, ৫টা আর ১টার সীমা, tab বন্ধ করা, note create/edit/delete, tablet আর rotation, RTL swipe, background থেকে ফেরা, dark theme।

### আগে থেকে জানা, আবার দেখুন
- **QM-003** (খোলা): অফলাইনে শুধু generic "Failed to load tafseer" + Retry আসত। কোড দেখে fix হয়েছে মনে হয়: transport error হলে এখন `readerInternetRequired` মেসেজ দেখায় (`view_tafseer_details.dart:323-331`)। হাতে যাচাই করে Notion-এ টিক দিন। অন্য error-এ এখনো `failedToLoadTafseer` আসে।
- **QM-009** (খোলা): অফলাইনে style ছাড়া Failed to load/Retry UI আসত। এখন আলাদা `_buildStatus` widget দিয়ে Retry button দেখায়, কিন্তু illustration আছে কিনা কোড থেকে বোঝা যায়নি। হাতে দেখুন।
- **QM-108, QM-109** (fixed): font বদলের পর Tafseer আর Add More পেজে লেখা ছোট হয়ে গিয়েছিল। আবার দেখা গেলে এটা রিগ্রেশন, নতুন রিপোর্ট লিখবেন: "(আগে fix হয়েছিল: QM-108)"।
