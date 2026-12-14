Bug Hunter v0.33

**Ruqyah Full Test সম্পন্ন। ৯টি স্বতন্ত্র বাগ পাওয়া গেছে।** সবগুলোই কোড ও এমুলেটরে যাচাই করেছি। সঙ্গে ২২টি চিহ্নিত স্ক্রিনশট রয়েছে।

| পরীক্ষার ফলাফল | সংখ্যা |
|---|---:|
| মোট চেক | ১০৫ |
| ✅ সফল | ৮১ |
| 🐞 সমস্যা পাওয়া চেক | ১৫ |
| ⏭ নিরাপত্তার কারণে বাদ | ৩ |
| 🙈 অনুপস্থিত বা নিষ্ক্রিয় | ৬ |
| অসম্পূর্ণ | ০ |

**Run Gate — বাকি নেই।**

## পাওয়া বাগগুলো

### ১. ফন্টের মাপ পরিবর্তন কাজ করে না

```markdown
- [ ] **[Font Size Sliders Do Not Resize Ruqyah Text]** - **Path:** Home -> Ruqyah -> Introduction to Ruqyah -> What is Ruqyah? -> Change Font Size. Arabic Font Size ২৪ থেকে ৪০ আর Translation Font Size ১৮ থেকে ২৮ করলেও আরবি ও অনুবাদের লেখা আগের মাপেই থাকে। শিট বন্ধ করলেও লেখা বড় হয় না।
```

🔧 `lib/features/ruqyah/presentation/ui/ruqyah_details_page.dart` → `RuqyahDetailsPage._buildBody()`

### ২. ব্যাকগ্রাউন্ডে অডিও বন্ধ হয় না

```markdown
- [ ] **[Ruqyah Keeps Playing With Pause Audio on Background Enabled]** - **Path:** Settings -> Audio Settings -> Pause Audio on Background ON -> Home -> Ruqyah -> Listen Ruqyah Audio -> Medium Ruqyah -> Play -> Android Home. অ্যাপ ব্যাকগ্রাউন্ডে গেলেও অডিও থামে না। ফিরে এলে টাইমার এগিয়ে থাকে।
```

🔧 `lib/core/mixins/audio_lifecycle_mixin.dart` → `shouldPauseAudioForLifecycle()` ও `AudioLifecycleMixin.didChangeAppLifecycleState()`

### ৩. বদনজরের একই নামে দুটি বিষয়

```markdown
- [ ] **[🗄️ Duplicate Evil Eye Topic Opens an Empty List]** - **Path:** Home -> Ruqyah -> রুকিয়াহ সম্পর্কিত ভিডিওসমূহ -> বদনজর. বাংলায় ৩ ও ৬ নম্বরে একই নামে “বদনজর” আছে। সার্চ খালি রেখে ৩ নম্বরে ঢুকলে “কোনো ভিডিও নেই” আসে। অথচ ৬ নম্বরটায় ভিডিও আছে।
```

🔧 `lib/features/videos/presentation/ui/video_page.dart` → `_VideoPageState._loadRuqyahTopic()`

🔧 `lib/core/services/database/app_database.dart` → `AppDatabase.getRuqyahVideosBySubcategory()`

### ৪. সাবক্যাটাগরির সংখ্যা একটি বেশি

```markdown
- [ ] **[Ruqyah Subcategory Count Is One Too High]** - **Path:** Home -> Ruqyah -> Instant Ruqyah. কার্ডে ৪টি সাবক্যাটাগরি দেখাচ্ছে। ভেতরে Brief, Medium আর Long মিলিয়ে ৩টি। কার্ডেও ৩ দেখানোর কথা।
```

🔧 `lib/features/home/presentation/ui/widgets/ruqyah_categories_widget.dart` → `_RuqyahCategoriesWidgetState._buildCategoryCard()`

### ৫. সার্চ করলে Clear বাটন অদৃশ্য হয়

```markdown
- [ ] **[Clear Button Disappears While Typing]** - **Path:** Home -> Ruqyah -> Instant Ruqyah -> Search by Section Name. ফোনে খালি সার্চ বক্সে × আছে। Brief লিখলেই × চলে যায়। এক ট্যাপে সার্চ মুছতে পারি না।
```

🔧 `lib/features/ruqyah/presentation/ui/widgets/ruqyah_subcategory_body_widget.dart` → `RuqyahSubcategoryBodyWidget._buildCompactBody()`

### ৬. দুই লাইনের ক্যাটাগরি কার্ডে Overflow

```markdown
- [ ] **[Two-Line Ruqyah Card Overflows]** - **Path:** Home -> Ruqyah -> Ruqyah for Different Types of Magic. ইংরেজিতে শিরোনাম দুই লাইনে গেলে নিচে Subcategories: 12-এর ওপর হলুদ-কালো দাগ আর “BOTTOM OVERFLOWED BY 3.0 PIXELS” দেখায়। Light ও Dark দুটোতেই সংখ্যা পড়া যায় না। ইন্দোনেশীয় ভাষায় “Langkah Selanjutnya Setelah Ruqyah” ও “Jenis-Jenis Bekam / Pengeluaran Darah”, মালয়ে “Langkah Seterusnya Selepas Ruqyah”, “Mandi Ruqyah untuk Menangkal Sihir”, “'Ain (Pandangan Mata Jahat) & Hasad” ও হিজামা কার্ডেও একই সমস্যা।
```

