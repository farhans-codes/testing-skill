**Bug Hunter v0.37**

One Ummah 4.0.0-এর Notification Center ও Salah notification পরীক্ষা সম্পন্ন। Android 16, `OU_Phone_Test`, English UI, Light ও Dark থিমে কোড ও ডিভাইস মিলিয়ে **৮টি সমস্যা** পেয়েছি।

| ফলাফল | সংখ্যা |
|---|---:|
| মোট চেক | ১০৫ |
| সম্পন্ন | ১০৫ |
| সফল | ৯৫ |
| সমস্যাযুক্ত চেক | ১০ |
| স্বতন্ত্র বাগ | ৮ |
| বাকি | ০ |

## 🕌 Salah Notification

- [ ] **[Future Date Schedules Another Isha Today]** - **Path:** Home -> Salah -> 27 December -> Isha -> Notify -> Everyday -> Save -> Today. ১৩ ডিসেম্বর ৬:৩৩-এ Isha নোটিফিকেশন আসার পর ২৭ ডিসেম্বরের স্ক্রিন থেকে সেভ করলে আজই ৬:৪০-এ আবার একই নোটিফিকেশন আসে। (পরবর্তী ওয়াক্তের তারিখ অনুযায়ী অ্যালার্ম বসবে)।
  - 🔧 `prayer_time_presenter.dart` → `_saveAlarmSettings()` এবং `prayer_alarm_scheduler_service.dart` → `_createPrayerNotification()`
  - 📸 [দুবার নোটিফিকেশন আসার প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/duplicate-marked.png) · [ডেটাবেস](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/work/secondTrigger.txt)

- [ ] **[Next Prayer Alarm Uses Today’s Time]** - **Path:** Home -> Notification Center -> Settings -> Prayer Alerts -> Off -> On -> Manage -> Next day. ১৪ ডিসেম্বর Isha ৬:৩৪ দেখালেও ফোনে ৬:৩৩ এবং পাঁচ মিনিট আগের রিমাইন্ডার ৬:২৮-এ সেট হয়েছে। Asr-ও ২:৫৩-এর বদলে ২:৫২-তে সেট হয়েছে।
  - 🔧 `prayer_alarm_scheduler_service.dart` → `_createPrayerNotification()` ও `_schedulePreAdhanReminder()`
  - 📸 [আগামীকালের সময়](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/next-marked.png) · [Android alarm](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/work/tomorrow.txt)
  - বর্তমান শিডিউলে অমিল নিশ্চিত। আগামীকালের প্রকৃত ডেলিভারি যাচাই করা হয়নি।

- [ ] **[Fajr Bell Stays On With No Repeat Days]** - **Path:** Home -> Salah -> Fajr -> Notify -> Repeats -> Never -> Save. সাত দিনই বাদ দিলে Fajr-এর অ্যালার্ম বাতিল হয়। তবু পাঁচটি বেলই চালু দেখায় আর Notification Center-এ সক্রিয় দেখায় চারটি।
  - 🔧 `prayer_time_ui_state.dart` → `isAlarmEnabled()` এবং `prayer_alarm_settings_service.dart` → `_updateSettings()`
  - 📸 [Never](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/neverAgain-marked.png) · [সক্রিয় বেল](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/neverAfter-marked.png) · [চারটি সক্রিয়](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/settings-marked.png)

## 🔔 Notification Center

- [ ] **[Deleted Alerts Return After Tapping the Android Notification]** - **Path:** Home -> Notification Center -> History -> Swipe left or Clear All -> Android notification shade -> Isha. History খালি করার পর ফোনে থাকা একই নোটিফিকেশন চাপলে মুছে ফেলা এন্ট্রি আবার ফিরে আসে।
  - 🔧 `notification_history_recorder.dart` → `recordAction()`
  - 📸 [Light](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/reappeared-marked.png) · [Dark](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/returnedD-marked.png) · পুনরায় ঘটেছে ২/২ বার।

