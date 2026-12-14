**Bug Hunter v0.35 — ৫৪/৫৪ চেক সম্পন্ন (১০০%) · ৮টি স্বতন্ত্র বাগ।**

One Ummah v4.0.0 · Android 16 · OU_Phone_Test · English · Light ও Dark।

[সম্পূর্ণ রিপোর্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/notification.md) · [চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/checklist.md) · [স্ক্রিনশট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots)

## 🕌 Salah

### 🔔 Prayer Notification Settings

- [ ] **Future Date Changes Today's Prayer Alarm** - **Path:** Home -> Salah -> Isha notification settings -> Save. ঢাকায় ১৩ ডিসেম্বর Isha সন্ধ্যা ৬টা ৩৩ মিনিটে। ২০ ডিসেম্বরের পাতায় গিয়ে Sun ও Mon এবং ১৫ মিনিটের Pre-Adhan Reminder রেখে Save করলে আজকের অ্যালার্মও ৬টা ৩৬ মিনিটে চলে যায়, আগাম রিমাইন্ডার ৬টা ১৮-এর বদলে ৬টা ২১-এ সেট হয়। Today-তে ফিরে একই সেটিং Save করলে সময় ঠিক হয়।

  🔧 `prayer_time_presenter.dart` → `PrayerTimePresenter._saveAlarmSettings()` এবং `prayer_alarm_scheduler_service.dart` → `_createPrayerNotification()`

  📸 [ভবিষ্যতের তারিখ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/future2.png) · [ভুল অ্যালার্ম](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/future2.txt) · [সঠিক অ্যালার্ম](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/todayTime.txt) · পুনরায় ঘটেছে ২/২।

- [ ] **Speaker Stays On Without Repeat Days** - **Path:** Home -> Salah -> Isha notification settings -> Repeats -> Save. Notify চালু রেখে সাত দিনই সরিয়ে “Never” করে Save করলে Isha-র স্পিকার চালু দেখায়। আবার খুললেও Notify চালু থাকে, অথচ Isha-র অ্যালার্ম বাতিল হয়ে যায় আর Prayer Alerts-এর সংখ্যা ৫ থেকে ৪ হয়।

  🔧 `prayer_time_ui_state.dart` → `PrayerTimeUiState.isAlarmEnabled()` এবং `prayer_alarm_settings_service.dart` → `_updateSettings()`

  📸 [Never](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/never.png) · [চালু স্পিকার](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/neverSaved.png) · [৪টি সক্রিয় অ্যালার্ম](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/count.png)

## 🔔 Notification Center

### ⚙️ Settings

- [ ] **Wrong Master Switch Warning** - **Path:** Home -> Notification Center -> Settings -> Prayer Alerts -> Manage -> Isha notification settings -> Save. “All local notifications” চালু রেখে শুধু Prayer Alerts বন্ধ করলে Isha-র অ্যালার্ম নতুন করে চালু করতে গেলে “Turn on all local notifications first.” দেখায়। একইভাবে Durud Reminder বন্ধ করে Manage থেকে চালু করলেও একই বার্তা আসে। (যে বিভাগের সুইচ বন্ধ তার নাম দেখাতে হবে)।

  🔧 `local_notification_preference_service.dart` → `isDeliveryDesired()`, `prayer_alarm_settings_service.dart` → `_updateSettings()`, `settings_presenter.dart` → `_saveDurudReminderSettings()`

  📸 [মূল সুইচ চালু](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/off.png) · [ভুল বার্তা](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/blocked.png) · [Durud-এর একই সমস্যা](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/durudBlocked.png)

- [ ] **Durud Manage Shows Stale Switch** - **Path:** Home -> Notification Center -> Settings -> Durud Reminder -> Manage. Durud Reminder চালু করেই Manage খুললে সুইচ বন্ধ আর Reminder interval নিষ্ক্রিয় দেখায়। ওই অবস্থাতেই রিমাইন্ডার আসে। কিছু না বদলে ফিরে আবার Manage খুললে সুইচ চালু দেখা যায়।

  🔧 `notification_center_page.dart` → `_queueToggle()`, `_durudRow()` এবং `durud_reminder_page.dart` → `_DurudReminderPageState.initState()`

  📸 [বন্ধ দেখালেও নোটিফিকেশন এসেছে](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/stale.png) · [পুনরায় খুললে চালু](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/durudReopened.png) · পুনরায় ঘটেছে ২/২।

