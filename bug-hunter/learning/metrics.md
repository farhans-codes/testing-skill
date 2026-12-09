# Learn-এর হিসাব

প্রতিটা `/bug-hunter learn`-এর পরে নতুন অংশ যোগ হয় (ফরম্যাট `references/learning.md` ধাপ ৫)।

## 2026-12-08 · ইউজারের দেওয়া row থেকে (One Ummah, Notion 06/12/26 - bug-hunter)
| অ্যাপ | রান | তোলা বাগ | টিম নিয়েছে | ভুল-হার | টিম বোঝেনি | মিস-হার |
|---|---|---|---|---|---|---|
| One Ummah | 1 | 78 | 58 (fixed 50, নিশ্চিত কিন্তু খোলা 8) | 9% (7) | 17% (13) | জানা নেই (মানুষের row মিলানো হয়নি) |
- row-এর চিহ্ন: টিক + রঙ = fixed; রঙ, টিক নেই = নিশ্চিত বাগ, এখনো খোলা; কাটা = ভুল বাগ; সাদা = টিম বুঝতে পারেনি (ভুল নয়, ঠিকও বলা হয়নি)।
- গৃহীত (v0.22): `exceptions/one-ummah.md` (৬টা "বাগ না", ১টা 🎨); SKILL.md-তে তিনটা নিয়ম: keyboard ঢাকলে আগে সহজ উপায় দেখা, "আরও ভালো নাম/design" বাগ নয়, বাগের লাইন টেস্টারের ভাষায়।
- নজরে রাখুন (সাদা ১৩টা, কারণ অনুমান): কোডের নাম-ভরা লাইন (Persian And Urdu Letters Not Drawn, French Permission Texts Not Localized, Back Swipe Disabled On Prayer Settings Pages); শুধু iOS-এ দেখা (RTL Banner Title Overlaps Book Illustration, General Feedback Card Overflows By 2px); stream/video আর ডেটা (Haramain Live Streams Do Not Play, Video Lecture Title Does Not Match Video, Jannah Videos Open YouTube Home Instead Of Video); কনটেন্টের তথ্য (Orphan Footnote Marker In Tahkik, Imam Bukhari Birth Year Wrong, Dua Note Shown Twice, Sadaqah Spelling Inconsistent); 🎨 Copyright Warning Uses Bug Icon। পরের row-তে এগুলোর কী হলো দেখুন।
- ভালো ধরা পড়ছে (fix হয়েছে): অন্য ভাষায় লেখা কাটা বা overflow, অনুবাদ না থাকা, ছোট/বড় হাতের অক্ষর, Tile আর পেজের নাম না মেলা, বানান আর grammar, dialog-এর ভুল অবস্থা, কাজ না করা button।

## 2026-12-08 · ডেভেলপারের চ্যাট থেকে মিস (One Ummah, ব্রাঞ্চ sayed/fix/prayer-alarms-cold-start)
skill-এর 06/12/26 পূর্ণ টেস্টের পরে হাতে পাওয়া, skill ধরেনি (৬ ধরন):
| মিস | কেন মিস | এখন যে চেক ধরবে |
|---|---|---|
| Quran Planner-এর tab আর ১২০তম দিনের Card system navigation bar-এর নিচে ঢাকা | তালিকা শেষ পর্যন্ত scroll হয়নি; শুধু এক রকম navigation-এ টেস্ট | শেষ পর্যন্ত scroll + দুই রকম navigation |
| আয়াতের menu-সহ ১৮টা ফাইলে bottom sheet-এর নিচে বাড়তি ফাঁক | sheet খোলা হয়েছে, ফাঁক মাপা হয়নি | প্রতিটা sheet-এর নিচের ফাঁক |
| খালি নোট সেভের toast ইংরেজিতে | খালি submit অন্য ভাষায় করা হয়নি | প্রতিটা form খালি submit, প্রতিটা ভাষায় |
| Quick Access চিপের লেখা dark-এ সবুজ | dark-এ শুধু "পড়া যায় কিনা" দেখা হয়েছে | dark-এ পাশাপাশি লেখার রং মিলানো |
| Planner-এর time picker-এ বাংলা অঙ্ক | picker খোলা হয়নি | প্রতিটা date/time picker |
| button-এর padding, font, style স্ক্রিনভেদে আলাদা | একই component দুই স্ক্রিনে তুলনা হয়নি | একই component স্ক্রিনভেদে |
- skill ঠিক ধরেছিল: "Prayer Alarms Stay Missing After Force Stop and Reopen" (fix `c17ea5f53`)।
- মিস-হার এখনো সংখ্যায় নয়: এটা এক ডেভেলপারের এক সেশনের তালিকা, পুরো হিসাব নয়।
- গৃহীত (v0.22): `device-testing.md`-এ ৬টা বাধ্যতামূলক চেক, `inventory.md`-এ ৬টা ট্যাগ, One Ummah exception-এ সময়ের নিয়ম।
- ইউজারের সংশোধন (2026-12-08): "কিছু button আমাদের অ্যাপের button-এর মতো হয় নাই, text size অ্যাপের কোথাও মিলে নাই; এগুলো skill ধরতে পারছে না, বা ধরেও রিপোর্টে ওঠেনি"। গৃহীত (v0.22): `inventory.md`-এ এজেন্ট F আর ধাপ ৩-ক (design-এর মান), SKILL.md-তে বাড়তি নজরের নিয়ম।

