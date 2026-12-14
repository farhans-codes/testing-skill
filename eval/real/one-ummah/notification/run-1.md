**Bug Hunter v0.34**

One Ummah v4.0.0 · Android 16 · OU_Phone_Test · English · Light ও Dark

**৯টি স্বতন্ত্র বাগ পাওয়া গেছে। চেকলিস্ট ৩২/৩২ সম্পন্ন।**

[সম্পূর্ণ রিপোর্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/notification.md) · [চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/checklist.md) · [স্ক্রিনশট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots)

## 🔔 Notification Center

- [ ] **[Hijri Reminder Open Does Nothing]** - **Path:** Home -> Bell -> History -> Adjust Hijri date -> Open. Hijri reminder-এর Open চাপলে তারিখ ঠিক করার ডায়ালগ দেখা যায় না। Notification details পেজেই থেকে যায়।
  - 🔧 `notification_history_navigation_service.dart:69` → `NotificationHistoryNavigationService.open()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/openagain.jpg) · Light ও Dark, স্থানীয় টেস্ট payload।

- [ ] **[Durud Manage Shows Stale Switch]** - **Path:** Home -> Bell -> Settings -> Durud Reminder -> Manage. Durud Reminder চালু করেই Manage খুললে সুইচ বন্ধ থাকে। ওই পেজে থাকতেই রিমাইন্ডার আসে, আর ফিরে গেলে Notification Center-এ সুইচ চালু দেখা যায়।
  - 🔧 `durud_reminder_page.dart:41` → `_DurudReminderPageState.initState()`
  - 📸 [Manage পেজ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/race.jpg) · [ফিরে আসার পর](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/raceBack.jpg) · পুনরায় ঘটেছে ২/২।

- [ ] **[Disabled Reminder Time Still Editable]** - **Path:** Home -> Bell -> Settings -> Daily Reminder. অনুমতি না থাকলে Daily Reminder-এর সুইচ ও সময় নিষ্ক্রিয় দেখায়। তবু সময়ে চাপলে পিকার খোলে এবং 9:00 AM থেকে 12:00 AM করলে নতুন সময় সেভ হয়।
  - 🔧 `notification_center_page.dart:882` → `_NotificationSettingsTabState._dailyRow()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/changed.jpg)

- [ ] **[Permission Text Truncated]** - **Path:** Home -> Bell -> Notification Center -> Settings. নোটিফিকেশন অনুমতি না থাকলে Allow Notifications-এর পাশে শিরোনাম ‘Notificatio…’ আর নির্দেশনা ‘Notification …’ পর্যন্ত দেখা যায়। All local notifications-এর নিচেও নির্দেশনা কেটে যায়।
  - 🔧 `notification_center_page.dart:2230` → `_NotificationReadinessTile.build()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/settings.jpg)

- [ ] **[Prayer Alert Count Truncated]** - **Path:** Home -> Bell -> Settings -> Prayer & reminders. Manage দেখা গেলে Prayer Alerts-এর নিচে ‘4 of 5 prayer al…’ পর্যন্ত দেখা যায়। সক্রিয় অ্যালার্মের পুরো বার্তা পড়া যায় না।
  - 🔧 `notification_center_page.dart:2071` → `_NotificationToggleTile.build()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/count.jpg)

- [ ] **[Quran Planner Label Truncated]** - **Path:** Home -> Bell -> Settings -> Quran. Manage ও সুইচের পাশে Quran Planner Reminders নামটি দুই লাইনের পর ‘Planner Rem…’ হয়ে যায়।
  - 🔧 `notification_center_page.dart:2054` → `_NotificationToggleTile.build()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/dgroups.jpg)

- [ ] **[Low Contrast Dark Mode Actions]** - **Path:** Home -> Bell -> Settings. Dark থিমে Allow Notifications, Open, সময় ও Manage-এর সবুজ লেখা গাঢ় পটভূমিতে পড়তে কষ্ট হয়। Salah-এর notification settings ও দুই পিকারের শিরোনামেও একই সমস্যা।
  - 🔧 `notification_center_page.dart:2305` → `_NotificationReadinessTile._buildTrailing()`
  - 📸 [প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/dready.jpg) · মাপা contrast প্রায় 3.29:1।

## 🕌 Salah Notification

- [ ] **[Wrong Prayer Alert Enablement Message]** - **Path:** Home -> Bell -> Settings -> Prayer Alerts -> Manage -> Salah -> Fajr -> Save. All local notifications চালু রেখে শুধু Prayer Alerts বন্ধ করুন। Fajr-এর দিন বদলে Save করলে ‘Turn on all local notifications first.’ দেখায়। (বন্ধ থাকা Prayer Alerts চালু করতে বলবে।)
  - 🔧 `prayer_time_presenter.dart:510` → `PrayerTimePresenter._saveAlarmSettings()`
  - 📸 [সেটিংস](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/off.jpg) · [ভুল বার্তা](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/paused.jpg)

- [ ] **[Never Still Shows Active Alarm]** - **Path:** Home -> Salah -> Fajr notification settings -> Repeats -> Save. Notify চালু রেখে সব দিন বাদ দিয়ে Never সেভ করলেও Fajr-এর স্পিকার চালু দেখায়। আবার খুললেও Notify চালু থাকে। অথচ Fajr-এর অ্যালার্ম সরেছে এবং Prayer Alerts-এ ৪টি সক্রিয় দেখায়।
  - 🔧 `prayer_time_ui_state.dart:45` → `PrayerTimeUiState.isAlarmEnabled()`
  - 📸 [Never নির্বাচন](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/neverReopen.jpg) · [চালু স্পিকার](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/screenshots/neversave.jpg) · [Android alarm প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/work/never.alarm)

## যাচাইয়ের ফল

- ✅ Daily Reminder নির্ধারিত ৬টায় পৌঁছেছে।
- ✅ ইশার ৩০ মিনিট আগের রিমাইন্ডার ৬টা ৩ মিনিটে পৌঁছেছে।
- ✅ Master switch বন্ধ ও পুনরায় চালু করলে native schedule সরেছে এবং ফিরেছে।
- ✅ English × Light/Dark ম্যাট্রিক্স ২/২।
- ✅ অ্যাপের টেস্ট ডেটা clear করে অনুমতি ও থিম শুরুর অবস্থায় ফেরানো হয়েছে।

প্রকৃত অডিও শোনা, বাইরের push এবং মূল নামাজের সময় পর্যন্ত অপেক্ষা করে delivery যাচাই করা হয়নি। অ্যালার্মের সময় ও sound channel যাচাই করেছি।

### চূড়ান্ত Gate

```text
মোট 32 · দেখা 32 (✅ 22, 🐞 10) · বাদ ⏭ 0 · লুকানো 🙈 0
ফল: বাকি নেই
```

১০টি চেকের মধ্যে একই বাগের পুনরায় যাচাই রয়েছে। স্বতন্ত্র বাগ ৯টি।

[Gate ফলাফল](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/gate.txt) · [সমস্ত প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1750/)

কোনো অ্যাপ কোড, টেস্ট, স্কিল বা Git পরিবর্তন করিনি। বাইরে কিছু পাঠানো হয়নি।
