# App download race (silent channel): data and method

App logos: Simple Icons 13.21.0 glyphs (CC0) in `lib/app_logos.js`, shown unmodified to name each app. The logos are trademarks of their owners. Skype, CapCut, Temu and UC Browser have no Simple Icons glyph and keep letter tiles.

Videos: `out/app_race_play.mp4` (Google Play) and `out/app_race_ios.mp4` (App Store). Pages: `apprace_play.html` and `apprace_ios.html`, using `lib/apprace.js` and `lib/app_race_data.js`.

## Honesty note
Nobody publishes real month-by-month downloads per app and per store. These are **ESTIMATES**, and the screen says so ("ESTIMATES · based on Sensor Tower / AppMagic reports"):
- We wrote a yearly estimate for each app and each store, in millions (`lib/app_race_data.js`).
- Each year is spread over its months, starting from the app's launch month. Skype stops at its May 2025 retirement.
- The monthly rate is smoothed (gaussian, sigma 3 months) without changing any yearly total.
- 2026 is a projection from the 2025 pace.
- Preinstalls are mostly excluded. Sensor Tower excludes them, but the Play install badges count them.
- The final gap on Google Play (Facebook 8.06B vs WhatsApp 8.03B) is far smaller than the error in these estimates. That is why the end card says "TOO CLOSE TO CALL" and names no winner.

## Anchors used
- Sensor Tower, 2019 store totals: App Store 30.6B, Google Play 84.3B. WhatsApp was the #1 app of 2019 (707M) and Messenger #2 (636M).
- Facebook was the first non-Google app to reach 5B Google Play installs (Oct 2019). WhatsApp was second (Jan 2020). Both counts include preinstalls. Sources: androidical.com/whatsapp-5-billion-installs, indiatvnews.com, silicon.co.uk.
- Sensor Tower Q1 2022 (TechCrunch, 26 Apr 2022): TikTok passed 3.5B all-time downloads, the fifth app to do so after Facebook, Messenger, WhatsApp and Instagram.
- TikTok led yearly downloads from 2018 on, except 2019. Facebook apps took the top 4 spots in 2016–17. App Annie's decade list for the 2010s: Facebook, Messenger, WhatsApp, Instagram, Snapchat, Skype, TikTok, UC Browser, YouTube.
- TikTok cross-platform (Business of Apps): 727M (2019), 850M (2020), 656M (2021), 672M (2022), 654M (2023), 773M (2024). Instagram: 696M (2023), 759M (2024).
- Google Play 2024 (Udonis/AppMagic): TikTok 977M, Instagram 871M, WhatsApp 667M, Temu 665M, Facebook 646M.
- Google Play 2025: ChatGPT 553M, TikTok 549M, Instagram 456M, Facebook 378M, WhatsApp 340M (Business of Apps). AppMagic has higher figures.
- 2025 combined (AppTweak): ChatGPT 845M, Instagram 762M, TikTok 546M, WhatsApp 541M, CapCut 501M, Facebook 408M, Temu 390M, Snapchat 387M.
- Appradar Google Play all-time: TikTok about 4.59B, which fits our 4.68B.
- Launch months: Facebook iOS Jul 2008, WhatsApp iOS 2009, Instagram iOS Oct 2010 / Android Apr 2012, Messenger Aug 2011, YouTube iOS app Sep 2012, Google Maps iOS Dec 2012, Telegram Oct 2013, ChatGPT iOS May 2023 / Android Jul 2023, Temu Sep 2022, Skype retired May 2025.

## Where the data is weakest
- Per-store splits before 2016.
- iOS per-app yearly figures, which are scaled from combined totals and the iOS share of each year's charts.
- The 2026 projection.

## What the data shows
- **Google Play.** Facebook leads from 2010. WhatsApp takes #1 in Jan 2024, and Facebook wins it back in Jan 2026. They finish neck and neck.
- **App Store.** Facebook leads from day one for 17 years. Instagram passes it in mid-2025.
