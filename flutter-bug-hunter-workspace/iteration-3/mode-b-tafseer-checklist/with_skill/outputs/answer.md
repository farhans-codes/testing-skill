## টেস্ট চেকলিস্ট: Tafseer Page (Quran Majeed)

প্রস্তুতি:
- দুটো ডিভাইস: একটা ছোট স্ক্রিনের Android ফোন আর একটা iPad/Android tablet (কোডে আলাদা tablet layout আছে: `TafseerTabletStyle`)।
- release build; পাশে আগের রিলিজ রাখুন ("আগের মতো" তুলনার জন্য)।
- অন্তত একটা tafseer **ডাউনলোড করা** আর একটা **শুধু অনলাইনে পড়া যায়** এমন (API) tafseer হাতে রাখুন। দুই অবস্থার ফল আলাদা।
- ভাষা: বাংলা, English, উর্দু (RTL)।
- অনুমান: এই রিলিজে গ্লোবাল font/theme বদল নেই। থাকলে "সময় থাকলে"-র Typography অংশ "অবশ্যই"-তে তুলুন। (প্রশ্ন: এই রিলিজে font/theme-এ কোনো গ্লোবাল বদল আছে?)
- Path: Home -> Surah -> Surah Reading Page -> Ayah -> Tafseer

### অবশ্যই (২০টা)

#### অনলাইন, মূল কাজ
- [ ] Al-Fatiha 1 থেকে Tafseer খুলুন → সঠিক সূরা/আয়াত header-এ, নির্বাচিত tafseer-এর টেক্সট আসে; "Loading" বেশিক্ষণ আটকে থাকে না, আগের রিলিজের চেয়ে ধীর নয় (তালিকার বাইরে)
- [ ] পেজ swipe করে পরের/আগের আয়াতে যান, সূরার শেষ আয়াত পর্যন্ত (আল-বাকারা ২৮৬) → প্রতি পেজে header আয়াত আর tafseer টেক্সট একই আয়াতের; শেষ আয়াতের পরে ফাঁকা পেজ নেই (তালিকার বাইরে)
- [ ] মাঝের কোনো আয়াত (যেমন ২:১৫০) থেকে সরাসরি Tafseer খুলুন → ঠিক সেই আয়াতেই খোলে, ১ নম্বরে নয় (তালিকার বাইরে)
- [ ] একাধিক tafseer tab থাকলে tab বদলান, তারপর আয়াত swipe করুন → সক্রিয় tab-এর tafseer-ই দেখায়, অন্য tab-এর টেক্সট মিশে যায় না (তালিকার বাইরে)

#### Tab যোগ/বাদ (Add More, close)
- [ ] "Add More" tab → Download page → আরেকটা tafseer সিলেক্ট করে ফিরুন → নতুন tab যোগ হয় আর একই আয়াতে থাকেন (তালিকার বাইরে)
- [ ] ৫টা tafseer সিলেক্ট করে ৬ নম্বরটা চেষ্টা করুন → "সর্বোচ্চ ৫টা" ধরনের Toast, ৬টা tab হয় না (তালিকার বাইরে)
- [ ] সক্রিয় tab-এর X চাপুন (প্রথম, মাঝের, শেষ tab আলাদা করে) → tab বন্ধ হয়, পাশের tab সক্রিয় হয় আর তার টেক্সট দেখায়; শেষ একটা tab থাকলে X দেখায় না (তালিকার বাইরে)
- [ ] tab বন্ধ/যোগ করে Tafseer ছেড়ে আবার খুলুন, অ্যাপ kill করে আবার খুলুন → নির্বাচন আর সক্রিয় tab মনে থাকে (≈OU-013)

