# Exceptions: One Ummah

শুধু One Ummah-র জন্য। ফরম্যাট আর নিয়ম `../project-memory.md`-এ।

## বাগ না (অ্যাপের ডিফল্ট বা টিমের পছন্দ)
- Hadith-এর section তালিকায় বাঁয়ের Badge-এর নম্বর আর লেখার "1/2. Chapter:" একসাথে থাকা টিমের ফরম্যাট — পরিধি: শুধু Home -> Hadith -> বই -> section তালিকা (Dua/Ruqyah-র subcategory-তে দুই রকম নম্বর এই নিয়মে পড়ে না; সেটা টিম বাগ হিসেবে নিয়েছে) — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "Section Number Shown Twice"
- Daily Hadith Card-এর header ("Hadith 444" বড়, নিচে বইয়ের নাম) আর হাদিসের পেজের header-এর সাজানো আলাদা থাকা ঠিক আছে — পরিধি: শুধু Hadith -> Daily Hadith Card বনাম হাদিসের পেজ (Tile-এর নাম আর পেজের Title না মেলা এই নিয়মে পড়ে না; সেগুলো টিম fix করেছে) — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "Daily Hadith Card Header Differs"
- Quran -> Duas-এর অনুবাদ আয়াতের অনুবাদ থেকে হুবহু নেওয়া, তাই শুরু বা শেষে একা উদ্ধৃতি চিহ্ন থাকতে পারে — পরিধি: শুধু Quran -> Duas-এর অনুবাদের যতিচিহ্ন — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "Quranic Dua Translation Has Stray Quote"
- Daily Ayah-এর নিচের বোতামের নাম "Direct" রাখা টিমের পছন্দ — পরিধি: শুধু Quran -> Daily Ayah -> "Direct" — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "Go To Ayah Button Labelled Direct"
- Dua -> Schedule-এর খালি পেজে plan বানানোর Button বা নির্দেশ না থাকা টিমের design — পরিধি: শুধু Dua -> Schedule-এর খালি অবস্থা — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "Empty Schedule Gives No Way To Start"
- All Duas তালিকায় লম্বা নাম এক লাইনে রেখে শেষটা ঝাপসা (fade) করা টিমের design — পরিধি: শুধু Dua -> All Duas তালিকার নাম (অন্য স্ক্রিনে "…" দিয়ে লেখা কাটা এই নিয়মে পড়ে না; সেগুলো টিম fix করেছে) — উৎস: Notion 06/12/26 - bug-hunter, কাটা: "All Duas Titles Faded Out"
- ঘড়ি আর সময় সবসময় ইংরেজি অঙ্কে দেখানো অ্যাপের নিয়ম; কোনো ঘড়ি বা time picker-এ বাংলা (বা অন্য ভাষার) অঙ্ক এলে সেটাই বাগ — পরিধি: সব স্ক্রিনের সময় আর time picker (নম্বর badge বা গণনা নয়) — উৎস: ডেভেলপারের চ্যাট 2026-12-07 ("ক্লকের ল্যাঙ্গুয়েজ … অন্য সব জায়গার মতো সবসময় ইংলিশ রাখো"), fix `149be45e4`

## টিমের সিদ্ধান্ত লাগে (🎨 flag দিয়ে তোলা হয়)
- একই Grid বা Menu-তে icon-এর স্টাইল না মেলা (outline বনাম filled) — পরিধি: সব স্ক্রিন — উৎস: Notion 06/12/26 - bug-hunter, 🎨 দিয়ে তোলা আর fix হয়েছে: "Planner Icon Style Mismatch", "Edit Icon Style Mismatch"