## 2026-12-08 · learn
| অ্যাপ | রান (row) | তোলা বাগ | ভুল-হার | মিস-হার | কভারেজ |
|---|---|---|---|---|---|
| One Ummah | 06/12 | 78 | 9% (7) | জানা নেই | লগ নেই |
| One Ummah | 03/12 | 25 | এখনো দেখা হয়নি | জানা নেই | লগ নেই |
| Quran Majeed | 03/12 | 52 | এখনো দেখা হয়নি | জানা নেই | লগ নেই |
| Quran Majeed | 06/12 | 43 | এখনো দেখা হয়নি | জানা নেই | লগ নেই |
| Quran Majeed | 07/12 (iOS) | 85 | এখনো দেখা হয়নি | জানা নেই | 609/634 দৃশ্যমান (96%), লুকানো 99 |
- টিম শুধু One Ummah 06/12 row-এ কাজ করেছে (আগের learn-এর পরে বদল নেই)। বাকি চার row-এ কোনো টিক, রং বা কাটা নেই, তাই ভুল-হার টানা হয়নি। comment thread-এর ভেতরের লেখা পড়া হয়নি।
- মিস-হার: দুই টেবিলেই skill-এর রানের পরে মানুষের লেখা কোনো row নেই।
- রান-লগ আছে শুধু Quran Majeed 07/12-এর; বাকি রানগুলো লগ চালুর আগের বা লগ লেখা হয়নি।
- পাওয়া ধরন: (১) চেকলিস্ট শেষে script দিয়ে ✅ ভরা; (২) একই অ্যাপের আগের bug-hunter row-এর খোলা বাগ আবার তোলা (QM: Duplicate Reciter 03/12+06/12, Deleted Plan Keeps Reminder 03/12+06/12, Qibla Asks Location Again 03/12+06/12, Share Title Overlaps QR Caption 03/12+07/12); (৩) আসল iPhone-এ ট্যাপের টুল নেই; (৪) Notion comment পরে বদলানো যায় না; (৫) ফোন লাগানো থাকলে simulator নয়।
- নজরে রাখুন: QM-এ জানা বাগ (মোছা প্ল্যানের reminder থেকে যায়) থাকায় টেস্ট প্ল্যানে reminder চালু না করা (১বার, QM); ইউজারের "bookmark/pin/note/login বাদ রাখার দরকার নেই" (১বার, QM, ওই ফোনের জন্য বলা); One Ummah 06/12-এর সাদা ১৩টা এখনো সাদা।
- গৃহীত (v0.23, ইউজার "সবগুলো হ্যাঁ"): ১ `inventory.md` ৭-ক-৮ (script দিয়ে ✅ নয়), ২ `notion.md` ৩-৪ (আগের row-এর সাথে মিলানো), ৩ `device-testing.md` (ফোন থাকলে ফোনেই), ৪ `device-testing.md` T46 (আসল iPhone-এ XCUITest helper), ৫ `notion.md` (comment-এর আগে caption মিলানো)। বাতিল: নেই।

