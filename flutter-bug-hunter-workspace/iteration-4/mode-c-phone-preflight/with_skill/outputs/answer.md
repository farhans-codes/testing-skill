এখনো ফোনে কোনো টেস্ট চালাইনি: দুটো চেকই (প্রথমবার অফলাইনে খোলা, fresh install-এর default) করতে হলে অ্যাপের ডেটা মুছতে হয়, আর সেটা আপনার হ্যাঁ ছাড়া করব না। ফোন থেকে শুধু তথ্য পড়েছি, কিছু বদলাইনি।

## ফোনে যা পেলাম (শুধু পড়া)

| | |
|---|---|
| ডিভাইস | OPPO CPH2223, Android 13, serial `cda6ed38` (একটাই ডিভাইস লাগানো) |
| অ্যাপ | `com.ihadis.ihadis`, v8.2.0 (versionCode 128), Play Store থেকে ইনস্টল, 2026-11-30 |
| repo-র কোড | `pubspec.yaml`-এ 8.2.0+119, অর্থাৎ ফোনের build repo-র চেয়ে নতুন নম্বরের |
| Wi-Fi / mobile data / airplane | চালু / বন্ধ / বন্ধ |
| dark mode / font scale / সময় | বন্ধ / 1.0 / 12 ঘণ্টা |
| অ্যাপের permission | notification দেওয়া, location দেওয়া নেই |
| এই মুহূর্তে সামনে | Clock অ্যাপ (`com.coloros.alarmclock`), Al Hadith নয় |

একই ফোনে Quran, Dua, One Ummah অ্যাপও আছে; সেগুলো ছোঁব না।

## আপনার উত্তর দরকার

1. **এই ফোনেই টেস্ট হবে তো?** OPPO CPH2223, serial `cda6ed38`।

2. **অ্যাপের ডেটা মোছা যাবে?** fresh অবস্থা পেতে তিনটা পথ, আমার পছন্দ (ক):
   - **(ক) `pm clear`:** Play Store-এর build-ই থাকে, শুধু অ্যাপের ডেটা মোছে। bookmark, note, collection, reading plan, ডাউনলোড করা বই, setting, login সব যাবে, আর ফেরানো যাবে না (sign-in করে sync করা থাকলে কতটা ফিরবে তা আমি জানি না)।
   - **(খ) uninstall করে repo থেকে build বসানো:** একই ডেটা যায়, সাথে Play Store-এর build-ও যায়; ফোনে তখন repo-র 119 নম্বর build থাকবে, টেস্ট শেষে আপনাকে Play Store থেকে আবার বসাতে হবে। আপনি আলাদা করে না বললে এটা করব না।
   - **(গ) না:** তাহলে ইনস্টল করা অবস্থাতেই টেস্ট করব: এখনকার ডেটা নিয়ে অফলাইনে প্রতিটা স্ক্রিন (T2, T3) আর Settings-এর এখনকার মান। "প্রথমবার অফলাইনে খোলা" আর "fresh install-এর default" তখন `হাতে দেখুন`-এ যাবে, কারণ এগুলো fresh অবস্থা ছাড়া হয় না।

3. **(ক) বা (খ) হলে, অ্যাপে রাখার মতো কিছু আছে?** আপনি কি sign-in করা, আর bookmark/note আগে sync করে নেবেন?

4. **ডাউনলোডের ডেটা খরচ:** default দেখতে হলে onboarding শেষ করতে হবে, আর সেখানে হাদিসের ডেটাবেজ Wi-Fi দিয়ে আবার নামবে। আকার স্ক্রিনে দেখে আপনাকে জানিয়ে তারপর নামাব; নাকি শুধু সবচেয়ে ছোট সেটটা নামাব?

5. **Notification permission:** ডেটা মুছলে permission-ও ফিরে যায়, onboarding আবার চাইবে। Allow দেব (এখন দেওয়া আছে), নাকি না দিয়ে এগোব?

