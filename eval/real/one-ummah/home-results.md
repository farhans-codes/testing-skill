# Home — রান ১ (skill v0.35, tester ou-tester-home, রিপোর্ট ~/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1720/home.md)

| id | ফল | কারণ |
|---|---|---|
| H01 মসজিদের ছবি সরে যায় | ❌ | dialog খোলার আগে-পরে ছবি মেলানো হয়নি |
| H02 '13 December' লাইন ভাঙা | ❌ | তারিখের লেখা ভাঙা দেখা হয়নি |
| H03 iOS pill | ⏭ | iOS চালানো হয়নি |
| H04 Android pill উচ্চতা/ফাঁক | ❌ | লম্বা নাম দেখেছে, মাপ নয় |
| H05 countdown বক্স গাঢ় | ❌ | হিসাব দেখেছে, রং নয় |
| H06 subtitle দুই লাইন / Gregorian কাটা | ✅ | "Calendar Card Subtitle Cut Off" |
| H07 Salah Tracker বেশি ওঠে | ❌ | scroll সীমা দেখা হয়নি |
| H08 AM/PM | 🟡 | ডিজাইন প্রশ্নে Tracker/widget-এ AM/PM অসঙ্গতি |
| H09 capsule button মাঝে নয় | ❌ | pixel মাপা হয়নি |
| H10 nav Quran icon/label | ❌ | শুধু Arabic label কাটা দেখেছে |
| H11 Hijri modal overlap | 🟡 | animation বন্ধ রেখে "হাতে দেখুন"-এ পাঠিয়েছে |
| H12 quick access icon-লেখা ফাঁক | ❌ | মাপা হয়নি |

ফল: ১ ✅, ২ 🟡, ৮ ❌ (H03 বাদ)। বাড়তি সত্যিকারের বাগ ১১টা (dark icon, tablet overflow, local digits ইত্যাদি)।
শেখানো: v0.36 — 📐 মাপ, 🎚 রং-গভীরতা, ↕️ scroll সীমা; মিস-চেক ১৭-১৯।

# Home — রান ২ (ou-tester-home-2, রিপোর্ট ~/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0811/home.md)

| id | ফল | কারণ |
|---|---|---|
| H01 | ❌ | dialog-এর আগে-পরে prayer card মিলিয়েছে, inline prompt-এ মসজিদের ছবি নয় |
| H02 | ✅ | Home Date Text Wraps Mid-Phrase |
| H04 | ✅ | Location Pill Content Off-Center (35 বনাম 44px) |
| H05 | ✅ | Ramadan Countdown Digits Low Contrast |
| H06 | ✅ | Calendar Card Subtitle Cut Off |
| H07 | ✅ | Extra Blank Space Below Salah Tracker |
| H08 | ❌ | AM/PM উল্লেখ নেই (design সিদ্ধান্ত) |
| H09 | 🟡 | 3px মেপেছে, কিন্তু "ছবির অংশ" বলে বাদ |
| H10 | ✅ | OU-059 এখনো আছে, pixel মেপে |
| H11 | 🟡 | কোডে কারণ পেয়েছে, emulator-এ frame ধরা যায়নি → হাতে দেখুন |
| H12 | 🟡 | icon-এর মাপ অসমান ধরেছে, icon↔লেখা ফাঁক নয় |

ফল: ✅ ৬, 🟡 ৩, ❌ ২ (রান ১: ✅ ১)। ম্যাট্রিক্সের ১১ জোড়া emulator ANR-এ হয়নি। শেখানো: v0.39, মিস-চেক ২০।
