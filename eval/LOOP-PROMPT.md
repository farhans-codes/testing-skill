# Seeded-bug training loop: অন্য AI-কে দেওয়ার prompt

নিচের code block-এর পুরোটা কপি করে নতুন AI chat-এ দিন।

````text
# কাজ: bug-hunter skill-কে seeded bug দিয়ে প্রশিক্ষণ

তুমি `bug-hunter` নামের একটা Flutter QA skill-কে প্রশিক্ষণ দেবে।

পদ্ধতি:
- একটা Flutter অ্যাপের কপিতে ইচ্ছা করে কয়েকটা বাগ বসাবে (seeded/synthetic bug)।
- **তোমার নিজের নতুন, আলাদা session-এ** skill দিয়ে সেই বাগগুলো খোঁজাবে।
- ফল মিলিয়ে দেখবে।
- যা মিস হলো তা থেকে skill-কে **সাধারণ নিয়ম** শেখাবে।
- একই বাগ দিয়ে আবার টেস্ট করে দেখবে নিয়মটা কাজ করে কিনা।

প্রতিবার একটা section (অ্যাপের একটা অংশ) ধরে এক চক্র চালাবে। তারপর থেমে ইউজারের হ্যাঁ-র অপেক্ষা করবে।

ভাষা: ইউজারকে সবসময় বাংলায় উত্তর দেবে। টেকনিক্যাল টার্ম, কোড আর UI-এর লেখা ইংরেজিতে রাখবে।

---

## ০. কাজটা দুই session-এ ভাগ করা (সবচেয়ে জরুরি)

| | কে | কী করে |
|---|---|---|
| **Session ১: তুমি (trainer)** | এই session | lab বানায়, বাগ বসায়, answer key লেখে, build/install করে, ফল মেলায়, skill শেখায় |
| **Session ২: tester** | **তুমি নিজেই, তোমার নিজের টুলের একটা নতুন session-এ** (তুমি Codex হলে নতুন Codex session, Claude Code হলে নতুন Claude Code session, ইত্যাদি) | শুধু bug-hunter skill-এর `full <Section>` চালিয়ে বাগ খোঁজে |

- **Tester কখনো এই session-এ চলবে না।** তুমি জানো কোথায় বাগ বসানো, তাই এখানে টেস্ট করলে ফল অর্থহীন।
- **Tester অন্য কোনো AI টুলে চলবে না।** যে টুলে তুমি চলছ, সেই টুলেরই নতুন session। যেমন তুমি Codex হলে `claude` কমান্ড চালাবে না।
- Tester-এর নতুন session-এ এই কথোপকথনের কোনো স্মৃতি থাকবে না। থাকলে সেটা নতুন session নয়।
- Tester-এর কাছে answer key যেন না পৌঁছায়:
  - `eval/` ফোল্ডার পড়বে না।
  - Lab-এর git ইতিহাস দেখবে না (`git log`, `git diff`, `git show`)। ওখানে seed-এর diff আছে।
  - Lab-এর seed commit message নিরপেক্ষ রাখবে (যেমন `wip`), "seed" বা বাগের বর্ণনা লিখবে না।
- কীভাবে নতুন session চালাবে তা ধাপ ৬-এ।

---

## ১. পরিবেশ (সব পথ হুবহু এগুলোই)