- [ ] **Permission Text Cut Off** - **Path:** Home -> Notification Center -> Settings. নোটিফিকেশনের অনুমতি না দিলে “Allow Notifications” বোতামের পাশে শিরোনাম “Notificatio...” আর নিচে “Notification ...” দেখা যায়। “All local notifications”-এর নিচেও অনুমতি কেন দরকার সেই বাক্যটা শেষ হওয়ার আগেই কেটে যায়।

  🔧 `notification_center_page.dart` → `_NotificationReadinessTile.build()`, `_NotificationToggleTile.build()`

  📸 [Light](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/denied.png) · [Dark](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/darkDenied.png)

- [ ] **Prayer Alert Status Cut Off** - **Path:** Home -> Notification Center -> Settings -> Prayer & reminders. Prayer Alerts চালু থাকলে Manage-এর পাশে “5 of 5 prayer al...” দেখা যায়। একটি অ্যালার্ম সরালেও “4 of 5 prayer al...” পর্যন্ত দেখা যায়, “alerts active” পুরোটা পড়া যায় না।

  🔧 `notification_center_page.dart` → `_prayerAlertsRow()`, `_NotificationToggleTile.build()`

  📸 [৫টি সক্রিয়](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/daily.png) · [৪টি সক্রিয়](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/count.png)

- [ ] **Quran Planner Label Cut Off** - **Path:** Home -> Notification Center -> Settings -> Quran. English UI-তে “Quran Planner Reminders” দুই লাইনে “Quran Planner Rem...” পর্যন্ত দেখা যায়। Light ও Dark দুই থিমেই শেষ শব্দটা কেটে যায়।

  🔧 `notification_center_page.dart` → `_NotificationToggleTile.build()`

  📸 [Light](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/bottom.png) · [Dark](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/dBottom.png) · [UI dump](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/bottom.xml)

- [ ] **Low Contrast Notification Text** - **Path:** Home -> Notification Center -> Settings -> Prayer Alerts -> Manage -> Fajr notification settings. Dark থিমে Open, Manage আর নোটিফিকেশন সেটিংয়ের শিরোনাম গাঢ় পটভূমির ওপর গাঢ় সবুজ হওয়ায় পড়তে কষ্ট হয়। History থেকে Notification details খুললে তারিখেও একই সমস্যা।

  🔧 `notification_center_page.dart` → `_NotificationManageLink.build()`, `_NotificationReadinessTile._buildTrailing()`, `NotificationDetailsPage.build()` এবং `bottom_sheet_header.dart` → `BottomSheetHeader.build()`

  📸 [Settings](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/dSettings.png) · [Fajr শিট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/dFajr.png) · [পরিমাপ করা কনট্রাস্ট ৩.২৯:১–৩.৪৯:১](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/contrast.txt)

## যাচাই ও কভারেজ

| পরীক্ষা | ফলাফল |
|---|---|
| মোট চেক | ৫৪/৫৪ |
| বাগমুক্ত চেক | ৩৭ |
| বাগ পাওয়া চেক | ১৭ |
| স্বতন্ত্র বাগ | ৮ |
| English × Light/Dark | ২/২ |
| বাদ অথবা লুকানো | ০ |
| Gate | ✅ বাকি নেই |

বাস্তবে [Daily Reminder](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/arrival.png), [Durud Reminder](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/stale.png) ও [Isha Pre-Adhan Reminder](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/screenshots/shade.png) এসেছে। History, filter, read status, permission, alarm cancellation ও restoration যাচাই করেছি।

শব্দ কানে শুনে যাচাই, পরবর্তী সপ্তাহের পুনরাবৃত্তি ও পরবর্তী হিজরি মাসের প্রকৃত ডেলিভারি এই রানে মাপা হয়নি। বাহ্যিক push পাঠানো হয়নি।

**[Gate ফলাফল](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/gate.txt)**

```text
মোট 54 · দেখা 54 (✅ 37, 🐞 17) · বাদ ⏭ 0 · লুকানো 🙈 0
ফল: বাকি নেই
```

পরীক্ষা শেষে Light থিম ফিরিয়ে অ্যাপের ডেটা পরিষ্কার করেছি। [Permission আগের অবস্থায় এবং সক্রিয় অ্যালার্ম শূন্য](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-1807/work/reset.txt) নিশ্চিত করেছি। অ্যাপের কোড, টেস্ট, স্কিল বা Git পরিবর্তন করিনি।
