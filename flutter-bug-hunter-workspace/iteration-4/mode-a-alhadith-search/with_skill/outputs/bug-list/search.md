> টেস্ট: 2026-12-02 · Mode A · Search (Home -> Search, Search Results; `lib/presentation/search/` + search use case) · v8.2.0+119 · শুধু কোড পড়ে, ডিভাইসে চালানো হয়নি

# 🔍 Search

### 🔎 Search Page

- [ ] **[Offline Search Runs Without Any Book]** - **Path:** Home -> Search -> Where to Search: Offline -> Search History chip. কোনো বই ডাউনলোড করা না থাকলে Offline scope-এ Search বাটন আর Popular Search chip disabled থাকে, কিন্তু Search History-র chip ট্যাপ করলে বা keyboard-এর search বাটন চাপলে সার্চ চলে যায়: Search Results পেজ খুলে "Search didn't work" আর নিচে ইংরেজিতে "At least one book must be selected" দেখায়, "Try Again" চাপলেও বারবার একই error। (বই না থাকলে history chip আর keyboard search-ও বন্ধ থাকবে, অথবা "No downloaded books" বার্তাই দেখাবে)।
  - 🔎 কোড: lib/presentation/search/ui/new_search/new_search_page.dart:154, :173 (guard নেই; বাটনের guard :381) → lib/domain/use_cases/book/search_downloaded_books.dart:39 · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে যখন ডাউনলোড করা বই নেই অথচ আগের (Online) সার্চের history আছে

- [ ] **[Popular Search Fails After AI Mode]** - **Path:** Home -> Search -> Where to Search: Offline -> Select Search Method: AI -> Popular Search chip. Offline scope বেছে তারপর AI সিলেক্ট করে কোনো Popular Search chip ট্যাপ করলে method নিজে থেকে Normal হয়ে Offline scope ফিরে আসে, কিন্তু ডাউনলোড করা বইয়ের লিস্ট লোড হওয়ার আগেই সার্চ চলে; ফলে বই ডাউনলোড করা থাকা সত্ত্বেও Search Results-এ "Search didn't work" / "At least one book must be selected" দেখায় আর "Try Again"-এ ঠিক হয় না (back করে আবার সার্চ দিলে হয়)। (chip-এর সার্চ বইয়ের লিস্ট লোড হওয়ার পর চলবে)।
  - 🔎 কোড: lib/presentation/search/ui/new_search/new_search_page.dart:477 → lib/presentation/search/presenter/search_presenter.dart:1565 (`_applySearchScope` unawaited, `hadithBooks` ফাঁকা) → :324 · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে শুধু AI search চালু থাকলে (remote config) আর AI-তে যাওয়ার আগে scope Offline থাকলে

- [ ] **[Leading Zero Clears Entire Search Text]** - **Path:** Home -> Search -> Search box. বক্সে কিছু লেখা থাকা অবস্থায় cursor শুরুতে নিয়ে "0" টাইপ করলে, বা "0" দিয়ে শুরু এমন লেখা paste করলে পুরো লেখাটাই মুছে যায় (যেমন "123"-এর আগে 0 দিলে বক্স ফাঁকা)। বাংলা "০" দিয়ে শুরু করলে কিছুই আটকায় না। (শুধু শুরুর 0-টা বাদ যাবে, বাকি লেখা থাকবে; বাংলা/আরবি শূন্যেও একই নিয়ম)।
  - 🔎 কোড: lib/presentation/search/ui/new_search/widgets/new_search_field.dart:36 + lib/core/static/regex_patterns.dart:7 (`^(0).*` পুরো লাইন মেলে, deny তা মুছে দেয়) · প্যাটার্ন: তালিকার বাইরে (State / Logic, input) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে বিরল

### 📋 Search Results

- [ ] **[Grade Filter Ignored While Results Loading]** - **Path:** Home -> Search -> Search Results -> Grade Filter. রেজাল্ট লোড হওয়ার সময় (skeleton দেখা যাচ্ছে; ধীর নেট বা সব বইয়ে Offline সার্চ) Grade Filter খুলে কোনো grade টিক দিয়ে OK করলে নতুন করে সার্চ হয় না; রেজাল্ট আগের filter-এই আসে, অথচ sheet আবার খুললে grade টিক দেওয়া দেখায়। আবার OK চাপলেও কিছু হয় না, টিক তুলে আবার দিতে হয়। (লোডিং শেষে বদলানো filter দিয়ে সার্চ আবার চলবে, অথবা লোডিং-এর সময় filter বাটন বন্ধ থাকবে)।
  - 🔎 কোড: lib/presentation/search/presenter/search_presenter.dart:651 (`_isSearchInProgress` হলে চুপচাপ return) · lib/presentation/search/ui/search_page.dart:122 (লোডিং-এও বাটন চালু) · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে লোডিং-এর কয়েক সেকেন্ডের মধ্যে filter বদলালে