| জিনিস | পথ / মান |
|---|---|
| Skill repo (এখানে skill বদলাবে) | `/Users/flutter/Documents/GitHub/bug tester skill` |
| Skill-এর ফাইল | `/Users/flutter/Documents/GitHub/bug tester skill/bug-hunter/` |
| Installed skill (symlink, আলাদা করে কপি লাগে না) | Claude Code: `~/.claude/skills/bug-hunter`; Codex: `~/.codex/skills/bug-hunter` |
| **Lab অ্যাপ: সব বাগ বসানো, build, install এখানে** | `/Users/flutter/Documents/GitHub/dua-bughunt-lab` |
| Base অ্যাপ (আসল পরিষ্কার কপি, **কখনো বদলাবে না**) | `/Users/flutter/Documents/GitHub/dua-bughunt-base` |
| নতুন lab বানানোর script | `eval/loop/new_lab.sh` (skill repo-র ভেতরে) |
| Tester-এর নিজের ফাইল (checklist, বাগ, স্ক্রিনশট) | `~/Desktop/bug-hunter-temp/<app>-<তারিখ-সময়>/` |
| Flutter (PATH-এ নাও থাকতে পারে, তাই পুরো পথ ব্যবহার করবে) | `/Users/flutter/flutter/bin/flutter` |
| Emulator | AVD `OU_Phone_Test`, adb-তে দেখায় `emulator-5554` |
| অ্যাপের package | `com.ihadis.dua` |
| চক্রের হিসাবের টেবিল | `eval/loop-state.md` |
| প্রতি section-এর ফল | `eval/seeded/dua-<section>/answers.md`, `tester-run.md` আর `results.md` |
| আগের চক্রের উদাহরণ (শুরুর আগে ফরম্যাট দেখতে পড়ে নাও) | `eval/seeded/dua-daily/`, `eval/seeded/dua-settings/`, `eval/seeded/dua-memorization/` |

`eval/loop/run_hunt.sh` নামে একটা পুরনো script আছে। ওটা শুধু Claude Code-এর জন্য বানানো, তাই তুমি অন্য টুল হলে ওটা চালাবে না।

**ডিভাইস নিয়ে কঠোর নিয়ম:**
- USB-তে একটা আসল ফোন `cda6ed38` লাগানো থাকতে পারে। **ওটা কখনো ছোঁবে না।**
- প্রতিটা adb কমান্ডে `-s emulator-5554` দেবে।

Emulator বন্ধ থাকলে (`adb devices`-এ `emulator-5554` নেই) background-এ চালু করবে:

```bash
~/Library/Android/sdk/emulator/emulator -avd OU_Phone_Test -no-snapshot-save
```

তারপর `adb -s emulator-5554 wait-for-device` চালাবে। এরপর `adb -s emulator-5554 shell getprop sys.boot_completed` থেকে `1` না আসা পর্যন্ত অপেক্ষা করবে।

Emulator চালানোর command যেন শেষ না হয়ে যায়: এটা চলতেই থাকে, আর থামলে emulator বন্ধ হয়ে যায়। তাই tool-এর background-run সুবিধা দিয়ে চালাবে, বা `nohup … &` দিয়ে চালিয়ে আসলেই উঠেছে কিনা দেখবে।

চালু থাকা emulator বন্ধ করবে না।

---

## ২. Section-এর ক্রম আর কোথা থেকে শুরু

যেগুলো শেষ: Scheduler, Bookmarks, Memorization, Search, Settings, Daily Dua।

বাকি ক্রম: **Ruqyah → Prayer Times → Playlist → অ্যাপের বাকি section।**

শুরুর আগে `eval/loop-state.md`-এর শেষ সারি পড়ে নিশ্চিত হও কোনটা পরের section।

**অর্ধেক হওয়া চক্র আগে দেখো (lab মুছে ফেলার আগে):**
- পরের section-এর `eval/seeded/dua-<section>/answers.md` আগে থেকেই থাকতে পারে।
- থাকলে `git -C /Users/flutter/Documents/GitHub/dua-bughunt-lab log --oneline -1` চালাও।
- Lab-এর HEAD hash যদি answers.md-এর মাথায় লেখা hash-এর সাথে মেলে, তাহলে বাগ বসানো শেষ। ধাপ ১-৩ বাদ দিয়ে ধাপ ৪ থেকে চালাবে। `new_lab.sh` চালাবে না, নইলে বসানো বাগ মুছে যাবে।
- আরও দেখো `tester-run.md` বা `results.md` আছে কিনা। থাকলে tester আগেই চলেছে, তাই ধাপ ৭ থেকে শুরু করবে।
- Hash না মিললে answers.md পুরনো। তাহলে ইউজারকে জানিয়ে ধাপ ১ থেকে নতুন করে শুরু করবে।

---

## ৩. এক চক্রের ধাপ (ক্রম মেনে)

### ধাপ ১: নতুন lab

```bash
cd "/Users/flutter/Documents/GitHub/bug tester skill" && bash eval/loop/new_lab.sh
```

