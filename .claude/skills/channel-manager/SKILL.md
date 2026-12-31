---
name: channel-manager
description: Run the info.inmalayalam YouTube channel day to day - read the real stats, find what Malayalam viewers watch now, pick one topic, build it, get the owner's yes, upload, compare after 7 days. Use for "next video", "check the channel", "why is reach low", a daily check, or anything about managing the channel.
---
# Channel manager

Two videos a day from 1 Jan 2027 (owner, 31 Dec 2026): 1 PM a split price video, 7:30 PM an Inside film. Check with `python3 tools/perday.py` after 7 days; if the middle views per video fall clearly below 1,300, tell the owner. Never drop the frame, voice or fact checks to make the second slot. **Never upload, edit, comment or delete on the channel without the owner's yes for that exact video.**

## 1. Read the numbers (Windsor.ai for Social Media, connector `youtube`)
- `get_data` fields: video, video_title, published_at, views, engaged_views, average_view_percentage, likes, shares, subscribers_gained. The trial reads the last 30 days only; per-day data lags about 3 days.
- Retention: fields elapsed_video_time_ratio, audience_watch_ratio with the filter `[["video","eq","<id>"]]`, one video per call. Turn ratios into seconds and compare with the benchmark below.
- No Windsor? Public feeds: youtube.com/feeds/videos.xml?channel_id=UC5YQ4qje0uHUj6Jq6Onb1PA (views, likes, last 15 videos).

Benchmark (3-31 Dec 2026): average watched 65-73% on hits (lottery 65, porotta 70, shawarma 70, egg puffs 73), 39-47% on flops. Viewers still there: porotta 105% at 5 s, 89% at 11 s, 77% at 17 s; water bottle 104 / 62 / 45. **Seconds 5 to 17 decide a video, not the first 5.**

## 2. See what is working outside
Feeds of alexplain, Anurag Talks, Sharique Samsudheen, The Mallu Analyst, Julius Manuel, Kerala Business Katha: rank by views against that channel's own median. Then today's Kerala news (WebSearch). Gemini can watch a YouTube link (file_uri), but check anything it claims.

YouTube Data API (key injected by the environment, `https://youtube.googleapis.com/youtube/v3/`): 10,000 free units a day; `search` costs 100, everything else 1. **At most 3 searches a day** (owner: be careful with the quota). Search order=viewCount, videoDuration=short, regionCode=IN, relevanceLanguage=ml, publishedAfter = 10 days ago; look for small channels with big views.

## 3. Pick one topic
In the news or a price people pay this week, not done before (growth/split_*_script.md, captions.md), hook 75+ on hookscore.

## 4. Script rules learned from retention
- The hook states the surprise and leaves a question open; the answer comes in the last quarter.
- By second 7 ask the question out loud. Never put a disclaimer in the voice: "EXAMPLE · APPROX." stays on screen.
- A new visual fact every 3-4 s between seconds 5 and 20. End on the payoff; no closing card (porotta lost half its viewers in its last 8 s).

## 5. Voice
Gemini `gemini-3.8-flash-tts`, Charon, `--style ""`, **one continuous take, never joined pieces**. `tools/voice_check.py` for drift; check every word against the script.

## 6. Build, check, deliver
House rules in CLAUDE.md. Then captions, and ask for the yes.

## 7. Upload (after the yes)
Windsor `youtube_upload_video` needs a public file link of at most 100 MB. privacy_status private first, publish_at 19:30 IST, made_for_kids false, default_audio_language ml. It cannot tick "altered or synthetic content" or set a Related video: the owner does those in Studio.

## 8. After 24 h and 7 days
Log views, average watched, viewers at 5 / 11 / 17 s and subscribers in growth/log.md, next to the benchmark, and change one thing for the next video.