- [ ] **[Book Order Sort Only Within Each Page]** - **Path:** Home -> Search -> Search Results -> Sort -> Book Order. Online বা AI সার্চের রেজাল্টে "Book Order" ("By book, then hadith number.") বাছলে পুরো লিস্ট বই অনুযায়ী সাজে না; প্রতি ২০টা (AI-তে ৫০টা) রেজাল্টের ভেতরে আলাদা করে সাজে, তাই scroll করলে বইয়ের ক্রম বারবার শুরু থেকে আসে। Offline সার্চে পুরো লিস্টই সাজে। (verify করতে হবে)।
  - 🔎 কোড: lib/presentation/search/presenter/search_presenter.dart:1427 (ইচ্ছাকৃত, comment-এ বলা) · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময় (২০টার বেশি Online রেজাল্টে) · কাছাকাছি: AH-059 (আলাদা উপসর্গ, dropped)

- [ ] **[Offline Search Skips Later Books After 1000 Matches]** - **Path:** Home -> Search -> Where to Search: Offline -> Search. অনেক বই ডাউনলোড থাকলে খুব সাধারণ শব্দ (যেমন "নামাজ") Offline-এ সার্চ করলে প্রথম কয়েকটা বই থেকেই ১০০০টা মিল জমে গেলে বাকি বইগুলো আর খোঁজাই হয় না; "Best Match" শুধু ওই প্রথম বইগুলোর মধ্যে সাজায়, তাই পরের বইয়ের বেশি মিল থাকা হাদিস লিস্টে আসে না ("Total results found: 1000+" দেখায়)। (verify করতে হবে)।
  - 🔎 কোড: lib/domain/use_cases/book/search_downloaded_books.dart:89 · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে ১০০০+ মিল আসা সার্চে, কয়েকটা বড় বই ডাউনলোড থাকলে

- [ ] **[Sort Resets After Grade Filter Change]** - **Path:** Home -> Search -> Search Results -> Sort -> Book Order -> Grade Filter. "Book Order" বেছে তারপর Grade Filter বদলালে (বা "Try Again" চাপলে) নতুন রেজাল্ট আবার "Best Match"-এ চলে আসে; ইউজারের বাছা sort হারিয়ে যায়। (verify করতে হবে)।
  - 🔎 কোড: lib/presentation/search/presenter/search_presenter.dart:394, :506, :831 · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময়

- [ ] **[Search Failure Message Not Localized]** - **Path:** Home -> Search -> Where to Search: Offline -> Search -> Search Results. বাংলা বা অন্য যেকোনো ভাষায় Offline সার্চ ব্যর্থ হলে "সার্চ করা যায়নি" title-এর নিচের কারণটা ইংরেজিতে থাকে: "At least one book must be selected" বা "No downloaded books found. Please download books first."। (অ্যাপের ভাষায় দেখাবে)।
  - 🔎 কোড: lib/domain/use_cases/book/search_downloaded_books.dart:39, :60 (Exception-এর literal, `ErrorMessageHandlerImpl` সরাসরি দেখায়) · প্যাটার্ন: Localization (≈AH-009) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে উপরের দুই বাগের অবস্থায়, বা বাছা বইয়ের ডেটাবেজ না পাওয়া গেলে

- [ ] **[Grade Filter Close Button Applies Changes]** - **Path:** Home -> Search -> Search Results -> Grade Filter. Sheet-এর X বাটনের label "Cancel", কিন্তু grade টিক দিয়ে X চাপলে (বা বাইরে ট্যাপ করলে) বদলটা বাতিল হয় না; OK-র মতোই নতুন filter দিয়ে সার্চ আবার চলে। (verify করতে হবে)।
  - 🔎 কোড: lib/presentation/search/ui/search_result_grade_filter_bottom_sheet.dart:34, :149 · প্যাটার্ন: তালিকার বাইরে (State / Logic) · নিশ্চয়তা: কোডে নিশ্চিত, ইউজার দেখবে সবসময়

## আগে থেকে জানা (খোলা বাগ), কোডে যা পেলাম