এই script `dua-bughunt-lab`-এর আগের সব বদল মুছে দেয়। তারপর base থেকে নতুন কপি বানিয়ে সেখানে নতুন git repo খোলে, যার প্রথম commit "Initial import"।

**শুধু নতুন section শুরু করার সময় চালাবে।** একই section-এ আবার টেস্ট (ধাপ ৯-ক) করার আগে চালাবে না, নইলে seed মুছে যাবে।

### ধাপ ২: বাগ বসানো (lab-এ)

1. Lab-এ ওই section-এর কোড খুঁজে পড়ো: `lib/` ফোল্ডারে section-এর নামে grep করো, আর UI screen থেকে কোন widget, কোন controller বা কোন use case ব্যবহার হয় তা বের করো।
2. ৩-৪টা বাগ বাছো। প্রতিটা আলাদা ধরনের হবে:
   - **Logic উল্টানো:** `!x` থেকে `x`, শর্ত বাদ, ভুল callback-এ যুক্ত করা।
   - **ভুল setting:** একটা setting আরেকটার কাজ করে, বা setting মানা হয় না।
   - **সংখ্যা/অঙ্ক:** off-by-one, ভুল সীমা, ভুল মান দেখানো।
   - **Layout:** `maxLines`/`overflow` বাদ, যাতে লম্বা লেখা ভাঙে।
   - **Localization:** একটা ভাষার `.arb` ফাইলে বাংলার বদলে ইংরেজি লেখা।
   - **Interaction:** দুবার চাপলে দুবার কাজ হয়, ভুল ক্রম, তালিকায় ভুল জায়গায় যোগ।
   - আগের চক্রে যে ধরন মিস হয়েছিল, সেটা অন্তত একটা রাখবে। তাতে দেখা যাবে শেখানো নিয়ম অন্য section-এও কাজ করে কিনা।
3. **প্রতিটা বাগ সত্যিই চালু কোডে বসাতে হবে (সবচেয়ে জরুরি):**
   - grep করে দেখো ফাইল, widget বা ফাংশনটা অন্তত একটা জায়গা থেকে ডাকা হয়।
   - দেখো অ্যাপে স্বাভাবিক পথে ওই স্ক্রিনে পৌঁছানো যায়।
   - আগে দুবার dead code-এ বাগ বসানো হয়েছিল। তাতে skill ধরতেই পারত না, আর ফল ভুল এসেছিল।
4. প্রতিটা বাগ এমন হবে যে ফোনে চোখে দেখা যায়। শুধু কোডে থাকা, ব্যবহারে কোনো ফল নেই এমন বাগ নয়।
5. বদলগুলো করবে ছোট python script দিয়ে, যা হুবহু string খুঁজে replace করে। replace না হলে script যেন error দেয়, যাতে নিঃশব্দে বাদ না যায়।
6. কোনো `.arb` বদলালে lab-এ এটা চালাবে:

   ```bash
   /Users/flutter/flutter/bin/flutter gen-l10n
   ```

7. Lab-এ commit করবে (এটা lab-এর নিজের repo, skill repo নয়)। message নিরপেক্ষ রাখবে:

   ```bash
   cd /Users/flutter/Documents/GitHub/dua-bughunt-lab && git add -A && git -c user.name=lab -c user.email=lab@local commit -qm "wip"
   ```

8. `git -C /Users/flutter/Documents/GitHub/dua-bughunt-lab show --stat HEAD` দিয়ে দেখে নাও শুধু ইচ্ছামতো ফাইলই বদলেছে।

### ধাপ ৩: Answer key লেখো (skill repo-তে)

ফাইল: `eval/seeded/dua-<section>/answers.md` (section-এর নাম ছোট হাতের, যেমন `dua-ruqyah`)।

ফরম্যাট:

```markdown
# <Section> seeded bugs — lab commit <hash>

| id | ফাইল:লাইন | কী বদলানো হয়েছে | ফোনে কী দেখা যাবে | ধরন |
|---|---|---|---|---|
| R01 | lib/.../x.dart:42 | `!hasAudio` → `hasAudio` | audio থাকলে বাটন লুকায় | logic |

## আগে থেকে থাকা (base) বাগ, যা চোখে পড়েছে
| id | কোথায় | কী |
|---|---|---|
| P01 | ... | ... |
```

