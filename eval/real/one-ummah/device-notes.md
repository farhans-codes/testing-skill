
# OU_Phone_Test · ২০২৬-১২-১৪

Desktop update-এর পর emulator-5554 আর চলছিল না। 08:56-এর macOS রিপোর্টের একটিতে PID 16728-এর DYLD load failure (`libandroid-emu-tracing.dylib`) আছে। SDK-র emulator/lib64-তে library বিদ্যমান। launcher দিয়ে চালানো নতুন process শুরু হয়েছে। অন্য report-টি পুরনো PID 32396-এর, সেটি এই AVD নয়। কোনো SDK library পরিবর্তন করিনি।

আগের boot-এ default_boot snapshot লোড হয়েছিল। Emulator log-এ Mac-এর memory চাপে software rendering (lavapipe ও swangle) এবং ColorBuffer error ছিল। Mac RAM ১৬ GiB, এক পর্যায়ে ব্যবহৃত swap প্রায় ১০ GiB। /data ৩১% ব্যবহৃত। 09:47-এ Android events-এ Launcher, Play services, System apps ও app-এর boot receiver-এ ANR। 09:47:42-এ Watchdog, ActivityManagerService monitor আটকে system_server বন্ধ করে। শুধু অ্যাপের সমস্যা বলা যায় না। memory, rendering ও snapshot-এর প্রভাব আলাদাভাবে প্রতিষ্ঠিত হয়নি।

ব্যবহারকারীর অনুমতিতে শুধু OU_Phone_Test বন্ধ করেছি। নিজস্ব QA iOS simulator-এর রান শেষ হলে সেটিও বিশ্রামে রেখেছি। 09:49-এ SDK emulator launcher দিয়ে একই AVD-তে `-port 5554 -no-snapshot-load -no-snapshot-save -gpu host`। Apple Metal চালু। কোনো wipe বা স্থায়ী AVD পরিবর্তন হয়নি। 09:50-তে sys.boot_completed 1, 1080×2400 420dpi, input ও window সচল। পুরনো package path বহাল। pm path ০.০৮ সেকেন্ড, screenshot ৩.৫১ সেকেন্ড। system_server PID 711। শুধু QA app data clear করে আবার চালানো হয়েছে।

10:03 পর্যন্ত একই system_server (711), events-এ নতুন ANR, crash বা Watchdog দেখা যায়নি। কিন্তু package lastUpdateTime 09:55:18, installed SHA-256 caedcf1170e28b0f3c2c5db034dca6b533378383d9aeccb5aa76e112e4ceacb2 এবং archive APK 8e04606904ee764cdf0f70f42631e06cb83db9f3e66a19fac060071fd5e90fa5। ভিন্ন UI ও অপ্রত্যাশিত input রিপোর্ট হয়েছে। কে install করেছে তা জানা যায়নি। এই সময়ের পরীক্ষা স্কোরে গণ্য নয়।

10:04:27-এ install -r -d-র পর archive SHA-256 হুবহু মিলেছে। 10:05:21-এ আবার বদলেছে (c6cf0f34c09fa489aceb51f56485a03843ce27e2477814e3b9c797d32ec2ebd3)। প্রথম tap-এর আগেই tester থেমেছে। [বিরতির রেকর্ড](home/h3-pause-1005.md)। একই PID 711 ও কোনো নতুন ANR পাওয়া যায়নি।

10:08:30-এ সঠিক APK ফিরেছে। প্রতি action-এর আগে install timestamp এবং 11:12-এ SHA-256 মিলেছে। Cold boot-এর ৮২ মিনিট পরও system_server PID 711, event buffer-এ নতুন ANR/crash/Watchdog নেই। সাময়িক পুনরুদ্ধার সফল। স্থায়ী কারণ প্রমাণিত নয়।
