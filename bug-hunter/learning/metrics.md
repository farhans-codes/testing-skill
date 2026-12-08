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
