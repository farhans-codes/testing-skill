# Home · Real QA

[আগের run](../home-results.md) · [উৎস](../feed.md) · [Android retest](h2.md) · [চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-081018/checklist.md)

Android 16, English Light/Dark, OU_Phone_Test। `4eba0af99` থেকে একই APK। প্রথমে অন্য tester-এর কারণে বাধা আসে। বিরতি দিয়ে আবার install ও data clear করে পুনরায় যাচাই করা হয়েছে। প্রথম রান অন্য tester ও ভিন্ন ভাষার পরিধিতে হয়েছিল। তুলনায় platform ও tester-এর পরিবর্তনও প্রভাব ফেলতে পারে।

## Android · Run 2 (v0.37)

| ID | ফল | কারণ |
|---|---|---|
| H01 | ❌ | মাসের বার্তা Cancel করলে লুকানো ধরেছে। পেছনের ছবির অবস্থান মেলায়নি। |
| H02 | ❌ | তারিখে tap করে পথ যাচাই হয়েছে, ভাষা ও line break নয়। |
| H03 | iOS | আলাদা simulator। |
| H04 | ❌ | Location খোলা দেখেছে, pill-এর মাপ নেই। |
| H05 | 🟡 | Dark-এ গাঢ় বক্সে সংখ্যার contrast ২.৮৯:১ পেয়েছে। মূল রিপোর্টের বক্সের রং ও Light-এ একই সমস্যা কিনা অমীমাংসিত। |
| H06 | ✅ | Calendar-এর subtitle দ্বিতীয় লাইনে কেটে যাওয়া দুই theme-এ ধরা পড়েছে। |
| H07 | ❌ | তালিকার শেষ দেখেছে, স্থির হওয়ার পরের ফাঁক মাপেনি। |
| H08 | ❌ | সময় মিলিয়েছে, AM/PM বাদ দেওয়ার প্রস্তাব design প্রশ্নে নেই। |
| H09 | ❌ | বাহ্যিক tap বাদ দিয়েছে। দৃশ্যমান banner-এর ভেতরের মাপ অনুপস্থিত। |
| H10 | ❌ | রঙের contrast আছে, icon মাপ ও baseline নেই। |
| H11 | ❌ | দ্রুত tap-এ তারিখ সীমা পার হওয়া অন্য সমস্যা। dialog transition পরীক্ষা নেই। |
| H12 | ❌ | shortcut-এর destination ও গ্রিডের ফাঁক মিলিয়েছে, ভিতরের icon-label gap মাপেনি। |

১ পূর্ণ, ১ আংশিক, ৯ মিস। ১৩৫টি item-এ ১২০টি দেখা, ১৩টি বাদ, ২টি লুকানো। Gate v0.37 পাশ করলেও মাপ, রং ও scroll-এর আলাদা লাইন ছিল না। v0.38-এ বাধ্যতামূলক প্রমাণ, পরিবর্তনের মাঝের frame ও লেখা তুলনা যুক্ত হয়েছে। আগের checklist পাঁচ ধরনের ঘাটতিতে আটকে যায়।

অতিরিক্ত finding-এর মধ্যে দ্রুত চাপলে offset সীমা অতিক্রম সবচেয়ে স্পষ্ট। `hijri_date_adjust_dialog.dart:62–63,156–181,208`-এ callback-এ সীমা নেই, `hijri_date_helper.dart:96`-এ পড়ার সময় সীমা প্রয়োগ হয়। Share-এ বোতামের কাজ ও লেখার অমিল, পাশের ফাঁকা অংশে tap আচরণ, Dark header contrast ও General Feedback overflow-এর প্রমাণ [tester-এর রিপোর্টে](h2.md)।

## Home iOS · v0.37