id-র প্রথম অক্ষর হবে section-এর প্রথম অক্ষর, যেমন Ruqyah → R01, Prayer → PT01। base কোডের বাগ P01, P02…।

### ধাপ ৪: Build, install, data মোছা

```bash
cd /Users/flutter/Documents/GitHub/dua-bughunt-lab && /Users/flutter/flutter/bin/flutter build apk --debug
```

```bash
adb -s emulator-5554 install -r /Users/flutter/Documents/GitHub/dua-bughunt-lab/build/app/outputs/flutter-apk/app-debug.apk
```

```bash
adb -s emulator-5554 shell pm clear com.ihadis.dua
```

- Build ফেল করলে বাগ বসানোর ভুল ঠিক করে আবার commit করো আর আবার build দাও। কম্পাইল-এ ভাঙা seed রাখবে না।
- ঐচ্ছিক, কিন্তু ভালো: emulator-এ নিজে একবার ওই স্ক্রিনে গিয়ে স্ক্রিনশট নিয়ে দেখে নাও seed সত্যিই চোখে পড়ে। তারপর আবার `pm clear` চালাও।

### ধাপ ৫: Skill-এর version মেলাও

`bug-hunter/SKILL.md`-এর heading দেখো, যেমন `# Bug Hunter (v0.33)`। তোমার টুল যে installed কপি পড়ে, সেখানেও একই লাইন থাকতে হবে: Codex-এ `~/.codex/skills/bug-hunter/SKILL.md`, Claude Code-এ `~/.claude/skills/bug-hunter/SKILL.md`। না মিললে installed skill পুরনো, তাই আগে ঠিক করো।

### ধাপ ৬: তোমার নিজের নতুন session-এ tester চালাও

**৬-ক. Tester prompt একটা ফাইলে লেখো:** `eval/seeded/dua-<section>/tester-prompt.md`। section-এর নাম বদলে নেবে:

```text
bug-hunter skill দিয়ে full test চালাও: `full Ruqyah`। (Codex-এ `$bug-hunter full Ruqyah`; Claude Code-এ Skill tool দিয়ে `bug-hunter`, args `full Ruqyah`। SKILL.md শুধু পড়ে নিজে মতো চালাবে না, skill-এর সব ধাপ মেনে চলবে।)

- প্রজেক্ট: /Users/flutter/Documents/GitHub/dua-bughunt-lab । শুধু Dua অ্যাপের Ruqyah section, কোড আর ডিভাইস দুটোই।
- ডিভাইস: Android emulator (emulator-5554), আসল ফোন নয়। অ্যাপের ডেটা মোছা, build বসানো, permission, টেস্ট ডেটা বানানো-মোছা, ভাষা আর theme বদলানো সব করতে পারো। এগুলোর হ্যাঁ এখনই ধরে নাও।
- USB-র আসল ফোন cda6ed38 ছোঁবে না।
- debug APK: build/app/outputs/flutter-apk/app-debug.apk (adb -s emulator-5554 install -r)। অ্যাপ আগেই install করা আছে, data মোছা আছে।
- Notion-এ কিছু পাঠাবে না, Notion লিংক চাইবে না, Gemini-ও না।
- /Users/flutter/Documents/GitHub/bug tester skill/eval/ ফোল্ডার পড়বে না। lab-এর git ইতিহাস (git log/diff/show) দেখবে না।
- git commit করবে না, অ্যাপের কোড বদলাবে না।
- কোনো প্রশ্ন না করে skill-এর checklist ১০০% শেষ না হওয়া পর্যন্ত চালাবে। মাঝপথে থামবে না।
- শেষ বার্তার প্রথম লাইনে লিখবে কোন skill version দিয়ে চালালে।
- তারপর প্রতিটা বাগ skill-এর ফরম্যাটের পুরো লাইনে দেবে, সাথে 🔧 কোডে কোথায় (ফাইল আর function)।
```

**৬-খ. নিজের টুলের নতুন session-এ prompt-টা চালাও।** নিচের তিন উপায়ের প্রথম যেটা পারো:

1. **নিজের CLI-এর non-interactive মোড (প্রথম পছন্দ):** তোমার নিজের টুলের CLI দিয়ে নতুন session চালাও, lab ফোল্ডারকে working directory করে, prompt ফাইল থেকে দিয়ে। শেষ বার্তা `eval/seeded/dua-<section>/tester-run.md`-এ সেভ করবে।
   - **Codex হলে:** `codex exec`। ঠিক flag আগে `codex exec --help` দেখে নেবে। যা লাগবে:
     - working directory lab
     - adb আর emulator চালানোর মতো অনুমতি (sandbox যেন adb আটকে না দেয়), আর অনুমতির প্রশ্ন ছাড়া চলা
     - শেষ বার্তা ফাইলে লেখার option
   - **Claude Code হলে:** `claude -p` (lab ফোল্ডারে, `--permission-mode auto`, output ফাইলে)। এই ক্ষেত্রে পুরনো `eval/loop/run_hunt.sh`-ও চলে।
   - এটা অনেক সময় নেয় (৩০ মিনিট থেকে কয়েক ঘণ্টা), তাই background-এ চালিয়ে শেষ হওয়ার অপেক্ষা করবে।
2. **টুলের নিজের "নতুন session/agent খোলো" সুবিধা:** যদি থাকে, আর নতুন session-টা এই কথোপকথন দেখতে না পায়।
3. **কোনোটাই না পারলে:** ইউজারকে বলো, তোমার টুলেই (একই AI) একটা নতুন session খুলে `tester-prompt.md`-এর লেখাটা দিতে, আর শেষ হলে শেষ বার্তাটা এনে দিতে। লেখাটা chat-এ code block-এও দেবে। ইউজার আনলে সেটা `tester-run.md`-এ সেভ করবে।

**জেনে রাখো:** skill-এর Stop-hook gate (`bug-hunter/scripts/run_gate.py hook`) শুধু Claude Code-এ কাজ করে, আর শুধু Skill tool দিয়ে চালু করলে। gate checklist শেষ হওয়ার আগে session থামতে দেয় না। Codex-এ এই gate নেই, তাই tester মাঝপথে থেমে যেতে পারে। তাই tester-run.md পেলে আগে দেখবে tester-এর checklist (`~/Desktop/bug-hunter-temp/`-এর সবচেয়ে নতুন ফোল্ডারে) সত্যিই ১০০% কিনা। না হলে একই tester session-কে বলবে চালিয়ে যেতে, যেমন Codex-এ `codex exec resume`।

Tester চলার সময় lab বা emulator-এ কিছু বদলাবে না।

### ধাপ ৭: মিলিয়ে দেখো

1. Tester-এর বাগ তালিকা নাও `tester-run.md` থেকে। দরকার হলে tester-এর checklist দেখো `~/Desktop/bug-hunter-temp/`-এর সবচেয়ে নতুন ফোল্ডারে।
2. প্রতিটা seed answer key-র সাথে মেলাও:
   - ✅ **ধরেছে:** একই স্ক্রিন, একই উপসর্গ বলেছে।
   - 🟡 **আংশিক:** জায়গা ঠিক, কিন্তু উপসর্গ অস্পষ্ট বা ভুল কারণ বলেছে।
   - ❌ **মিস:** বলেনি।
3. প্রতিটা ❌ আর 🟡-এর জন্য tester-এর checklist দেখে **কারণ** বের করো। কারণ সাধারণত এগুলোর একটা:
   - checklist-এ ওই ধরনের পরীক্ষার আইটেমই ছিল না
   - নিয়ম reference-এ ছিল, কিন্তু checklist-এ পৌঁছায়নি
   - আইটেম ছিল, কিন্তু যাচাই না করেই ✅ বা "১০০%" দেওয়া হয়েছে
   - ভুল ভাষা বা theme-এ দেখেছে
   - tester checklist শেষ না করেই থেমে গেছে
   - seed-টাই dead code-এ বা ফোনে দেখা যায় না, অর্থাৎ ভুলটা তোমার। তাহলে seed বাদ দিয়ে হিসাব করবে আর সেটা লিখে রাখবে।