#### Copy / Share / Note (Speed Dial)
- [ ] মাঝের কোনো আয়াতে (যেমন ২:১০) tab ২ সক্রিয় রেখে Speed Dial → Copy Tafseer → অন্য অ্যাপে paste → সেই আয়াত আর সেই tafseer-এর টেক্সট, HTML tag নেই; Toast একবার আসে (≈DR-025)
- [ ] Share চাপুন, তারপর share sheet বাতিল করুন → কোনো ভুল "success" বা error নেই; iPad-এ share sheet সঠিক জায়গায় খোলে, crash নেই (≈DR-024)
- [ ] Share/Copy-র টেক্সটের নিচের লাইন বাংলা মোডে দেখুন → কোডে `"<surah> - Ayah N"` আর `"Source: Quran Majeed App, IRD Foundation"` hardcoded English; টিম ঠিক করুক এটা ইচ্ছাকৃত কিনা (≈QM-065)
- [ ] Speed Dial → Create Note → title ফাঁকা রেখে Save → "title cannot be empty" দেখায়; title দিয়ে Save → header-এর নিচে note দেখায় আর Speed Dial-এ "Edit Note" হয় (তালিকার বাইরে)
- [ ] note-এর Edit আর Delete → বদল সাথে সাথে দেখায়, অন্য আয়াতে note চলে যায় না (≈QM-010)

#### অফলাইন (একবার airplane mode চালু করে সব)
- [ ] অনলাইন-only tafseer-এ অফলাইনে Tafseer খুলুন → wifi-off icon আর "ইন্টারনেট দরকার" মেসেজ + Retry, পুরো পেজে একবার; generic "Failed to load" নয় (QM-003, QM-009)
- [ ] ডাউনলোড করা tafseer অফলাইনে খুলুন, কয়েকটা আয়াত swipe করুন → টেক্সট আসে, ইন্টারনেট চাওয়া হয় না (≈QM-023)
- [ ] অনলাইনে একটা আয়াত পড়ে ইন্টারনেট বন্ধ করে পাশের আয়াতে যান, ফিরে আসুন → আগে দেখা আয়াত থেকে যায়; নতুনটায় সঠিক অফলাইন মেসেজ (≈DR-033)
- [ ] অফলাইন error পেয়ে পেজ না ছেড়ে ইন্টারনেট চালু করে Retry → টেক্সট লোড হয় (≈DR-038)
- [ ] অফলাইনে Add More থেকে অনলাইন-only tafseer সিলেক্টের চেষ্টা → "No internet" Toast, ভাঙা tab যোগ হয় না (তালিকার বাইরে)
- [ ] অফলাইনে Copy/Share চাপুন (অনলাইন-only tafseer-এ) → বোধগম্য error Toast, খালি টেক্সট কপি হয় না (≈QM-054)

#### ভাষা
- [ ] অ্যাপ বাংলা আর উর্দুতে রেখে Tafseer → App Bar, tab label, Add More, Retry/Loading/error, Speed Dial label, note sheet সব অনূদিত; উর্দু/আরবি tafseer টেক্সট RTL-এ ঠিক দিকে (QM-065, ≈QM-064)

### সময় থাকলে

#### Typography / Font (font বদল থাকলে "অবশ্যই"-তে তুলুন)
- [ ] App Bar-এর settings icon → Font settings drawer-এ tafseer font slider সর্বনিম্ন থেকে সর্বোচ্চ → tafseer টেক্সট সেই মাপেই বদলায়, wrap ঠিক (QM-079, QM-108)
- [ ] Tafseer detail টেক্সট, tab label, Add More-এর size আগের রিলিজের সাথে মেলান (QM-108)
- [ ] Add More → tafseer selection পেজের font size, card title বনাম subtitle hierarchy (QM-109, QM-084…QM-087)
- [ ] note bottom sheet-এর header, field, button টেক্সট (≈QM-083)

