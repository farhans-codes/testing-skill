bug-hunter v0.37 · One Ummah 4.0.0 (1) · Home QA সম্পন্ন।

চারটি স্বতন্ত্র finding:

- [ ] **[Hijri Adjustment Dialogs Overlap]** — **Path:** Home → Hijri Info → Adjust। Light mode-এ প্রায় ০.২ সেকেন্ড confirmation ও picker একসঙ্গে দেখা যায়; ২/২ বার পুনরুৎপাদিত।
  - 🔧 `hijri_date_helper.dart` → `showHijriAdjustFlow()`। [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/screenshots/home-01-hijri-overlap.jpg)

- [ ] 🎨 **[Quran Navigation Icon Appears Smaller]** — **Path:** Home। Quran icon-এর দৃশ্যমান উচ্চতা ৬৫px, পাশের Home/Hadith প্রায় ৮৭px।
  - 🔧 `home_bottom_nav_bar.dart` → `_buildNavItem()` এবং Quran SVG artwork। [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/screenshots/home-02-nav-icon.jpg)

- [ ] **[General Feedback Card Overflows]** — **Path:** Home → Drawer → Feedback। English Light/Dark দুটোতেই General Feedback card-এ ২px overflow দেখা যায়।
  - 🔧 `report_compact_layout.dart` → `_CategorySection.build()`; `ReportCategoryCard.build()`। [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/screenshots/home-03-feedback-overflow.jpg)

- [ ] **[Sadaqah Hero Text Loses Contrast]** — **Path:** Home → Support। Dark mode-এ “Sadaqah Jariyah” লেখার contrast ২.২৫৫:১।
  - 🔧 `support_us_content_sections.dart` → `SupportUsHeroSection.build()`। [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/screenshots/home-04-support-contrast.jpg)

[পূর্ণ রিপোর্ট ও design প্রশ্ন](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/home.md) · [Checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/checklist.md) · [Gate ফল](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-0848/gate.txt)

Gate: **২০৯ item—দেখা ১৫২, বাদ ১৮, লুকানো ৩৯, pending ০।** Midnight boundary ও অনুপস্থিত remote UI যাচাই হয়নি।

অ্যাপকে Get Started অবস্থায় ফিরিয়েছি; system Light ও text size `large` আছে। Clipboard-এর আগের মান ফেরানো যায়নি। Source/test/skill/git পরিবর্তন বা stage/commit করিনি।