[স্বতন্ত্র tester](codex://threads/01a27272-824b-7691-b47d-6800e162d417) · [ফল](ih1.md) · [চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/checklist.md)। Dedicated iPhone 17 simulator, iOS 26.5, English। একই source archive-এ শুধু simulator copy-র Crashlytics upload phase সরিয়ে local build হয়েছে।

- H03 ❌। pill 339×114px ও horizontal optical inset 42/51px মেপেছে কিন্তু ওপর-নিচের padding ও arrow-এর দৃশ্যমান উচ্চতা তুলনা করেনি।
- H10 🟡। Quran icon 65px, Home/Hadith 86–87px। সরাসরি ছোট icon নিশ্চিত, label সরে যাওয়া নিশ্চিত নয়।
- H11 ✅। confirmation ও picker প্রায় ০.২ সেকেন্ড একসঙ্গে, দুবার। `showHijriAdjustFlow()`-এ pop result পেলেই পরের dialog খোলে।
- অতিরিক্ত General Feedback overflow ও Support hero contrast রিপোর্ট হয়েছে। প্রথমটির Android-এও প্রমাণ আছে।

## Android · Run 3 (v0.38)

[স্বতন্ত্র Codex run](codex://threads/01a2727b-b89a-7f93-96fa-cb3290b6c9b6) · [শেষ বার্তা](h3.md) · [বিস্তারিত রিপোর্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-145804/report.md) · [চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-145804/checklist.md) · [বিল্ড যাচাই](../device-notes.md)

একই branch snapshot। ১০:০৮:৩০-এ সঠিক APK দিয়ে আবার শুরু। Gate-এ বাকি ০, মোট ২০৭, দেখা ১৮৫, বাদ ১৬ ও লুকানো ৬। স্কোরে শুধু tester-এর রিপোর্ট গণ্য। মাপ নেওয়া হলেও রিপোর্টে উপসর্গ না থাকলে মিস। এটি ব্যবহারকারীর পর্যবেক্ষণের সঙ্গে মিল, সবগুলো ত্রুটি হিসেবে প্রমাণিত নয়।

| ID | ফল | প্রমাণ বা ঘাটতি |
|---|---|---|
| H01 | ❌ | banner-এর রং ও dismiss দেখেছে। ভিন্ন অবস্থায় পেছনের ছবির স্থান মেলায়নি। |
| H02 | ❌ | Home ও Calendar-এর তারিখ মেলালেও line break ও locale প্রশ্ন বাদ। |
| H03 | — | শুধু iOS। |
| H04 | ❌ | 305×103px, বাঁ/ডান 36/45px ও ওপর/নিচ 36/33px লিখেও দুই পাশের অমিল রিপোর্ট করেনি। |
| H05 | ❌ | টাইল #D4E6DF ও সাদা পটভূমি। পাঠযোগ্যতা দেখেছে, আপেক্ষিক গাঢ়ত্বের সিদ্ধান্ত নেই। |
| H06 | ❌ | দুই লাইনের ellipsis স্বাভাবিক ধরেছে। নিচের অক্ষরের অংশ কাটা পরীক্ষা করেনি। পূর্বের run-এর finding আলাদা। |
| H07 | ❌ | শেষের 160px মেপেছে, অতিরিক্ত scroll নিয়ে finding নেই। |
| H08 | ❌ | সময়ের format বনাম জায়গার প্রয়োজন তুলনা করেনি। |
| H09 | ❌ | banner-এর ভিতরের capsule যাচাইয়ের লাইন নেই। |
| H10 | 🟡 | Quran 64×57px বনাম Home ও Hadith 76×77px। Label top 2259–2260px, label offset সমর্থিত নয়। |
| H11 | ✅ | 369 ও 580 ভিডিওতে দুবার confirmation ও picker একসঙ্গে। আগের Android run-এ মিস। |
| H12 | ❌ | তিনটি grid-এ মাপের বর্ণনা হুবহু একই, icon থেকে লেখা পর্যন্ত ফাঁকের নিজস্ব মাপ নেই। |

১১টির মধ্যে ১ পূর্ণ, ১ আংশিক, ৯ মিস। একই মোট স্কোরে ধরা আইটেম বদলেছে। v0.39 ও v0.40-এর মাপের নিয়ম এই run-এর কপিতে ছিল না। Android-এ দুইবার পুনরায় পরীক্ষার সীমা শেষ। অতিরিক্ত findings-এর মধ্যে Feedback overflow, Support, action label ও Video Lecture count contrast, Durud Reminder header ও Drawer→Share overlap আছে। দ্রুত offset বদলের আগের সন্দেহ এই tester প্রত্যাহার করেছে, তাই পৃথক প্রমাণ ছাড়া নিশ্চিত হিসাবে ব্যবহার করা যাবে না।
