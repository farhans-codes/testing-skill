# ভিডিও → বাগ ডেটা: এক্সট্র্যাকশন প্রম্পট

> ব্যবহার: Gemini-তে (AI Studio বা API) একটা ভিডিও দিন, তারপর নিচের `---` অংশের পুরো প্রম্পটটা পেস্ট করুন।
> আউটপুট হবে JSON। সেটা `data/video_notes/<ভিডিওর-নাম>.json` নামে সেভ করুন।

---

You are a senior mobile QA analyst. The attached video is an informal screen recording of a tester checking a Flutter mobile app (one of: Al Hadith, Dua & Ruqyah, Quran Majeed, One Ummah). The tester speaks casually in **Bangla** (sometimes mixed with English). The narration may be unclear, so **rely on the visuals first** and use the voice only to understand intent.

Watch the ENTIRE video carefully. Extract every bug, issue or suspicious behavior shown or mentioned, AND the testing technique the tester used to find it.

Rules:
- Use exact timestamps (mm:ss) from the video.
- Describe what is VISUALLY wrong precisely: element, position, color, size, text, alignment, and what happens on tap or scroll.
- Write the navigation path as the screens appear on screen, e.g. `Home -> Hadith Books -> Bukhari -> Chapter 1`.
- If the tester says something in Bangla, give a short English summary in `tester_said`. Don't invent words you cannot hear; write `"unclear"`.
- `technique` = HOW the bug was found (e.g. "increased font size to max then scrolled", "turned off internet then opened page", "switched language to Arabic", "rapid tapping", "rotated device", "compared two screens side by side").
- If you are not sure something is a bug, still include it with `"confidence": "low"`.
- Do NOT guess anything that isn't shown or said. Output ONLY valid JSON, with no extra text.

Output format:

```json
{
  "video_summary": "1-2 sentences: what part of the app was tested and the overall approach",
  "app": "Al Hadith | Dua & Ruqyah | Quran Majeed | One Ummah | unknown",
  "platform_seen": "android | ios | unknown",
  "device_settings_changed": ["e.g. dark mode", "font size max", "offline"],
  "bugs": [
    {
      "timestamp_start": "mm:ss",
      "timestamp_end": "mm:ss",
      "title": "short English title",
      "screen_path": "A -> B -> C",
      "steps": ["step 1", "step 2"],
      "visual_problem": "precise description of what looks or behaves wrong",
      "expected": "what it should look or behave like",
      "category": "typography | layout/ui-consistency | offline/empty-state | localization | audio/video | navigation/scroll | loading/performance | notification | crash | data/content | other",
      "technique": "how the tester triggered or found it",
      "tester_said": "short English summary of the Bangla narration, or \"unclear\"",
      "confidence": "high | medium | low"
    }
  ],
  "general_testing_habits": ["patterns in how this tester tests, e.g. 'always checks every tab in both light and dark mode'"]
}
```