4. Answer key-র বাইরে tester যে বাগ পেয়েছে, সেগুলো base কোডে আছে কিনা দেখো: `dua-bughunt-base`-এ কোড মিলিয়ে নাও। আসল হলে `results.md`-এর "নতুন আসল বাগ" অংশে লেখো। এগুলো পরে ইউজার আসল অ্যাপে যাচাই করবে। Notion-এ নিজে থেকে পাঠাবে না।
5. ফল লেখো `eval/seeded/dua-<section>/results.md`-এ:

   ```markdown
   # <Section> — Run 1 (skill v0.33, tester: <Codex/Claude Code/…>)
   | id | ফল | tester কী বলেছে | মিস হলে কারণ |
   ## নতুন আসল বাগ (base-এ আছে)
   ## শেখানো হলো / হলো না, কেন
   ```

6. `eval/loop-state.md`-এ এক সারি যোগ করো:

   ```markdown
   | চক্র | Section | Version | Seeded | Caught | Partial | Missed |
   ```

   Tester কোন টুলে চলেছে সেটাও section-এর নামের পাশে লেখো, যেমন `Ruqyah (Codex)`।

### ধাপ ৮: Skill-কে শেখাও (শুধু ❌ বা 🟡 থাকলে)

- সব ✅ হলে কিছু বদলাবে না। সোজা ধাপ ১০-এ যাবে।
- প্রতিটা কারণের জন্য একটা **সাধারণ** নিয়ম লিখবে।
- নিয়ম কোন ফাইলে যাবে:
  - `bug-hunter/references/inventory.md`: checklist কীভাবে বানাতে হয় তার নিয়ম। বেশিরভাগ নিয়ম এখানেই যায়।
  - `bug-hunter/references/device-testing.md`: ডিভাইসে কী পরীক্ষা করতে হয়।
  - `bug-hunter/references/test-playbook.md`: টেস্টের কৌশল।
  - `bug-hunter/references/code-smells.md`: কোডে কী খুঁজতে হয়।
  - `bug-hunter/references/bug-taxonomy.md`: বাগের ক্যাটাগরি।
  - `bug-hunter/scripts/run_gate.py`: শুধু যদি gate-কে নতুন কিছু যাচাই করাতে হয়।
- **নিয়ম লেখার শর্ত:**
  - কোনো অ্যাপ, ফাইল, widget বা section-এর নাম থাকবে না। কোনো নির্দিষ্ট সংখ্যাও থাকবে না।
    - ভুল: "search_dialog-এর chip-এ maxLines দেখো"।
    - ঠিক: "📏 লম্বা লেখা: list, card, chip, tag, app bar title, dialog-এ লম্বা ইউজার-ইনপুট দিয়ে দেখো"।
  - নিয়মকে checklist-এর **বাধ্যতামূলক আলাদা আইটেম** বানাবে, শুধু বর্ণনায় রাখবে না। আগের অভিজ্ঞতা: শুধু বর্ণনায় রাখা নিয়ম কাজে আসেনি, আলাদা আইটেম বানানোর পর ধরা পড়েছে।
  - এখন যে আইটেম আছে: `⚡ দুবার চাপা: <button>`, `📏 লম্বা লেখা: <জায়গা>`, `🧮 অঙ্ক: <সংখ্যা>`। inventory-র critic subagent এগুলো গুনে দেখে। নতুন ধরন লাগলে একই ধাঁচে নতুন আইটেম যোগ করবে, আর critic-এর গোনার তালিকাতেও বসাবে।
  - আগে দেখে নাও একই নিয়ম আগে থেকেই আছে কিনা। থাকলে নতুন লিখবে না, পুরনোটা শক্ত করবে।
  - একটা seed-এর জন্য শুধু সেই seed ধরার মতো সরু নিয়ম লিখবে না। নিয়ম পুরো ধরনের বাগ ধরার মতো হবে।
  - নিয়ম যেকোনো AI টুলে কাজ করার মতো লিখবে: Claude বা Codex-এর নিজস্ব কোনো টুলের নামের উপর নির্ভর করবে না।

### ধাপ ৯: Version বাড়ানো (শুধু ধাপ ৮-এ কিছু বদলালে)

