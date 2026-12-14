# One Ummah manual QA · ২০২৬-১২-১৩

[৮ ডিসেম্বর](https://app.notion.com/p/4304e2b1882680529382c563087854e3) এর ১৩টি আগে থেকেই ছিল। [১৩ ডিসেম্বর](https://app.notion.com/p/4354e2b1882680c8a0fed362376f971c) এর ২৩টি যোগ হয়েছে। টিক দেওয়া ৩০টি ও টিকবিহীন ৬টি উৎসের অবস্থা। বিদ্যমান dataset-এর fixed/open নাম এই checkbox বোঝায়। কোনটি branch-এ পুনরায় দেখা গেল তা আলাদা করে results-এ লিখতে হবে। ভিডিওর timestamp ও link উৎস থেকে নেওয়া, ভিডিও দেখে নতুন সিদ্ধান্ত নেওয়া হয়নি।

[উত্তরপত্র](answers.md) অনুযায়ী ৩৫টি তুলনা। OU-028 ও OU-050 দুটোতেই banner-এর অসমান ফাঁক, প্রথম রিপোর্টে width-ও আছে। S01-এ একসঙ্গে গুনতে হবে।
প্রথম random draw Android-এ সম্পূর্ণ প্রযোজ্য Notification, Quran, Settings + Our Apps ও Collection + Hadith থেকে। নির্বাচিত Notification। কোড snapshot `4eba0af99fe6ab867e4f3b09454900b2f1f40ac9`। Tester-কে শুধু section ও platform scope জানানো হয়। আলাদা Codex chat-এ পুরনো bug list, app reference, উদাহরণ, eval, Notion ও আগের run নিষিদ্ধ।

| উৎস | ID | তুলনা | Notion | শিরোনাম |
|---|---|---|---|---|
| 08/12/2026 | OU-028 | S01 | [x] | Ad Card Spacing & Width |
| 08/12/2026 | OU-029 | S02 | [x] | Card Border & Shadow |
| 08/12/2026 | OU-030 | P01 | [x] | Top Chips Text Overflow & Layout Breaking |
| 08/12/2026 | OU-031 | P02 | [x] | Week & Month Switcher Component |
| 08/12/2026 | OU-032 | N02 | [x] | Notification Status Sync Issue |
| 08/12/2026 | OU-033 | N03 | [x] | Daily Reminder Not Triggering |
| 08/12/2026 | OU-034 | N04 | [x] | Details Screen Background & Shadow |
| 08/12/2026 | OU-035 | N05 | [x] | History Empty State Design |
| 08/12/2026 | OU-036 | H11 | [x] | Modal Transition & Animation Flow |
| 08/12/2026 | OU-037 | Q01 | [x] | Jump Card Content Alignment |
| 08/12/2026 | OU-038 | Q02 | [x] | Button Typography Inconsistency |
| 08/12/2026 | OU-039 | Q03 | [x] | Mushaf Bottom Sheet Styling |
| 08/12/2026 | OU-040 | Q04 | [x] | Button Shape Inconsistency |
| 13/12/26 | OU-041 | H01 | [x] | Mosque Background Image Alignment |
| 13/12/26 | OU-042 | H02 | [x] | Date Hierarchy and Line Break |
| 13/12/26 | OU-043 | H03 | [x] | Location Pill Padding and Icon Size |
| 13/12/26 | OU-044 | H04 | [x] | Location Pill Height and Uneven Spacing |
| 13/12/26 | OU-045 | H05 | [x] | Counter Box Background Color Contrast |
| 13/12/26 | OU-046 | H06 | [x] | Subtitle Multi-line & Text Clipping |
| 13/12/26 | OU-047 | H07 | [x] | Scroll Up Overflow / Limit |
| 13/12/26 | OU-048 | N01 | [x] | Button Text Length |
| 13/12/26 | OU-049 | H12 | [x] | Icon and Text Spacing in Grid Cards |
| 13/12/26 | OU-050 | S01 | [x] | Donation Banner Top and Bottom Margin |
| 13/12/26 | OU-051 | S03 | [x] | Button Icon Contrast Level |
| 13/12/26 | OU-052 | P03 | [x] | Blank Grey Screen on Salah Page |
| 13/12/26 | OU-053 | X01 | [x] | SQLite Exception Crash on Navigation |
| 13/12/26 | OU-054 | H08 | [x] | AM/PM in Prayer Time Card |
| 13/12/26 | OU-055 | P04 | [x] | AM/PM in Prayer Time Card |
| 13/12/26 | OU-056 | P05 | [x] | Date Typography & Text Size |
| 13/12/26 | OU-057 | P06 | [x] | Bangla Date Inclusion |
| 13/12/26 | OU-058 | H09 | [ ] | Banner Capsule Button Alignment |
| 13/12/26 | OU-059 | H10 | [ ] | Bottom Nav Icon & Label Alignment |
| 13/12/26 | OU-060 | C01 | [ ] | Inconsistent Spacing & Gap |
| 13/12/26 | OU-061 | Q06 | [ ] | Three-Dot Menu & Card Padding |
| 13/12/26 | OU-062 | Q05 | [ ] | Excessive Bottom Scroll Spacing |
| 13/12/26 | OU-063 | C02 | [ ] | Empty State Layout & Alignment |

## অগ্রগতি

[Notification-এর ফল](notification/results.md) · v0.34 → v0.35 → v0.37। একই branch-এ তিনটি Codex run শেষ। পূর্ণ মিলের সংখ্যা বাড়েনি। আলাদা Home কাজের ফল [home-results.md](home-results.md)-এ রয়েছে।
