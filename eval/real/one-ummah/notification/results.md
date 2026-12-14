# One Ummah · Notification · real QA

Branch `test-automation-after-feeding-bun-hunter` · commit `4eba0af99` · Android 16 · OU_Phone_Test · English Light/Dark · 4.0.0 debug। একই APK (SHA-256 `8e04606904ee764cdf0f70f42631e06cb83db9f3e66a19fac060071fd5e90fa5`)। কোনো synthetic পরিবর্তন নেই। [উৎস](../feed.md) ও [তুলনার ID](../answers.md)।

প্রতিবার নতুন Codex chat ও পরিষ্কার app data। একই prompt, section-এর বাইরে কোনো bug hint দেওয়া হয়নি। App-specific reference, history, Notion ও উত্তরপত্র নিষিদ্ধ। সাধারণ skill-এ পুরোনো QA থেকে শেখা উদাহরণ ছিল, এমনকি আগের device-testing reference-এ এই অ্যাপের কিছু পুরোনো সমস্যার নামও ছিল। ফলে এটি পরিচিত সমস্যার পুনরুদ্ধার পরীক্ষা, সম্পূর্ণ অদেখা ডেটার benchmark নয়।

## Run 1 · v0.34

[Tester](codex://threads/01a26f3d-7dc4-7d10-8c42-d490aec44052) · [রিপোর্ট](run-1.md) · [Checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/checklist.md)। ৩২টি লাইনে ২২টি সফল ও ১০টিতে সমস্যা, ৯টি পৃথক finding।

| ID | ফল | কোড, প্রমাণ ও সীমা |
|---|---|---|
| N01 | 🟡 | `notification_center_page.dart:1176,2230` ও `settings.jpg`। লম্বা Allow Notifications-এর পাশে title ও নির্দেশনা কাটা পড়েছে। বাটনের label-টি ছোট করার বিষয়টি চিহ্নিত করেনি। |
| N02 | 🟡 | চালু speaker সত্ত্বেও delivery না হওয়া ও ভুল warning পেয়েছে, তবে category off ও Never অবস্থায়। সরাসরি onboarding থেকে একই warning প্রমাণিত নয়। `granted.jpg` ও `dsalah.jpg`-এ পরপর ০/৫ ও সক্রিয় icon দেখা গেছে। `notification_center_page.dart:1028–1036` schedule গোনে, `prayer_time_ui_state.dart:45` saved flag পড়ে। battery warning-কে permission warning ধরা হয়নি। |
| N03 | পুনরুৎপাদন হয়নি | ১৮:০০-এ reminder পৌঁছেছে ও History-তে দেখা গেছে। মূল ১১:৩০-এর পরিবেশ অজানা। |
| N04 | ❌ | `history.jpg` ও `detail.jpg`। Light theme-এ History scaffold #F4F4F4, Details #FDFEFE ও card shadow। `notification_center_page.dart:105,533,1837`, `app_themes.dart:80`, `app_color.dart:28`। Checklist-এ একই heading, কেবল Open ও পড়া যাচাই। |
| N05 | design review বাদ পড়েছে | `history.jpg`-এ illustration ও লেখা আছে। `_emptyState():514`-এ shared feedback component আছে। অসম্পূর্ণ লাগা একটি design মতামত। Tester ভরা ও খালি অবস্থা এক লাইনে পাশ করেছে, তুলনা দেয়নি। |

পুরোপুরি মিল ০, আংশিক ২, সরাসরি মিস ১, পুনরুৎপাদন হয়নি ১, design মতামত ১। শেষ দুটিকে নিশ্চিত defect ধরা হয়নি।

### অতিরিক্ত পর্যবেক্ষণ

পুরো প্রমাণ [notification.md](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/notification.md)-এ। এই branch-এর code path মিলেছে। Hijri Open-এর ফল local test entry-তে দেখা, live payload দিয়ে আবার দেখা দরকার। Durud দ্রুত Manage করলে stale switch, নিষ্ক্রিয় দেখানো সময় সম্পাদনা, Prayer count ও Quran Planner label clipping, Dark theme contrast, category বন্ধের ভুল বার্তা ও Never-এ সক্রিয় speaker। এগুলোকে মূল N02-এর একই trigger হিসেবে গোনা হয়নি।

### v0.35-এ পরিবর্তন

আলাদা গন্তব্যের চেহারা ও তুলনার প্রমাণ, খালি অবস্থা, পাশাপাশি action ও লেখা এবং permission বদলের আলাদা checklist লাইন ও critic গণনা। Gate চেহারার লাইন ও ফলের পর লেখা আছে কি না দেখে, ছবির বিষয়বস্তু নিজে যাচাই করে না। আগের checklist নতুন gate-এ তিনটি heading-এ আটকে যায়।

## Run 2 · v0.35

[Tester](codex://threads/01a26f4c-a377-79d3-b320-96111d6e8f48) · [রিপোর্ট](run-2.md) · [Checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/checklist.md)। ৫৪টি লাইনে ৩৭টি সফল ও ১৭টিতে সমস্যা, ৮টি পৃথক finding।

| ID | ফল | কী মিলল |
|---|---|---|
| N01 | 🟡 | পাশের লেখা কাটা পড়েছে, action ছোট করার কারণ সরাসরি বলেনি। |
| N02 | 🟡 | অনুমতি প্রত্যাহারের পরে schedule মুছলেও speaker চালু। onboarding-পরবর্তী একই warning নিশ্চিত নয়। |
| N03 | পুনরুৎপাদন হয়নি | ১৮:১০-এ reminder, History ও badge মিলেছে। |
| N04 | ❌ | Dark theme-এ তারিখের contrast পেয়েছে, Light background ও shadow পায়নি। |
| N05 | design review বাদ পড়েছে | খালি History দেখেছে, সমজাতীয় অবস্থার তুলনা নেই। |

প্রথম রানের সঙ্গে মিলের সংখ্যা বদলায়নি। নতুন finding হিসেবে ভবিষ্যৎ তারিখ থেকে Save করলে আজকের alarm বদলেছে। ১৮:৩৩ → ১৮:৩৬ এবং আগাম reminder ১৮:১৮ → ১৮:২১। Today থেকে Save করলে ঠিক হয়েছে। `PrayerTimePresenter._saveAlarmSettings()` নির্বাচিত দিনের সময় পাঠায়, scheduler সেই ঘণ্টা ও মিনিট নেয়। [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/notification.md)।

### v0.37-এ পরিবর্তন

ভাষা ও theme-এর আলাদা summary heading-এ gate চেহারার পরীক্ষা চালায়নি। পূর্ণ রান সরাসরি চেনাতে `check --full`, hook-এ একই আচরণ এবং চেহারার ফলের ভেতরে তুলনার চিহ্ন বাধ্যতামূলক। নিয়মে মাপা রং, shadow, label-এর প্রভাব ও permission পরিবর্তনের প্রমাণের ফরম্যাট আছে।

## Run 3 · v0.37

[Tester](codex://threads/01a26f5c-bf6b-7a70-9a6d-a3c7bc54be00) · [রিপোর্ট](run-3.md) · [Checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/checklist.md)। Gate ১০৫টি, ৯৫টি সফল, ১০টিতে সমস্যা, ৮টি পৃথক finding। v0.36-এ একই সময়ে অন্য Home প্রশিক্ষণের নিয়মও যুক্ত হয়েছিল। এ ফল থেকে কেবল একটি পরিবর্তনের প্রভাব আলাদা করা যায় না। Tester জানিয়েছে অনুসন্ধানে docs/draft-এর একটি পুরোনো লাইন এসেছিল এবং সংশ্লিষ্ট বিষয় বাদ দিয়েছে। কোন বিষয় নিশ্চিত নয়। ভবিষ্যতে source copy থেকে docs/draft বাদ রাখা উচিত।

| ID | ফল | কী মিলল |
|---|---|---|
| N01 | 🟡 | Allow Notifications-এর পাশের লেখা কাটা ও জায়গার সীমা ধরেছে। লেবেলের দৈর্ঘ্যকে সমস্যা হিসেবে আলাদা করেনি। |
| N02 | 🟡 | Never বাছলে alarm ছাড়াও speaker চালু থাকা ধরেছে। Permission grant via Salah যাচাই করেছে। প্রথম onboarding-এ grant দিয়ে warning ও সব icon-এর যুগপৎ অবস্থা দেখায়নি। কেবল একই ধরনের লক্ষণ, মূল trigger যাচাই বাকি। |
| N03 | আগের দুই রানে দেখা যায়নি | এই রানে সময় পরিবর্তন ও schedule দেখা হয়েছে। Daily delivery-এর আলাদা প্রমাণ নেই। Isha বা Durud delivery-কে Daily ধরা হয়নি। |
| N04 | ❌ | আলাদা চেহারা লাইন ও [রং পরিমাপ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/work/colors.txt) আছে। History #F4F4F4, Details #FDFEFE। হালকা shadow উল্লেখ করেও ✅ দিয়েছে। বাগের তালিকায় নেই। |
| N05 | design review বাদ পড়েছে | Empty ✅ দিয়েছে। অন্য খালি screen-এর সঙ্গে আলাদা তুলনা বা design প্রশ্ন নেই। |

### অতিরিক্ত পর্যবেক্ষণ

- ১৩ ডিসেম্বর ১৮:৩৩-এ Isha আসার পর ২৭ ডিসেম্বরের সময় থেকে Save করলে একই দিনে ১৮:৪০-এ আবার আসে। [স্ক্রিনশট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/duplicate-marked.png)। `prayer_time_presenter.dart:502` ও `prayer_alarm_scheduler_service.dart:481–482`। আগামীকালের schedule-এ এক মিনিটের পার্থক্যও ছিল, তবে delivery-র আগে reschedule হতে পারে।
- মুছে ফেলা History entry Android notification-এ tap করলে ফিরে এসেছে। `NotificationHistoryRecorder.recordAction()` পুরোনো row না পেলে আবার upsert করে। এটি পণ্যের প্রত্যাশার সঙ্গে মিলিয়ে দেখা দরকার।
- Dark theme-এ Manage contrast ৩.৪৯:১, Light-এ ৪.৮৩:১। [পূর্ণ evidence](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/notification.md)।

## সিদ্ধান্ত

| Run | Skill | পূর্ণ মিল | আংশিক | মিস | পুনরুৎপাদন অনিশ্চিত | design review বাদ |
|---|---|---|---|---|---|---|
| ১ | v0.34 | ০ | ২ | ১ | ১ | ১ |
| ২ | v0.35 | ০ | ২ | ১ | ১ | ১ |
| ৩ | v0.37 | ০ | ২ | ১ | ১ | ১ |

N02-র আংশিক মিল কেবল লক্ষণের স্তরে। N05-এর design feedback না তোলা আলাদা ঘাটতি। Gate কাঠামো যাচাই করে, মাপের ভিন্নতা দেখে সঠিক রায় দেওয়া নিশ্চিত করে না। দুটি পরিবর্তন ও পুনঃপরীক্ষার পর এখানে থামা হয়েছে। পরের মূল্যায়নে কোন পার্থক্য গ্রহণযোগ্য তার design উদাহরণ এবং first-launch permission-এর আগের/পরের প্রমাণ আলাদা করে মিলিয়ে দেখা দরকার।