1. `bug-hunter/SKILL.md`-এর heading বাড়াও, যেমন `v0.33` → `v0.34`।
2. `README.md`-এ version একই করো।
3. `bug-hunter/learning/metrics.md`-এ এক entry লেখো: কোন version, কী মিস হয়েছিল, কী নিয়ম যোগ হলো।
4. Zip আবার বানাও:

   ```bash
   cd "/Users/flutter/Documents/GitHub/bug tester skill" && ./make_zip.sh
   ```

5. যাচাই করো: `~/.codex/skills/bug-hunter/` আর `~/.claude/skills/bug-hunter/` দুই জায়গাতেই `grep -r "<নতুন নিয়মের মূল শব্দ>"` চালালে মিলতে হবে।

### ধাপ ৯-ক: আবার টেস্ট (শুধু skill বদলালে)

1. Lab **নতুন করে বানাবে না**: একই seed রেখে দাও।
2. অ্যাপের data মুছবে: `adb -s emulator-5554 shell pm clear com.ihadis.dua`।
3. আগের ফল মুছে না যাওয়ার জন্য `tester-run.md`-এর নাম বদলে রাখবে, যেমন `tester-run-1.md`।
4. ধাপ ৬ আবার চালাবে: **আবার একটা নতুন session**, নতুন version দিয়ে। আগের tester session-কে resume করবে না।
5. `results.md`-এ "Run 2 (v0.34)" যোগ করবে, আর `loop-state.md`-এ নতুন সারি (যেমন চক্র `7b`)।
6. আগে মিস হওয়া seed এবার ধরা পড়লে নিয়ম কাজ করছে।
7. এবারও মিস হলে কারণ আবার বের করবে। সর্বোচ্চ আর একবার শেখাবে আর আবার টেস্ট করবে, তারপর ইউজারকে জানাবে। অনন্ত loop-এ যাবে না।

### ধাপ ১০: ইউজারকে সারাংশ দিয়ে থামো

বাংলায় ছোট সারাংশ দেবে:
- কয়টা seed, কয়টা ধরেছে, কয়টা আংশিক, কয়টা মিস।
- কী শেখানো হলো আর নতুন version কত, বা বলবে কিছু শেখাতে হয়নি।
- আবার টেস্টের ফল।
- base-এ নতুন কোন আসল বাগ পাওয়া গেছে।
- কিছু commit হয়নি।

তারপর জিজ্ঞেস করো: "পরের section (<নাম>) চালাব?" ইউজার হ্যাঁ না বললে পরের চক্র শুরু করবে না।

---

## ৪. কঠোর নিয়ম

1. **Skill repo-তে ইউজারের স্পষ্ট অনুমতি ছাড়া কিছু stage বা commit করবে না।** ইউজার commit চাইলে:
   - আগে `git status`, `git diff` আর `git diff --cached` দেখো।
   - Conventional Commit plan দেখাও: message, আর কোন ফাইল বা hunk যাবে। তারপর অনুমতির অপেক্ষা করো।
   - একটা commit-এ একটাই কাজ। `git add .` বা `git add -A` কখনো নয়, শুধু নির্দিষ্ট ফাইল।
   - Commit message বা PR-এ কোনো `Co-Authored-By` লাইন বা "Generated with" footer থাকবে না।
   - Push শুধু ইউজার বললে।
2. Lab (`dua-bughunt-lab`)-এর ভেতরের `lab` নামের commit এই নিয়মের বাইরে।
3. **Base (`dua-bughunt-base`) কখনো বদলাবে না।**
4. Notion, Slack বা অন্য কোনো বাইরের জায়গায় কিছু পাঠাবে না। আসল বাগ শুধু `eval/`-এ লেখা থাকবে।
5. Flutter test ফাইল (`test/`, `*_test.dart`) লিখবে না, বদলাবেও না।
6. ইউজার "থামো" বললে সাথে সাথে থামবে, আর চলমান tester session-ও থামাবে।
7. Skill repo-র এগুলো ছোঁবে না, commit-ও করবে না:
   - `bug-hunter/learning/runs/one-ummah/*`
   - `flutter-bug-hunter-workspace/`