- **AH-007** (Language Mismatch in Search History): এখনো আছে। history একটাই key-তে (`CacheKeys.searchHistories`) থাকে, ভাষা নেই, আর ভাষা বদলের সময় মোছা হয় না (lib/data/repositories/hadith_repository_impl.dart:593, search_presenter.dart:275)।
- **AH-058** (Irrelevant Grade Options in Filter): এখনো আছে। Grade Filter sheet সবসময় সব grade দেখায় (`_getAllGrades`, search_presenter.dart:259), বাছা বই বা পাওয়া রেজাল্ট অনুযায়ী ছাঁকে না।
- **AH-006** (Meaningless Popular Search Keywords): কোড থেকে বোঝা যায়নি। keyword এখন l10n থেকে আসে, তারিখ অনুযায়ী বদলায়; ফল আসে কিনা ডেটা দিয়ে হাতে দেখতে হবে (Offline scope + কম বই + grade filter-এ ফল শূন্য হওয়া সম্ভব)।
- **AH-018, AH-019, AH-198** (Arabic-এ card padding, Search বাটন আর chip-এর টেক্সট alignment): কোড থেকে বোঝা যায়নি। chip-এ আলাদা vertical offset-এর কোড আছে (search_suggestion_chip.dart), fix হয়েছে মনে হয়; Arabic আর iOS-এ হাতে যাচাই করে Notion-এ টিক দিন।
- **AH-107** (Subject-wise Search-এ download card): এই পরিধির বাইরে (Subject-wise Hadith-এর নিজের search), দেখা হয়নি।

## হাতে দেখুন (কোড পড়ে যাচাই করা যায়নি)

- অফলাইনে Online scope রেখে Select Books খোলা: catalogue না এলে পেজ loader-এ আটকে থাকে নাকি "Try Again" সহ বার্তা দেখায় (new_search_book_selection_page.dart; `booksLoaded` ব্যর্থ হলে false-ই থাকে)।
- সার্চ চলাকালে (ধীর নেট) back করে Settings থেকে ভাষা বদলানো, তারপর Search-এ ফেরা: Search বাটন loader-এ আটকে থাকে কিনা (`clearForLanguageChange` `isLoading` ফেরায় না; keyboard-এর search দিয়ে বের হওয়া যায়)।
- AI search (bn/en/id/ur ছাড়া অন্য ভাষায়, যেমন Arabic, German): AI card দেখায় কিনা আর সার্চে কী আসে; কোডে ভাষার কোনো guard নেই, `AiSearchConstants.supportedLanguages` কোথাও ব্যবহার হয়নি।
- Offline-এ ১০০০+ রেজাল্টের শেষে website banner: Arabic, German ইত্যাদি ভাষায় ihadis.com বাংলা পেজে খোলে (শুধু en/id/ur-এর আলাদা path আছে), আর বই/grade/Exact filter সাথে যায় না (≈AH-188)।
- ঠিক ১০০০টা রেজাল্টে App Bar-এ "1000+" কিন্তু উপরের card-এ "1000" (`>=` বনাম `>`); আর query যদি "You searched for ( … )" বাক্যের কোনো শব্দ হয় (যেমন "for", "আপনি") তাহলে সবুজ রং ভুল শব্দে পড়ে।
- Popular Search chip ট্যাপ করলে বাছা method (Exact / AI) নিজে থেকে বদলে যায়; ইচ্ছাকৃত মনে হয়, তবে ইউজারের চোখে ঠিক লাগে কিনা দেখুন।
- Grade Filter sheet-এ সব grade একটা একটা করে টিক দিলে grade ছাড়া হাদিস বাদ পড়ে কিনা (Search পেজের Select Grades-এ "সব" মানে filter নেই, sheet-এ তা নয়)।
- Online রেজাল্টে লিস্ট লোড হতে থাকা অবস্থায় bookmark করা: icon ঠিক বদলায় কিনা, লোড হওয়া পাতা হারায় কিনা (`updateHadithListWithBookmark` পুরোনো state-এর উপর লেখে)।
- ডাউনলোড করা কোনো বইয়ের ডেটাবেজ নষ্ট হলে Offline সার্চ error না দেখিয়ে "No results" দেখায় (search_downloaded_books.dart:171, error গিলে ফেলে)।
- চোখে দেখার জিনিস, কোডে ধরা যায় না: dark mode, tablet/landscape layout, Arabic/Urdu-তে chip ও button alignment, skeleton বনাম আসল card, highlight-এর রং।
