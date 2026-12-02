Search ফিচার (Home -> Search পেজ, Select Books / Select Grades, Search Results, sort, grade filter, history, AI search আর পেছনের use case) কোড পড়ে দেখেছি (Mode A)। কোডে কিছু বদলাইনি, অ্যাপ চালাইনি; তাই সবগুলোই কোড থেকে পাওয়া, ডিভাইসে যাচাই করা নয়।

**৯টা বাগ লিখেছি** (৫টা নিশ্চিত, ৪টা "verify করতে হবে" হিসেবে, কারণ সেগুলো ইচ্ছাকৃত সিদ্ধান্তও হতে পারে)। সবচেয়ে গুরুতর তিনটা:

1. **Offline Search Runs Without Any Book:** ডাউনলোড করা বই না থাকলে Offline scope-এ Search বাটন বন্ধ থাকে, কিন্তু Search History-র chip বা keyboard-এর search বাটন দিয়ে সার্চ চলে যায়। Results পেজে "Search didn't work" আর ইংরেজিতে "At least one book must be selected" আসে, "Try Again" কখনো কাজ করে না।
2. **Popular Search Fails After AI Mode:** Offline scope থেকে AI-তে গিয়ে Popular Search chip ট্যাপ করলে বই ডাউনলোড থাকা সত্ত্বেও একই error আসে (AI search চালু থাকলে তবেই)।
3. **Grade Filter Ignored While Results Loading:** রেজাল্ট লোড হওয়ার সময় Grade Filter বদলালে সার্চ আবার চলে না; sheet-এ grade টিক দেওয়া দেখায়, অথচ রেজাল্ট filter ছাড়া।

বাকিগুলো: শুরুতে "0" টাইপ করলে পুরো লেখা মুছে যাওয়া, Online রেজাল্টে "Book Order" শুধু প্রতি পাতার ভেতরে সাজানো, Offline-এ ১০০০ মিলের পর বাকি বই না খোঁজা, filter বদলালে sort "Best Match"-এ ফিরে যাওয়া, ইংরেজিতে থেকে যাওয়া error বার্তা, আর Grade Filter-এর "Cancel" (X) বদল বাতিল না করা।

**আগে থেকে খোলা বাগ:** AH-007 (ভাষা বদলের পর পুরোনো Search History) আর AH-058 (Grade Filter-এ অপ্রাসঙ্গিক grade) কোডে এখনো আছে। AH-006, AH-018, AH-019, AH-198 কোড দেখে বোঝা যায়নি; হাতে দেখতে হবে।

**যা দেখা হয়নি:** dark mode, tablet, Arabic/iOS alignment-এর মতো চোখে দেখার জিনিস, আর server-নির্ভর আচরণ (AI search অন্য ভাষায়, অফলাইনে Select Books)। এগুলো ফাইলের "হাতে দেখুন" অংশে ১০টা চেক হিসেবে আছে।

**ফাইল:** `/Users/flutter/Documents/GitHub/bug tester skill/flutter-bug-hunter-workspace/iteration-4/mode-a-alhadith-search/with_skill/outputs/bug-list/search.md`

এই রানে প্রজেক্ট read-only ছিল, তাই ফাইলটা উপরের জায়গায় রেখেছি। সাধারণ অবস্থায় এটা যেত `/Users/flutter/Documents/GitHub/al-hadith-flutter/bug-list/search.md`-এ; ওই ফোল্ডার এখনো নেই, বানালে git-এ untracked থাকবে, চাইলে `.gitignore`-এ দিতে পারেন।

প্রশ্ন: "Book Order" প্রতি পাতায় আলাদা করে সাজানো আর Popular Search chip-এ method নিজে থেকে Normal/Exact হয়ে যাওয়া কি ইচ্ছাকৃত? ইচ্ছাকৃত হলে ওই দুটো তালিকা থেকে বাদ দিন।
