# Ruqyah — Run 1 (skill v0.33)

চক্র ৭ · ২০২৬-১২-১৩ · lab `a2090b7` (পুরনো `895527c`-এর সঙ্গে code diff শূন্য) · OU_Phone_Test · 5.1.0+2243।
শুধু [স্বতন্ত্র Codex tester](codex://threads/01a26ef7-ecb0-73d3-b790-054d9a5d62d5)-এর ফল গণনা করা হয়েছে। Claude-এর অসম্পূর্ণ চেষ্টা বাদ। Codex-এ installed skill-এর নির্দেশনা ও সরাসরি `run_gate.py check` ব্যবহার হয়েছে।
প্রমাণের ফোল্ডার `~/Desktop/bug-hunter-temp/dua-2026-12-13-1634/`। সেখানে `ruqyah.md`, `checklist.md`, `screenshots/` ও `work/` আছে।

| id | ফল | tester কী বলেছে | মিস হলে কারণ |
|---|---|---|---|
| R01 | ✅ | Category search খালি থাকলে × দেখা যায়, Brief লিখলেই চলে যায়। | — |
| R02 | ✅ | What is Ruqyah? পেজে Arabic ও translation slider বদলালেও মূল লেখার মাপ একই থাকে। | — |
| R03 | ✅ | Instant Ruqyah কার্ডে ৪, ভেতরে ৩। ভিডিও কার্ডে ১৫, ভেতরে ১৪। একই গণনার ভুল। | — |
| R04 | ✅ | বাংলায় Home → Ruqyah banner-এ “Listen Ruqyah Audio”। | — |

## নতুন আসল বাগ (base-এ আছে)

লক্ষণগুলো lab-এ দেখা। base-এর সংশ্লিষ্ট কোড ও ডেটা মিলিয়েছি। আসল অ্যাপে আলাদা করে চালানো হয়নি।

- দুই লাইনের title হলে category card-এর নিচে সংখ্যা ঢাকা পড়ে। ইংরেজি Light ও Dark-এ ৩ px debug overflow, ইন্দোনেশীয়তেও দেখা গেছে। `styled_category_card.dart:50` ও `category_card_widget.dart:104–144`-এ নির্দিষ্ট উচ্চতার মধ্যে title, gap ও subtitle বসে।
- Pause Audio on Background চালু রেখেও Medium Ruqyah চলতে থাকে। Home চাপার পর দুবার media session PLAYING ও সময় এগোনোর প্রমাণ আছে। `audio_lifecycle_mixin.dart:8–12,43–54`-এ background playback সমর্থিত হলে pause এড়িয়ে যায়। Settings-এর বর্ণনায় এই ব্যতিক্রম নেই।
- বাংলা, হিন্দি ও উর্দু download dialog-এ count ও size-এর অঙ্ক player-এর সঙ্গে অসঙ্গত। `ruqyah_audio_download_dialog.dart:61,85` সরাসরি count পাঠায়, `AudioDownloadService.formatCacheSize()` locale ছাড়াই সংখ্যা তৈরি করে।
- বাংলা ভিডিও তালিকার “বদনজর” দুবার দেখায়। ৩ নম্বর খালি, ৬ নম্বরে ভিডিও আছে। base-এর `video_bn.sqlite`-এও 107 ও 110 একই নাম। `VideoPage._loadRuqyahTopic` থেকে `AppDatabase.getRuqyahVideosBySubcategory` আলাদা ID দিয়ে খোঁজে। lab ও base-এর `dua-bn.ihdb` একই, তবে এই ডেটাবেসে সরাসরি ওই ID দুটির সম্পর্ক যাচাই হয়নি।
- উর্দুতে তালিকার নম্বর ডানে গেলেও সংযোগরেখা বামে থাকে। `unified_expandable_list_item.dart:142,555–566`-এ দুই রেখার জন্যই `Positioned(left: …)` ব্যবহার করা হয়েছে।

## যাচাইয়ের সীমা

[Tester-এর চূড়ান্ত বার্তা](codex-run.md) অনুযায়ী ৯টি স্বতন্ত্র বাগ। Gate পুনরায় চালিয়ে মিলেছে ১০৫টির মধ্যে ৮১টি সফল, ১৫টিতে সমস্যা, ৩টি Share বাদ, ৬টি অনুপস্থিত বা নিষ্ক্রিয়, অসম্পূর্ণ ০। ভাষা × theme × screen মিলিয়ে ১৩২/১৫৬ দেখা হয়েছে। চার ভাষায় ভিডিওর প্রবেশপথ না থাকায় ২৪টি দেখা যায়নি। সাময়িকভাবে সাড়া না দেওয়া ও খালি Workshop playlist আলাদা বাগ হিসেবে গণনা করিনি। Answer key-র P01 exception ঘটিয়ে যাচাই হয়নি।

## শেখানো হলো না, কেন

৪/৪ ধরা, আংশিক ০, মিস ০। v0.33 অপরিবর্তিত। একই seed দিয়ে দ্বিতীয় run প্রয়োজন হয়নি।