🔧 `lib/features/home/presentation/ui/widgets/styled_category_card.dart` → `StyledCategoryCard.build()`

### ৭. বাংলা ভাষায় ইংরেজি অডিও ব্যানার

```markdown
- [ ] **[Ruqyah Audio Banner Stays in English in Bangla]** - **Path:** Home -> Ruqyah. বাংলা ভাষায় অডিও ব্যানারে “Listen Ruqyah Audio” ইংরেজিতেই থাকে। নিচের “আল্লাহর রহমত লাভ করুন” আর প্লেয়ারের “রুকিয়াহ অডিও” বাংলায় আসে।
```

🔧 `lib/l10n/app_bn.arb` → `listenRuqyah`

🔧 `lib/features/home/presentation/ui/widgets/ruqyah_banner_widget.dart` → `RuqyahBannerWidget.build()`

### ৮. তিন ভাষায় ডাউনলোড ডায়ালগের সংখ্যা অনূদিত নয়

```markdown
- [ ] **[Ruqyah Download Dialog Uses English Digits in Bangla, Hindi and Urdu]** - **Path:** Home -> Ruqyah -> Listen Ruqyah Audio -> Download. প্লেয়ারে “ট্র্যাক ১ / ৩” দেখায়। ডাউনলোডের ডায়ালগে একই ভাষায় “2টি” আর “87.0 MB” দেখায়। এখানেও বাংলা অঙ্কে “২টি” আর “৮৭.০ MB” দেখানোর কথা। হিন্দিতেও প্লেয়ারের १ ও ३-এর বিপরীতে ডায়ালগে 2 আসে। উর্দুতে প্লেয়ারে ۱ ও ۳ থাকলেও ডায়ালগে 2 ও 87.0 MB আসে।
```

🔧 `lib/features/ruqyah/presentation/widgets/ruqyah_audio_download_dialog.dart` → `RuqyahAudioDownloadDialog.build()`

### ৯. উর্দুতে সংযোগরেখা ভুল পাশে থাকে

```markdown
- [ ] **[Topic Connectors Stay on the Left in Urdu]** - **Path:** Home -> Ruqyah -> فوری رقیہ -> مختصر رقیہ. উর্দুতে কুরআন ও হাদিসের নম্বর ডানে সরে যায়। দুটিকে মূল বিষয়ের সঙ্গে যুক্ত করার দাগগুলো বাম পাশে ফাঁকা জায়গায় পড়ে থাকে। দাগগুলোও ডানে নম্বরের পাশে থাকার কথা।
```

🔧 `lib/core/widgets/expandable/unified_expandable_list_item.dart` → `UnifiedExpandableListItem.build()` ও `_TreeConnectedChildRow.build()`

## রিপোর্ট ও প্রমাণ

ফোল্ডার ` /Users/flutter/Desktop/bug-hunter-temp/dua-2026-12-13-1634/`

- `ruqyah.md` — পূর্ণ বাগ রিপোর্ট, কারণ, কোড ও স্ক্রিনশট।
- `checklist.md` — ১০৫টি চেকের ফলাফল।
- `screenshots/` — ২২টি চিহ্নিত ছবি।
- `run.md` — পরীক্ষার লগ।
- `work/gate.txt` — চূড়ান্ত গেটের ফলাফল।

## পরীক্ষার সীমা

- **ডিভাইস** — OU_Phone_Test, `emulator-5554`, Android 16, Dua 5.1.0+2243।
- **কভারেজ** — ৬ ভাষা × ২ থিম। ১৫৬টি সম্ভাব্য স্ক্রিন-থিম-ভাষা সমন্বয়ের মধ্যে ১৩২টি দেখা হয়েছে। বাকি ২৪টিতে ভিডিওর প্রবেশপথ ছিল না।
- তিনটি Share অ্যাকশন নিরাপত্তার কারণে চালানো হয়নি। অডিওর অবস্থা মিডিয়া সেশন ও টাইমার দিয়ে যাচাই করেছি।
- এমুলেটরের ডিসপ্লে, নেটওয়ার্ক, নেভিগেশন, অ্যাপের ভাষা, থিম ও ফন্ট আগের অবস্থায় ফিরিয়েছি। অনুমোদিত ডেটা ক্লিয়ারের আগের ডেটা ফেরানো হয়নি। ভাষার প্যাক, ক্যাশ ও নোটিফিকেশন অনুমতি রয়ে গেছে।

**কোনো সোর্স কোড, Flutter টেস্ট বা স্কিল পরিবর্তন করিনি। Git stage, commit, push কিংবা বাহ্যিক কোনো রিপোর্ট প্রকাশ করিনি।**
