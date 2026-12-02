দোয়ার Copy আর Share-এর কোড পড়ে (Mode A, Code Review) বাগ খুঁজেছি; কোডে কিছু বদলাইনি, অ্যাপ চালাইনি।

**ফাইল:** `outputs/bug-list/dua-copy-share.md` (টেস্ট-হারনেসের কারণে এখানে; আসল জায়গা হতো `/Users/flutter/Documents/GitHub/dua-flutter-v4/bug-list/dua-copy-share.md`। ফোল্ডারটা নতুন, git-এ untracked থাকবে; চাইলে `.gitignore`-এ দিন।)

**মোট ১৮টা লাইন, আসলে ১০টা আলাদা সমস্যা** (একই সমস্যা একাধিক স্ক্রিনে হলে প্রতি স্ক্রিনে আলাদা লাইন)। সবচেয়ে গুরুতরগুলো:

1. **Share Sheet Not Opening on iPad:** অ্যাপ iPad সাপোর্ট করে, কিন্তু সব টেক্সট share যে helper দিয়ে যায় (`shareText`, `navigation_helpers.dart:47`) তাতে `sharePositionOrigin` নেই। Dua Details, Search, Daily Dua, Bookmark/Daily Review, Ruqyah, Dua Info, ছয় জায়গাতেই iPad-এ share নীরবে ব্যর্থ হওয়ার কথা। iPad-এ হাতে নিশ্চিত করা দরকার।
2. **Copied Arabic Ignores Indopak Script:** Indopak ফন্ট বাছা থাকলে স্ক্রিনে Indopak লিপি দেখায়, কিন্তু কপি/শেয়ারে সবসময় Uthmani লিপি যায়।
3. **Copy Success Toast Shown on Failure:** `CopyDuaUseCase` error গিলে ফেলে, তাই কপি ব্যর্থ হলেও "Copied to clipboard" আসে; "Failed to copy" কখনো দেখানো হয় না (বিরল, তবে কোডে নিশ্চিত)।
4. **Copy Toast Missing After Recent Toast:** সব Toast একটাই ~৩.৭ সেকেন্ডের throttle-এ; পরপর দুটো দোয়া কপি করলে দ্বিতীয়টার Toast আসে না।
5. **Search Copy No Feedback on Android:** সার্চ থেকে কপিতে Android-এ অ্যাপ Toast দেখায় না; Android 12 ও নিচে কোনো feedback-ই নেই।

বাকিগুলো: iOS-এ কপি করা টেক্সটের শেষে "…Android App, IRD"; "Only Arabic"-এও নাম/reference/source যায় (verify করতে হবে); নেই এমন অংশের copy option দেখায়; সার্চে copy option sheet নেই (verify করতে হবে); Daily Dua আর Bookmark-এ share-এর success Toast নেই।

**আগে থেকে জানা বাগ:**
- **DR-024** (share-এর আগেই success Toast): কোড দেখে fix হয়েছে মনে হয়; হাতে যাচাই করে Notion-এ টিক দিন।
- **DR-025** (ভুল দোয়া কপি): কোডে ভুল দোয়া আসার পথ পাইনি, তবে নিশ্চিতও নই (card cache হয়); হাতে দেখুন।
- **DR-023** (Word by Word টেক্সট সিলেকশন): এই পরিধিতে দেখা হয়নি।

**যা যাচাই হয়নি:** সবই কোড পড়ে পাওয়া, কোনো ডিভাইসে চালানো হয়নি। Path-গুলো কোড থেকে অনুমান করা। iPad-এর আচরণ, Android-এ অ্যাপ বেছে না পাঠালে success Toast, Android 13+-এ দুটো feedback একসাথে, এগুলো ফাইলের "হাতে দেখুন" অংশে আছে।

**অনুমান:** "দোয়ার Copy/Share" বলতে দোয়া card-এর বাটন, Options sheet, Search, Daily Dua আর Bookmark ধরেছি; একই helper ব্যবহার করে বলে Ruqyah আর Dua Info-র share-ও যোগ করেছি। "Share Screenshot" option এখন কোডে বন্ধ, তাই বাগ হিসেবে ধরিনি।
