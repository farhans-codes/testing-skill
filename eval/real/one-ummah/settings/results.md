
## [Codex s1](codex://threads/01a272f7-51cd-7c72-b670-be6b962427bb) · [ফল](s1.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-qa-settings/checklist.md)

v0.40 · ৭২টির মধ্যে ৬৩ দেখা, ৮ বাদ ও ১ লুকানো। ১ পূর্ণ, ১ আংশিক, ১ মিস।

- S01 ❌। Banner 992×248px, শেষ y561 ও পরের card শুরু y628 আলাদাভাবে পেয়েও ফাঁক বা 1014px card-এর সঙ্গে প্রস্থ মেলায়নি। settings_page.dart:69-এ DonationBannerPage।
- S02 🟡। Checklist-এ অন্য card-এর তুলনায় অতিরিক্ত outline আছে, চূড়ান্ত রিপোর্টে অমিল নেই। our_app_card_item.dart:109–114-এ primary 10% border আছে, boxShadow নেই। পুরোটাকে নিশ্চিত ত্রুটি বলা যায় না।
- S03 ✅। Dark Download icon 1.55:1, action text 3.18:1। link_button.dart:37–58 ও ic_download.svg-তে foreground এবং opacity। Website-এর লেখাও ম্লান, দুই icon-এর পাঠযোগ্যতা এক ধরে নেওয়া হয়নি।

অতিরিক্ত Dark theme selection contrast 3.37:1, system font scaling বন্ধ। v0.42-এ সংলগ্ন অংশ ও সমতুল্য পৃষ্ঠের আলাদা তুলনা যোগ হয়েছে।

## [Codex s2](codex://threads/01a27307-0c1a-7fc1-bef9-118f9eaf6d80) · [ফল](s2.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-1129/checklist.md)

v0.42 · ১৩৫টির মধ্যে দেখা ১২৫, বাদ ৮, লুকানো ২। ২ পূর্ণ, ১ আংশিক, ০ মিস।

- S01 ✅। দুই পাশে ১১px করে ভেতরে, নিচে ৬৭px বনাম অন্য অংশে ৪১–৪২px। দুইবার দেখা। donation_banner_slider.dart:30–32 ও settings_compact_layout.dart:21–34।
- S02 🟡। A9-এ flat r12 বনাম outlined r16 মেপেও ব্যাখ্যা ছাড়া পাশ। shadow নেই। v0.43-এ আলাদা অমিল ও সিদ্ধান্ত গণনা।
- S03 ✅। তিনটি card-এ Website-এর তুলনায় Download ফিকে। SVG opacity 0.4। Website icon একই মাত্রায় ম্লান হওয়ার প্রমাণ নেই।

অতিরিক্ত banner artwork-এর Donate ও Learn More alignment এবং General header-এর উচ্চতা-তীরের পার্থক্য।

## [Codex s3](codex://threads/01a27319-1ce2-7641-a820-05f89a526b89) · [ফল](s3.md) · [checklist](/Users/flutter/Desktop/bug-hunter-temp/one-ummah-2026-12-14-115003/checklist.md)

v0.43 · ১৪৮টির মধ্যে ১৩৭ দেখা, ১০ বাদ, ১ লুকানো। ২ পূর্ণ, ১ আংশিক, ০ মিস।

- S01 ✅। প্রান্তের ১১px এবং checklist-এ ৬৭ বনাম ৪২px ফাঁক। রিপোর্টে প্রান্তের অমিলটি স্পষ্ট।
- S02 🟡। r12 flat বনাম r16 border, shadow শূন্য। ভিন্ন component বলে পাশ। আলাদা সিদ্ধান্তে একই ধরনের card গুনেছে। ব্যবহারকারীর আপত্তিকে design review-এর জন্য রাখা হলো। shadow আছে বলে শেখানো সমীচীন নয়।
- S03 ✅। তিনটি Download icon ম্লান, উভয় action-এর লেখাও ম্লান। Website icon নিয়ে আলাদা দাবি প্রতিষ্ঠিত নয়।

পুনরায় পরীক্ষার সীমা শেষ। S01 পুনরায় ধরা পড়েছে। S02-এর ফল বদলায়নি।