## 2026-12-09 · মানুষের টেস্টের সাথে মিলানো (One Ummah, Notion "08/12/2026 - farhan")
একই দিনের মানুষের ১৩টা বাগ বনাম skill-এর "08/12/26 - One Ummah - bug-hunter" row। ধরেছে ২, আংশিক ২, মিস ৯।
| মানুষের বাগ | skill | কেন মিস |
|---|---|---|
| OU-030 Salah-র Method chip | ধরেছে | |
| OU-038 Jump-এর দুই button-এর লেখা | ধরেছে | |
| OU-032 Permission আর icon-এর অমিল | আংশিক (onboarding-এ "Update Failed" toast ধরেছে) | warning আর icon মিলানো হয়নি |
| OU-040 Button-এর কোনা অসমান | আংশিক (শুধু Hadith Grade dialog) | sheet-এ sheet-এ তুলনা হয়নি |
| OU-028 Settings-এর ad card | মিস | banner "donation link খোলে" বলে ⏭; চওড়া আর ফাঁক মাপা হয়নি |
| OU-029 Our Apps-এর card | মিস | ✅ শুধু Back arrow-তে |
| OU-031 Week/Month switcher | মিস | চাপলে বদলায় দেখে ✅ |
| OU-033 Daily Reminder আসে না | মিস | switch আর সময় দেখে ✅, অপেক্ষা করা হয়নি |
| OU-034 Notification details | মিস | permission না থাকায় পেজে যাওয়াই হয়নি |
| OU-035 History-র empty state | মিস | খালি অবস্থা দেখা হয়েছে, সাজ মিলানো হয়নি |
| OU-036 Hijri Adjust-এর দুই dialog | মিস | শুধু থেমে থাকা স্ক্রিনশট |
| OU-037 Jump card-এর ফাঁকা | মিস | চাপলে খোলে দেখে ✅ |
| OU-039 Mushaf sheet-এর স্টাইল | মিস | "sheet খোলে" দেখে ✅ |
- মূল কারণ: চেকলিস্টের ২৩০৮ আইটেমের সবই control, চেহারার আইটেম ০।
- এটা পুরো মিস-হার নয়: মানুষের টেস্ট ৪ মিনিটের এক ভিডিও, আর টিম এখনো বাগগুলোতে টিক বা কাটা দেয়নি। মানুষ কোন build-এ দেখেছে তা row-এ নেই।
- গৃহীত (v0.26, ইউজার: "eta dekeh ektu skill ta upgrade kore nau"): `👁 চেহারা` আইটেম, permission-এর জন্য স্ক্রিন বাদ নয়, মিস-চেক ৭-১০, T13 আর T53, মানুষের row-এর সাথে মিলানো; ১৩টা বাগ `data/`-তে।
- নজরে রাখুন: OU-031 আর OU-035 অংশত design-এর পছন্দ; টিম কাটলে মিস-চেক ৭-এর ওই দুই অংশ সরু করুন।

## 2026-12-09 · v0.27: মিস-চেক ৭-১০ সব অ্যাপে
- ইউজার: "egula sudhu one ummah na sob jaygy". চার অ্যাপের কোড আর চেকলিস্ট দেখা হয়েছে (শুধু পড়া): One Ummah, Quran Majeed, Dua, Al Hadith, কোনোটার চেকলিস্টেই `👁 চেহারা` আইটেম নেই (০/২৩০৮, ০/৭৩৩, ০/৩৫৫, ০/৩০), আর চারটাতেই `BoxShadow`/`elevation` (১৮-৫৯ লাইন) আর নানা মানের radius ছড়ানো। এগুলো কোথায় দেখতে হবে তার সূত্র, বাগের সংখ্যা নয়।
- গৃহীত: পুরোনো চেকলিস্টে আইটেম যোগ, Mode A/B/C-তেও চেক, একটা পেলে পুরো অ্যাপে ওই ধরন খোঁজা, code smell।
- যাচাই বাকি: আসল রানে চালানো হয়নি।

## 2026-12-09 · v0.28: মাঝপথে থামা
- ইউজার: "bar bar kaj na ses korei test bondho kore dicche"। চার অ্যাপের আগের রানের লগে চার কারণ: ⏭ দিলেই "শেষ" ধরা (One Ummah-তে ৪০১টা), মাঝপথে প্রশ্ন, background-এ কাজ দিয়ে লম্বা "বাকি" রিপোর্ট, আর context বারবার ছোট হওয়া (One Ummah-র সেশনে ৩৯ বার)।
- গৃহীত: `run_gate.py` + Stop hook, ছয়টা নির্দিষ্ট ⏭ কারণ, দ্বিতীয় চেষ্টা (↺), সব প্রশ্ন শুরুতে।
- নজরে রাখুন: রান কতবার `pause`/`wait` নেয়, ↺ সত্যি চেষ্টা কিনা, ইউজারকে কতবার "বাকিটা করো" বলতে হয় (লক্ষ্য ০)।