- [ ] **[Hijri Reminder Open Does Nothing]** - **Path:** Home -> Notification Center -> History -> Reminders -> Hijri reminder -> Open. Open চাপার পরও Notification details-এই থাকে। হিজরি তারিখ ঠিক করার ডায়ালগ দেখা যায় না।
  - 🔧 সম্ভাব্য জায়গা `notification_history_navigation_service.dart` → `open()` এবং `home_page.dart` → `_onHijriAdjustNotificationTap()`
  - 📸 [Light](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/opened-marked.png) · [Dark](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/hijriOpenD-marked.png)
  - স্থানীয় নমুনা দিয়ে ৩/৩ বার ঘটেছে। সুনির্দিষ্ট কারণ নিশ্চিত হয়নি।

- [ ] **[Disabled Daily Reminder Time Can Still Be Changed]** - **Path:** Home -> Notification Center -> Settings -> All local notifications Off -> Daily Reminder -> Time -> OK. ধূসর সময়ের বোতাম চেপে ৯:০০ AM থেকে ৬:১৫ PM সেভ করা যায়। পরে মাস্টার ও Daily Reminder চালু করলে নতুন সময়েই অ্যালার্ম বসে।
  - 🔧 `notification_center_page.dart` → `_dailyRow()`
  - 📸 [আগে](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/masterOff-marked.png) · [পরে](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/editD-marked.png)

- [ ] **[Permission Message Is Cut Off]** - **Path:** Home -> Notification Center -> Settings -> Allow Notifications -> Don’t allow. অনুমতি না দিলে কার্ডের শিরোনাম “Notificatio...” আর ব্যাখ্যা “Notification ...” পর্যন্ত দেখা যায়। All local notifications-এর নির্দেশনাও কাটা পড়ে।
  - 🔧 `notification_center_page.dart` → `_NotificationReadinessTile.build()` ও `_NotificationToggleTile.build()`
  - 📸 [কাটা লেখার প্রমাণ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/denied-marked.png)

- [ ] **[Manage Links Have Low Contrast in Dark Mode]** - **Path:** Home -> Notification Center -> Settings -> Prayer & reminders -> Manage. Dark থিমে গাঢ় কার্ডে ছোট সবুজ Manage লেখা পড়া কঠিন। মাপা কনট্রাস্ট Light-এ ৪.৮৩:১ আর Dark-এ ৩.৪৯:১।
  - 🔧 `notification_center_page.dart` → `_NotificationManageLink.build()`
  - 📸 [Dark থিম](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots/offDurudD-marked.png) · [রঙের পরিমাপ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/work/colors.txt)

## রিপোর্ট ও Gate

- [পূর্ণ রিপোর্ট — কোড, কারণ ও স্ক্রিনশটসহ](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/notification.md)
- [১০৫ আইটেমের চেকলিস্ট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/checklist.md)
- [সব স্ক্রিনশট](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/screenshots)
- [Gate ফলাফল](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-13-182500/gate.txt)

```text
মোট 105 · দেখা 105 (✅ 95, 🐞 10) · বাদ ⏭ 0 · লুকানো 🙈 0
ফল: বাকি নেই
```

**স্বতন্ত্রতার সীমা:** একটি সোর্স সার্চে অনিচ্ছাকৃতভাবে `docs/draft`-এর পুরোনো বাগের একটি লাইন ফলাফলে এসেছিল। সংশ্লিষ্ট বিষয় রিপোর্ট থেকে বাদ দিয়েছি।

অ্যাপের ডেটা, permission ও system theme শুরুর অবস্থায় ফিরিয়েছি। অবশিষ্ট অ্যালার্ম শূন্য। কোনো অ্যাপ কোড, টেস্ট, স্কিল বা Git পরিবর্তন করিনি। বাইরে কিছু পাঠাইনি।