#### Layout / Tablet
- [ ] খুব লম্বা নামের tafseer tab → ellipsis/fade হয়, X আর পরের tab ঢাকা পড়ে না (≈QM-060)
- [ ] ছোট স্ক্রিনে Add More tab (৪০% চওড়া) আর German ভাষায় "Add More" label কাটে না (≈QM-001)
- [ ] tablet-এ খুলে rotate করুন আর split-screen/resize করুন → একই আয়াত আর tab থাকে, Speed Dial স্ক্রিনের ভেতরে (তালিকার বাইরে)
- [ ] খুব লম্বা tafseer (যেমন ২:২৫৫) শেষ পর্যন্ত scroll → header ভাসে ঠিকমতো, শেষ লাইন Speed Dial-এর নিচে ঢাকা পড়ে না (তালিকার বাইরে)
- [ ] note-এর title-এ খুব লম্বা টেক্সট আর description-এ অনেক লাইন → card overflow করে না; কোডে title-এর character limit দেখা যায়নি (QM-059)
- [ ] dark ও light theme-এ tab-এর gradient fade, error icon, Speed Dial পড়া যায় (তালিকার বাইরে)

#### Interaction / Loading
- [ ] tafseer টেক্সট long-press → context menu-র Copy / Select All / Share → সিলেক্ট করা অংশই কপি হয় (≈DR-023, QM-015)
- [ ] Speed Dial খোলা রেখে আয়াত swipe → পরে Copy করলে বর্তমান আয়াতেরই কপি হয় (≈DR-025)
- [ ] Add More tab-এ দ্রুত ৩-৪ বার ট্যাপ → back একবারেই Tafseer-এ ফেরে (DR-034)
- [ ] tab দ্রুত বদলান → label/indicator কাঁপে না, পুরনো tab-এর টেক্সট ঝলক দিয়ে আসে না (OU-010)
- [ ] পেজ খোলার মুহূর্ত স্ক্রিন রেকর্ড → header/টেক্সট লাফায় না; loading state অ্যাপের বাকি অংশের মতো (QM-038, DR-027)
- [ ] অ্যাপ background-এ নিয়ে কয়েক মিনিট পরে ফিরুন → একই আয়াত, টেক্সট আবার লোড হয় বা থেকে যায় (তালিকার বাইরে)
- [ ] এমন আয়াত খুঁজুন যেখানে কোনো tafseer-এ টেক্সট নেই → "No tafseer found" মেসেজ, ফাঁকা পেজ নয় (তালিকার বাইরে)
- [ ] Download page-এ tafseer delete করে ফিরুন → সেই tab সরে যায় বা অনলাইন মোডে চলে, crash নেই (≈QM-012)

### আগে থেকে জানা, আবার দেখুন
- QM-003 (খোলা ছিল): অফলাইনে শুধু generic "Failed to load tafseer" + Retry। কোডে এখন `readerInternetRequired` মেসেজ আর wifi-off icon আছে, তাই fix হয়েছে মনে হয়; হাতে যাচাই করে Notion-এ টিক দিন।
- QM-009 (খোলা ছিল): অফলাইনে unstyled Failed to load/Retry। কোডে styled status widget দেখা যায়; হাতে যাচাই করুন।
- QM-108 (fixed): Tafseer Detail Text Size। font বদলের পর আবার দেখুন।
- QM-109 (fixed): Tafseer Selection Page (Add More) font size।
- QM-025 (fixed): Quick Tools-এ Tafseer অফলাইন error presentation। পাশাপাশি তুলনা করে দেখুন একই মাধ্যম কিনা।
- QM-084…QM-087 (fixed): Tafseer List-এর App Bar, card title, section header typography।

নোট (লুকানো, চেক নয়): `TafseerCopyBottomSheet`-এ title `'Al Fatihah 1:1'` আর `'Share Tafseer'` hardcoded আর সব বাটন খালি (`onClicked: () {}`); three-dot option-এর কাজ মন্তব্যে বন্ধ। চালু পথে ডাকা হয় বলে মনে হয়নি; চালু করার আগে দেখুন।