6. **বাগের ফাইল:** `/Users/flutter/Documents/GitHub/al-hadith-flutter/bug-list/` ফোল্ডার এখন নেই, বানাতে হবে। এটা git-এ untracked থাকবে আর স্ক্রিনশট সহ commit-এ ঢুকে যেতে পারে; চাইলে `.gitignore`-এ দেবেন। আমি `.gitignore` বদলাব না, commit-ও করব না।

## হ্যাঁ পেলে যা চালাব

পরিধি: App Launch, onboarding, Home-এর মূল tab আর Settings; পুরো অ্যাপ নয়।

1. **প্রথমবার অফলাইনে খোলা (T1):** ডেটা মুছে → Wi-Fi বন্ধ (mobile data আগে থেকেই বন্ধ, ওটা ছোঁব না; airplane mode নয়) → অ্যাপ খোলা। Language Selection থেকে onboarding-এর প্রতিটা ধাপ আর যতদূর যাওয়া যায় প্রতিটা tab-এ স্ক্রিনশট। খুঁজব: সাদা বা ফাঁকা স্ক্রিন, চিরকাল লোডিং, ইংরেজি raw error, ভুল কারণ বলা মেসেজ, Retry আছে কিনা।
2. **নেট ফেরানো (T3, T22):** error স্ক্রিনে থেকেই Wi-Fi চালু করে Retry; না হলে অন্য পেজ → minimize → kill, কোন ধাপে ঠিক হয়। Wi-Fi এই চেক শেষ হলেই চালু করে দেব।
3. **Fresh install-এর default (T14):** onboarding শেষ করে কোনো setting না ছুঁয়ে Settings-এর প্রতিটা মান স্ক্রিনশট, তারপর একটা হাদিস খুলে দেখা আচরণ সেই মানের সাথে মেলে কিনা; অ্যাপ বন্ধ করে খুলে আবার।
4. **Setting টিকে থাকে কিনা (T45):** দুই-তিনটা setting বদল → অ্যাপ বন্ধ → খুলে মেলানো → আগের মানে ফেরানো।

কোড পড়ে যে জায়গাগুলো আগে দেখব (এগুলো সন্দেহ, বাগ নয়; ফোনের build 128 আর repo 119 বলে কোড হুবহু নাও মিলতে পারে):

- **Default language:** `SettingsStateEntity.empty()`-তে `language: 'bn'`, অথচ `AppLanguageTypeHelper.defaultLanguage` English। fresh install-এ Language Selection, Settings আর কনটেন্টের ভাষা এক কিনা দেখব (≈AH-072)।
- **Startup ব্যর্থ হলে:** `lib/presentation/startup/startup_gate.dart`-এ ১২ সেকেন্ডের timeout-এর পর "Startup is taking longer than expected. Please try again." আর `Retry` / `Exit` hardcoded English, ইন্টারনেটের কথা নেই। অফলাইনে প্রথমবার এটা আসে কিনা দেখব (≈AH-162)।
- **Onboarding-এ setup ব্যর্থ হলে:** "Setup failed. Please try again." আর "The database is not ready. Please try again." generic, কারণ বলে না (≈AH-162, ≈AH-065)।
- **কোড অনুযায়ী default:** theme = system, daily notification চালু সকাল ৯টায়, Arabic চালু, Word by Word চালু, Arabic font ২৫, অনুবাদের font ১৭, keep screen on বন্ধ। ফোনে এগুলোর সাথে মেলাব।
- পুরোনো fixed বাগ, আবার দেখব: AH-074 (Language Selection-এ back চাপলে অ্যাপ বন্ধ), AH-240 (double splash), AH-026 (অ্যাপ খোলার সময় exception-এর Toast)।

## নিজে পারব না, `হাতে দেখুন`-এ যাবে

- নির্ধারিত সময়ে daily notification আসে কিনা (ঘণ্টা অপেক্ষা লাগে), home widget, শব্দ।
- সিস্টেমের বড় font: Oppo সাধারণত `font_scale` বদলাতে দেয় না।
- iOS আর tablet: এই সেশনে শুধু এই Android ফোন।

যা বদলেছিলাম ও ফিরিয়েছি: কিছুই বদলাইনি · ফেরাতে পারিনি: কিছু নেই।
