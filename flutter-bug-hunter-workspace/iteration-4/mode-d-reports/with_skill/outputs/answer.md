## Reply to message 1

দুটো রিপোর্টই লিখেছি, টিমের Notion ফরম্যাটে, দুটো আলাদা ফাইলে (সেকশন আলাদা বলে)।

**কোথায়:** আসল জায়গা হতো `/Users/flutter/Documents/GitHub/one_ummah/bug-list/hadith-bookmark.md` আর `/Users/flutter/Documents/GitHub/one_ummah/bug-list/hadith-chapters.md`। এই টেস্ট রানে repo read-only, তাই ফাইল দুটো আছে এখানে:

- `/Users/flutter/Documents/GitHub/bug tester skill/flutter-bug-hunter-workspace/iteration-4/mode-d-reports/with_skill/outputs/bug-list/hadith-bookmark.md`
- `/Users/flutter/Documents/GitHub/bug tester skill/flutter-bug-hunter-workspace/iteration-4/mode-d-reports/with_skill/outputs/bug-list/hadith-chapters.md`

`bug-list/` ফোল্ডারটা one_ummah-তে আগে ছিল না। এটা git-এ untracked থাকবে আর ভুলে commit-এ ঢুকে যেতে পারে; চাইলে আপনি `.gitignore`-এ দিয়ে দিন (আমি `.gitignore` ছুঁইনি, কিছু commit-ও করিনি)।

**কী লিখেছি (প্রভাব অনুযায়ী):**

1. **Hadith Bookmark Lost After App Restart** (ডেটা হারানো, বেশি গুরুতর): bookmark করলে আইকন ভরে, অ্যাপ বন্ধ করে খুললে bookmark নেই।
2. **Chapters Title Not Localized in Bengali** (লেখা): বাংলা ভাষায় উপরের "Chapters" ইংরেজিতে থাকে।

**ডুপ্লিকেট / রিগ্রেশন:** One Ummah-র খোলা ৬টা বাগের কোনোটার সাথে মেলে না, তাই দুটোই নতুন রিপোর্ট। fixed তালিকায় bookmark নিয়ে কিছু নেই। "Chapters"-এর বাগে `কাছাকাছি: OU-019 (আলাদা উপসর্গ)` দিয়েছি: OU-019 (Hadith Count Label, Hadith বাংলায়) একই এলাকার localization বাগ ছিল, কিন্তু উপসর্গ আলাদা, তাই রিগ্রেশন বলিনি।

**যা অনুমান করেছি:** দুটো রিপোর্টেই Path `(অনুমান)` চিহ্ন দিয়ে লেখা, কারণ আপনি শুধু "Hadith-এ গিয়ে যেকোনো বইয়ে" বলেছেন। Notion-এ দেওয়ার আগে এগুলো ঠিক করে নিন:

- Bookmark আইকনটা ঠিক কোথায় ট্যাপ করেছিলেন: হাদিস কার্ডের উপরেই, নাকি three-dot menu-র ভেতরে? আর bookmark কি folder বেছে সেভ করতে হয়েছিল?
- "অ্যাপ বন্ধ" মানে recent apps থেকে swipe করে kill, তাই তো? শুধু অন্য পেজে গিয়ে ফিরলে বা minimize করলে bookmark থাকে কি? (থাকলে সেটা বর্ণনায় যোগ করলে developer-এর সুবিধা হবে।)
- "Chapters" লেখাটা কোন স্ক্রিনের উপরে: বইয়ে ঢোকার পর chapter list-এর App Bar-এ, নাকি tab/section header-এ? অ্যাপ বাংলায় রেখে টেস্ট করলে Path-এ স্ক্রিনের বাংলা নামগুলো বসিয়ে দিন।

## Reply to message 2

এটার রিপোর্ট এখনো লিখিনি, কোনো ফাইলও বানাইনি। "কেমন যেন দেখায়" থেকে বোঝা যাচ্ছে না ঠিক কী ভুল; আন্দাজে লিখলে টেস্টার আর developer ভুল জিনিস খুঁজবেন।

তার আগে দেখুন, Dua & Ruqyah-তে এই দুটো বাগ আগে থেকেই খোলা আছে; আপনারটা এগুলোর একটা হতে পারে:

- **DR-035** · Offline Empty State Design · Path: Home Screen. ইন্টারনেট ছাড়া প্রথমবার অ্যাপ ওপেন করলে হোমের Empty State UI দৃষ্টিকটু।
- **DR-037** · First-time Offline Empty State · Path: Home -> Dua & Ruqyah. ইন্টারনেট ছাড়া প্রথমবার ঢুকলে Dua/Ruqyah-তে কোনো ডাটা নেই, ব্ল্যাঙ্ক "You're offline" স্ক্রিন।

(এই তালিকা ডেটা তৈরির দিনের; এর মধ্যে fix হয়ে থাকতে পারে।)

তিনটা প্রশ্ন:

1. Home-এ ঠিক কী দেখা যায়? পুরো ফাঁকা, কোনো লেখা/ছবি সহ empty state (লেখাটা হুবহু কী?), কোনো অংশ ভাঙা বা উধাও, নাকি loader ঘুরতেই থাকে?
2. কোন অবস্থায়: অ্যাপ install করে প্রথমবারই নেট ছাড়া খুলেছিলেন, নাকি আগে নেট সহ ব্যবহার করা অ্যাপে পরে নেট অফ করেছেন? Home খোলা থাকা অবস্থায় নেট অফ করলে, নাকি নেট অফ করে অ্যাপ নতুন করে খুললে?
3. এটা কি DR-035-এর মতোই (প্রথমবার অফলাইনে home-এর empty state দেখতে খারাপ)? মিললে নতুন রিপোর্ট লাগবে না, ওটাই এখনো open। আগে ব্যবহার করা অ্যাপেও হলে সেটা আলাদা, নতুন বাগ।

একটা স্ক্রিনশট দিলে সবচেয়ে সহজ হয়। উত্তর পেলে রিপোর্টটা `/Users/flutter/Documents/GitHub/dua-flutter-v4/bug-list/home.md`-এ লিখব (Dua অ্যাপের নিজের repo-তে, one_ummah-তে নয়)।
