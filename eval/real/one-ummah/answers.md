# One Ummah — আসল বাগ (ইউজারের হাতে করা টেস্ট), answer key

উৎস: Notion "08/12/2026 - farhan" আর "13/12/26 - farhan" (BUG LIST)। Branch: `test-automation-after-feeding-bun-hunter` (`4eba0af99`)।
Tester এই ফাইল দেখবে না।

| id | Section (tester run) | Title | কোথায় / কী | প্ল্যাটফর্ম |
|---|---|---|---|---|
| H01 | Home | Mosque Background Image Alignment | Top card: Adjust Hijri Date প্রম্পট খোলা থাকলে মসজিদের ছবি উপরে সরে যায় | — |
| H02 | Home | Date Hierarchy and Line Break | Top card: '13 December' একই লাইনে চেপে যায়; ইংরেজিতে বাংলা তারিখ (design প্রশ্ন) | — |
| H03 | Home | Location Pill Padding and Icon Size | Location pill-এ লেখার উপরে-নিচে বেশি padding, অ্যারো খুব ছোট | iOS |
| H04 | Home | Location Pill Height and Uneven Spacing | pill উঁচু, দুই পাশের gap অসমান | Android |
| H05 | Home | Counter Box Background Color Contrast | Ramadan countdown-এর বক্স খুব গাঢ় | — |
| H06 | Home | Subtitle Multi-line & Text Clipping | Feature কার্ডের subtitle দুই লাইনে, 'Gregorian'-এর g কেটে যায় | — |
| H07 | Home | Scroll Up Overflow / Limit | scroll করলে Salah Tracker বেশি উপরে উঠে যায় | — |
| H08 | Home | AM/PM in Prayer Time Card | Home-এর prayer card আর widget-এ AM/PM (design সিদ্ধান্ত) | — |
| H09 | Home | Banner Capsule Button Alignment | banner-এর ক্যাপসুল বাটনে লেখা আর অ্যারো মাঝখানে নয় | — |
| H10 | Home | Bottom Nav Icon & Label Alignment | Quran icon ছোট, label একটু উপরে | — |
| H11 | Home | Hijri Adjust Modal Transition | Adjust Hijri ডায়ালগ খোলার সময় আগেরটার সাথে overlap | — |
| H12 | Home (Quick Access) | Icon and Text Spacing in Grid Cards | Quran/Hadith/Dua quick access কার্ডে icon-লেখা গায়ে লাগা, বাড়তি vertical gap | — |
| N01 | Notification | Button Text Length | Notification Center-এ 'Allow Notifications' বাটন বড় (design সিদ্ধান্ত) | — |
| N02 | Notification | Notification Status Sync Issue | permission দেওয়ার পরও warning, অথচ salah list-এ সব icon on | — |
| N03 | Notification | Daily Reminder Not Triggering | daily reminder সময় পার হলেও আসে না | — |
| N04 | Notification | Details Screen Background & Shadow | notification details-এর background অ্যাপের মানের সাথে মেলে না, shadow | — |
| N05 | Notification | History Empty State Design | history-র খালি অবস্থা অসম্পূর্ণ দেখায় | — |
| S01 | Settings + Our Apps | Ad/Donation Banner Spacing & Width | Settings-এর banner-এর নিচে বেশি gap, width অপশন কার্ডের সাথে মেলে না | — |
| S02 | Settings + Our Apps | Our Apps Card Border & Shadow | কার্ডে স্পষ্ট border আর shadow, অ্যাপের বাকি অংশের সাথে মেলে না | — |
| S03 | Settings + Our Apps | Button Icon Contrast Level | Our Apps-এর Download/Website আইকন খুব হালকা | — |
| P01 | Salah + Calendar | Top Chips Text Overflow | Salah-এর method আর location chip লম্বা লেখায় layout ভাঙে | — |
| P02 | Salah + Calendar | Week & Month Switcher | Week/Month আলাদা বাটন, tab bar নয় | — |
| P03 | Salah + Calendar | Blank Grey Screen on Salah Page | Salah পেজ পুরো ধূসর হয়ে আটকে থাকে | iOS |
| P04 | Salah + Calendar | AM/PM in Islamic Calendar card | Islamic Calendar top card-এ AM/PM | — |
| P05 | Salah + Calendar | Date Typography & Text Size | Islamic Calendar top card-এর লেখা Home/Salah-এর চেয়ে অনেক ছোট | — |
| P06 | Salah + Calendar | Bangla Date Inclusion | Calendar card-এ বাংলা তারিখ রাখা হবে কিনা (design প্রশ্ন) | — |
| Q01 | Quran | Jump Card Content Alignment | Quick access "Jump" কার্ডে icon-লেখার নিচে বাড়তি ফাঁকা | — |
| Q02 | Quran | Button Typography Inconsistency | Jump sheet-এর দুই বাটনের লেখার size আলাদা | — |
| Q03 | Quran | Mushaf Bottom Sheet Styling | Mushaf sheet-এর রং/style অ্যাপের বাকি sheet-এর মতো নয় | — |
| Q04 | Quran | Button Shape Inconsistency | কোথাও গোল, কোথাও চৌকো বাটন | — |
| Q05 | Quran | Excessive Bottom Scroll Spacing | সুরা/Hizb/Juz/Page তালিকার শেষে বাড়তি ফাঁকা | — |
| Q06 | Quran | Daily Ayah Three-Dot Menu & Padding | Daily Ayah কার্ডে three-dot কোণে বেশি সরে, padding অসমান | — |
| C01 | Collection + Hadith | Collection Inconsistent Spacing | Collection-এ app bar → banner → tab → search → তালিকার gap অসমান | — |
| C02 | Collection + Hadith | Hadith Downloaded Empty State Layout | Hadith Downloaded-এর খালি অবস্থার layout ঠিক নেই | — |
| X01 | Nav (iOS) | SQLite Exception Crash on Navigation | Quran/Hadith/Dua খুললে `no such table: schedule_plans` | iOS |
| H13 | Home | System Navigation Bar Background Color | নিচের home indicator এলাকায় সাদা পট্টি | iOS |
| H14 | Home (tablet) | Date Text Line Wrapping | tablet-এ 'Monday, 4 Rajab' জায়গা থাকতেও দুই লাইনে | tablet |
| H15 | Home (tablet) | Donation Banner Card Width | tablet-এ banner বাকি card-এর চেয়ে সরু | tablet |
| O01 | Onboarding | Tablet Onboarding Layout | tablet-এ onboarding অগোছালো | tablet |
| O02 | Onboarding | Screen Auto-Rotation | onboarding portrait-এ আটকানো | — |
| P07 | Salah + Calendar | Prayer Card Tappable Area | Salah tracker-এ পুরো card চাপলেই mark/unmark | — |
| N06 | Notification | Prayer Time Notification Missing | Fajr-এর notification আসে না | Android |
| N07 | Notification | Daily Reminder Notification Missing | daily reminder আসে না | iOS |
| N08 | Notification | Daily Reminder Tap Redirection | notification চাপলে শুধু অ্যাপ খোলে | — |
| N09 | Notification | Durud Reminder Switch State Sync | তালিকায় On, Manage-এ Off; Off থাকলেও notification; বারবার toggle-এ error | — |
| S04 | Settings + Our Apps | Advertisement Banner Layout (tablet) | tablet Settings-এ banner পুরো চওড়া নয় | tablet |

মোট ৪৬টা (১৪/১২-তে Video 4, 5 থেকে ১১টা যোগ; এগুলো এখন skill-এর knowledge base-এও আছে: OU-064…OU-074)।
