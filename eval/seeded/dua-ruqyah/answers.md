# Ruqyah seeded bugs — lab commit a2090b7

| id | ফাইল:লাইন | কী বদলানো হয়েছে | ফোনে কী দেখা যাবে | ধরন |
|---|---|---|---|---|
| R01 | lib/features/ruqyah/presentation/ui/widgets/ruqyah_subcategory_body_widget.dart:121 | `showSuffixIcon`-এ `isNotEmpty` → `isEmpty` | Category খুললে খালি search field-এ clear icon থাকে, লিখলে উধাও হয় | logic |
| R02 | lib/features/ruqyah/presentation/ui/ruqyah_details_page.dart:400 | Details body-তে local font manager-এর বদলে `null` | সাধারণ reading details-এ local font slider সরালেও মূল লেখার আকার বদলায় না | setting |
| R03 | lib/features/home/presentation/ui/widgets/ruqyah_categories_widget.dart:185 | `subcatCount + 1` | Home → Ruqyah-তে প্রতিটি category card-এ subcategory সংখ্যা উৎসের চেয়ে এক বেশি | arithmetic |
| R04 | lib/l10n/app_bn.arb:596 | `listenRuqyah` ইংরেজিতে, gen-l10n চালানো হয়েছে | বাংলা UI-তে Ruqyah banner-এ “Listen Ruqyah Audio” | localization |

## আগে থেকে থাকা (base) বাগ, যা চোখে পড়েছে

| id | কোথায় | কী |
|---|---|---|
| P01 | lib/features/home/presentation/ui/widgets/ruqyah_categories_widget.dart, `_handleCategoryTap` | preload exception হলে loading set থেকে id সরে না, একই category-তে পরের tap উপেক্ষিত হতে পারে। ডিভাইসে যাচাই বাকি। |
