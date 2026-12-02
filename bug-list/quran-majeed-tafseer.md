> টেস্ট: 2026-12-02 · Mode C (ফোনে লাইভ টেস্ট) · Oppo CPH2223 (Android) · Quran Majeed v7.1.0 · ভাষা English, light theme

# 🕌 Quran

### 📚 Tafseer Detail Page

- [ ] **[Selected Tafseer Tab Disappears Offline]** - **Path:** Home -> Surah -> Ayah Menu (⋯) -> See Tafseer. "Read without downloading" দিয়ে একটা tafseer (যেমন Muyassar) যোগ করার পর অফলাইনে এমন সূরার tafseer খুললে যা আগে খোলা হয়নি, ওই tafseer-এর tab পুরো উধাও হয়ে যায় (৩টা tab থেকে ২টা) আর "No internet connection" দেখায় "Add More" tab-এর ভেতরে; অথচ Tafseer list-এ সেটা তখনো টিক দেওয়া, নেট ফিরলে tab ফিরে আসে। (বেছে নেওয়া tab থাকবে, তার ভেতরেই offline বার্তা আর Download-এর অপশন দেখাবে)।
  - 🔎 প্যাটার্ন: Offline / Empty state (≈QM-009) · পুনরায় ঘটে: ২/২ (Al-Faatiha 1:4, Al-Baqara 2:1)
  - 📸 ![অফলাইনে Muyassar tab নেই, "Add More"-এ offline বার্তা](screenshots/tafseer-01-tab-missing-offline.jpg) ![নেট ফিরলে tab ফিরে এসেছে](screenshots/tafseer-02-tab-back-online.jpg)

- [ ] **[Copy Tafseer Active on Offline Empty State]** - **Path:** Home -> Surah -> Ayah Menu (⋯) -> See Tafseer -> Floating Button -> Copy Tafseer. অফলাইনে tafseer লোড না হলেও Floating Button-এর Copy চাপা যায়, আর generic "Failed to load tafseer. Please try again." toast আসে। (কপি করার কিছু না থাকলে Copy/Share নিষ্ক্রিয় থাকবে, বা বার্তায় নেট না থাকার কথা বলবে)।
  - 🔎 প্যাটার্ন: Offline / Empty state (QM-003, এখনো খোলা) · পুনরায় ঘটে: একবারই
  - 📸 ![offline empty state-এ Copy-র পর generic Toast](screenshots/tafseer-03-copy-on-offline-empty.jpg)

- [ ] **[Tafseer Text Hidden Under Floating Button]** - **Path:** Home -> Surah -> Ayah Menu (⋯) -> See Tafseer. লম্বা tafseer-এ (Ibn Kathir) নিচের লাইনগুলোর ডান অংশ Floating Button-এর নিচে ঢাকা পড়ে; বাটনের মেনু খুললে পেছনে scrim নেই, তাই tafseer-এর লেখা আর মেনুর label মিশে যায়। (Body-র নিচে Floating Button-এর সমান padding, মেনু খোলা অবস্থায় পেছনে scrim)।
  - 🔎 প্যাটার্ন: UI consistency / Layout (তালিকার বাইরে) · পুনরায় ঘটে: ২/২
  - 📸 ![নিচের লাইনের ডান অংশ বাটনের নিচে](screenshots/tafseer-05-text-under-button.jpg) ![মেনু খোলা, পেছনে scrim নেই](screenshots/tafseer-06-menu-no-scrim.jpg)

- [ ] **[Copy Toast Overlapped by Floating Button]** - **Path:** Home -> Surah -> Ayah Menu (⋯) -> See Tafseer -> Floating Button -> Copy Tafseer. "Tafseer copied to clipboard" toast-এর ডান অংশ Floating Button-এর নিচে ঢাকা পড়ে; Android 13+-এ system-এর নিজের clipboard preview-ও আসে, ফলে একই কাজে দুবার feedback। (Toast বাটনের উপরে বা পাশে দেখাবে; Android 13+-এ অ্যাপের নিজের toast বাদ)।
  - 🔎 প্যাটার্ন: UI consistency / Layout (তালিকার বাইরে) · পুনরায় ঘটে: ২/২ · অন্য প্ল্যাটফর্মে দেখা হয়নি
  - 📸 ![Toast-এর ডান অংশ বাটনের নিচে](screenshots/tafseer-04-toast-under-button.jpg)

### 📋 Tafseer List

- [ ] **[Section Count Not Updated on Search]** - **Path:** Home -> Drawer -> Settings -> Tafseer -> Search. Search-এ "kathir" লিখলে নিচে অল্প কয়েকটা tafseer থাকে, কিন্তু হেডারে তখনো "Available for Download (19)" দেখায়। (Search-এর ফলাফল অনুযায়ী সংখ্যা বদলাবে)।
  - 🔎 প্যাটার্ন: তালিকার বাইরে · পুনরায় ঘটে: ২/২ (search "kathir" ও শুধু space)

---

## আগে থেকে জানা, আবার দেখুন

**খোলা বাগ**
- QM-003 (generic "Failed to load tafseer"): offline Copy-র toast-এ এখনো আছে।

**দেখে fix মনে হয়** (হাতে নিশ্চিত করে Notion-এ টিক দিন)
- QM-009 (offline empty state): এখন "No internet connection" + illustration + "Choose Tafseer" বাটন দেখায়।

**fixed, রিগ্রেশন দেখুন**
- QM-084…087, QM-108, QM-109 (Tafseer list / detail typography): ভাঙা দেখা যায়নি। Tafseer-এর default font 15, Translation-এর 17; Arabic tafseer-এর body ছোট আর ঘন লাগে। কাছাকাছি: QM-108 (আলাদা উপসর্গ)।

## যা টেস্ট হয়েছে

Tafseer list-এ search (ফল নেই, "kathir", শুধু space, "Bangla") · See Tafseer খোলা · Add More দিয়ে online tafseer যোগ · swipe করে আয়াত বদল · Copy Tafseer · অফলাইন: tab, Copy, Choose Tafseer, checkbox · নেট ফিরিয়ে recovery (ঠিক আছে) · Tafseer font 12 ও 36 (wrap ঠিক আছে) · back দিয়ে Quick Tools বন্ধ।

## হাতে দেখুন

- সিস্টেম font বড় করে Tafseer (এই Oppo ফোন adb দিয়ে বদলাতে দেয় না)।
- Tafseer download: চলাকালে cancel / back / নেট বন্ধ (ডেটা খরচ এড়াতে করা হয়নি)।
- Share (অন্য অ্যাপে পাঠানো), Create Note সেভ, কপি হওয়া লেখার পুরো কনটেন্ট।
- dark mode, বাংলা/উর্দু ভাষায় Tafseer, iPhone/iPad।
- Search-এ "Bangla" লিখলে কিছু আসে না যদিও "Bengali" group আছে; ভাষার নামে search হওয়ার কথা কিনা নিশ্চিত না।