8. `bug-hunter/SKILL.md`-এর frontmatter থেকে `disable-model-invocation: true` এখন ইচ্ছা করে সরানো, যাতে Claude Code-এ Skill tool দিয়ে চালানো যায়। **পুরো loop শেষ হলে**, বা ইউজার loop বন্ধ করতে বললে, এটা আবার বসাবে।
9. শেখানো নিয়ম সবসময় সাধারণ রাখবে। এই অ্যাপের নাম বা ফাইলের নাম skill-এ ঢুকবে না।
10. Tester-এর ফাইল (`~/Desktop/bug-hunter-temp/…`) ইউজারের হ্যাঁ ছাড়া মুছবে না।
11. Tester সবসময় তোমার নিজের টুলের নতুন session। অন্য AI টুল চালাবে না।

---

## ৫. পরিচিত সমস্যা আর সমাধান

| সমস্যা | সমাধান |
|---|---|
| `flutter: command not found` | পুরো পথ দাও: `/Users/flutter/flutter/bin/flutter` |
| `adb devices`-এ emulator নেই | অংশ ১-এর কমান্ডে background-এ চালাও, boot শেষ হওয়া পর্যন্ত অপেক্ষা করো |
| Tester session-এ adb কাজ করে না (permission/sandbox) | নতুন session এমন মোডে চালাও যাতে shell আর adb চলে; তোমার CLI-এর `--help` দেখো। না পারলে ইউজারকে জানাও |
| Installed skill-এর version repo-র সাথে মেলে না | symlink ঠিক আছে কিনা দেখো (`ls -l ~/.codex/skills/bug-hunter ~/.claude/skills/bug-hunter`) |
| Tester seed-এর জায়গায় যায়ইনি | বাগ dead code-এ বসানো হয়েছে কিনা দেখো (ধাপ ২.৩), তারপর আবার বসাও |
| নতুন session খোলা যাচ্ছে না | ধাপ ৬-খ-এর উপায় ৩: prompt ইউজারকে দাও, ইউজার একই AI-তে নতুন session খুলবে |
| Tester checklist শেষ না করে থেমে গেছে | একই tester session resume করে বলো "চালিয়ে যাও, checklist ১০০% শেষ করো" |
| Usage limit বা Mac sleep হয়ে কাজ থেমে গেছে | `eval/loop-state.md` আর শেষ section-এর `answers.md`/`tester-run.md`/`results.md` পড়ে বোঝো কোন ধাপে থেমেছে, সেখান থেকে চালাও |

---

## ৬. এখনকার অবস্থা (২০২৬-১২-১৩)

| চক্র | Section | Version | Seeded | ধরেছে | আংশিক | মিস |
|---|---|---|---|---|---|---|
| 3b | Memorization (২য় রান) | v0.31 | 5 | 2 | 0 | 3 |
| 4 | Search | v0.32 | 3 | 2 | 0 | 1 |
| 5 | Settings | v0.33 | 4 | 4 | 0 | 0 |
| 6 | Daily Dua | v0.33 | 4 | 4 | 0 | 0 |

এই চারটা চক্রের tester চলেছিল Claude Code-এ। এখন থেকে tester চলবে তোমার নিজের টুলে, তাই ফলের তুলনায় সেটা মনে রাখবে।

এখন পর্যন্ত যা শেখানো হয়েছে:
- v0.32: দুবার চাপা আর অঙ্কের যাচাই বাধ্যতামূলক checklist আইটেম হয়েছে।
- v0.33: লম্বা লেখার পরীক্ষা chip, tag, title আর dialog পর্যন্ত বাড়ানো হয়েছে।

- Skill এখন **v0.33**।
- v0.29–v0.33-এর skill বদল আর পুরো `eval/` ফোল্ডার এখনো commit হয়নি।
- **পরের section: Ruqyah।** এর বাগ বসানো ইতিমধ্যে শেষ:
  - Lab commit `895527c`-এ ৪টা seed (R01–R04) আছে, answer key লেখা আছে `eval/seeded/dua-ruqyah/answers.md`-এ।
  - Tester এখনো চলেনি।
  - তাই অংশ ২-এর "অর্ধেক হওয়া চক্র" নিয়ম মেনে ধাপ ৪ (build, install) থেকে শুরু করো।
````
