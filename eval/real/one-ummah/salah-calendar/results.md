
## [Codex p1](codex://threads/01a27330-8321-7321-8c27-be39ae17aef6) · [ফল](p1.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-1215/checklist.md)

v0.43 · দেখা ২০২, লুকানো ২। ১ পূর্ণ, ১ আংশিক, ৩ মিস। P03 শুধু iOS।

- P01 🟡। S47-এ লম্বা method একাই সংকুচিত, 198px অব্যবহৃত। পাশাপাশি দীর্ঘ স্থানসহ layout ভাঙা প্রমাণিত নয়।
- P02 ❌। W5-এ tab মেপেছে, বিকল্প নির্বাচনগুচ্ছের তুলনা নেই। salat_progress_report.dart-এ নিজস্ব switcher থাকায় design প্রশ্ন হিসেবে বিচার্য।
- P04 ✅। S64 ও D2-এ একই ধরনের সময়ে AM/PM ব্যবহারের পার্থক্য।
- P05 ❌। S45-এ তথ্য সমান পেলেও অক্ষরের উচ্চতা মেলায়নি।
- P06 ❌। C5-এ আঞ্চলিক তারিখ উপস্থিত। প্রয়োজন বিষয়ে প্রশ্ন ওঠেনি। islamic_calendar_date_header.dart:161-এ showBengaliDate দ্বারা নিয়ন্ত্রিত।

আলাদা আটটি finding-এর মধ্যে দ্রুত save ও unmark-এ ভুল রেকর্ড, অন্য দিনের সময়, navigation overlap, তারিখ adjustment ও দিনের সংখ্যা উল্লেখযোগ্য। v0.44-এ জোড়া দীর্ঘ তথ্য, নির্বাচন পদ্ধতি ও সমতুল্য শিরোনামের তুলনা যোগ হয়েছে।

## [Codex p2](codex://threads/01a2734e-763f-7f23-8f59-ee5051b301a5) · [ফল](p2.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-1247/checklist.md)

v0.44 · দেখা ১৮৯, লুকানো ৪। ০ পূর্ণ, ১ আংশিক, ৪ মিস। P03 শুধু iOS।

- P01 🟡। Method সংকুচিত D2। location_calculation_row.dart:42,53,104–108,158–162-এ উভয়টি Flexible ও ellipsis। একসঙ্গে দীর্ঘ মানে overflow প্রতিষ্ঠিত নয়।
- P02 ❌। নির্বাচন কাজ করে, বিকল্প নকশার প্রশ্ন আসেনি।
- P04 ❌। Home বনাম Salah D1 অন্য জোড়া। Calendar অনুপস্থিত।
- P05 ❌। Calendar 27px, অন্যটির তুল্য মাপ নেই।
- P06 ❌। আঞ্চলিক তারিখের দৃশ্যমানতা লিখেছে, উদ্দেশ্য যাচাই হয়নি।

দ্রুত Save, bulk action, পুরোনো তারিখ, অসম্ভব দিন ও কম contrast রিপোর্ট হয়েছে। v0.45-এ সমতুল্য তথ্যের জোড়া ও সিদ্ধান্তের আলাদা gate।

## [Codex p3](codex://threads/01a2738a-1e94-7ba2-b6a7-64f166ac40a2) · [ফল](p3.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-135252/checklist.md)

v0.45 · ২৩০টির মধ্যে দেখা ২২৪, লুকানো ৬। ২ পূর্ণ, ২ আংশিক, ১ মিস। P03 iOS অপেক্ষমাণ।

- P01 🟡। দীর্ঘ Method-এর ellipsis আছে। Dhaka সংক্ষিপ্ত। দীর্ঘ শহর বাছা গন্তব্যের ভেতরে হওয়ায় বাদ গেছে। layout ভাঙা প্রমাণিত নয়।
- P02 ❌। Week/Month একই pill-এ সক্রিয় লেখা মিলেছে, পৃথক button নিয়ে ব্যবহারকারীর design প্রশ্ন নেই।
- P04 ✅। D1 ও range comparison-এ Salah 267px বনাম Calendar 427px AM/PM সহ।
- P05 🟡। 47→39px ও secondary 39→27px মেপেছে। D1-এ লাইনভাগ ও বছর নিয়ে প্রশ্ন, size নিয়ে নয়। পৃথক contrast finding-কে পূর্ণ মিল ধরা হয়নি।
- P06 ✅। Dhaka নির্বাচনে English-এ আঞ্চলিক তারিখ দেখানো থাকবে কি না D1-এ প্রশ্ন।

দ্বিতীয় retest শেষ। v0.45-এ P04 ফিরেছে এবং P06 প্রথম ধরা পড়েছে। দশটি আলাদা finding-এর বিস্তারিত p3.md-তে।
