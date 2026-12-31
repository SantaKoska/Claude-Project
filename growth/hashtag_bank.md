# Hashtag bank (31 Dec 2026)

Tags label a video; they don't push it. Instagram caps a post at 5 tags, and Mosseri says tags help search but don't increase reach.
Our own proof: porotta (238k) and parippu vada (1.1k) used almost the same tags. So: pick a set, 10 seconds, then spend the time on the hook.

How to fill a set: 2 tags for the exact thing in the video + 1 topic + 1 place/language + 1 series.
Never: #viral #fyp #trending #explore, or #ai tags (our viewers search for porotta and gold, not for AI).
YouTube: 3 tags are enough (up to 3 show with the title). Put the searched words in the title itself.
Tag sizes were NOT checked (no Instagram access here); tap a tag before using it, and prefer active ones about the same thing.

| type | Instagram (5) | YouTube (3) |
| --- | --- | --- |
| Food split | #<item> #chayakada #keralafood #malayalam #onerupeesplit | #<item> #keralafood #malayalam |
| Money / tax split | #<item> #<tax or price word> #keralanews #malayalam #onerupeesplit | #<item> #kerala #malayalam |
| Brand split | #<brand> #<rival brand> #gst #malayalam #onerupeesplit | #<brand> #gst #malayalam |
| അകത്ത് (Inside) | #<object> #<part> #howitworks #malayalam #അകത്ത് | #<object> #howitworks #malayalam |
| News | #<topic> #<person or place> #keralanews #kerala #malayalam | #<topic> #keralanews #malayalam |

Pressure cooker (അകത്ത് EP1): Instagram #pressurecooker #cookerwhistle #howitworks #malayalam #അകത്ത് ; YouTube #pressurecooker #howitworks #malayalam

## Tested on real numbers (31 Dec 2026, tools/tagcheck.py)
- Our 76 videos, middle views by number of hashtags: 1 tag 2,927 (4 videos), 2 tags 2,236 (13), 3 tags 1,106 (13), 5 tags 1,448 (36). No pattern that more tags bring more views.
- #malayalam: with 1,508, without 2,017. #shorts: with 1,706, without 1,106. #kerala: 1,706 vs 1,601. Topic explains far more than tags.
- Lottery (94k) had only #shorts. Anurag Talks' biggest recent upload (2.06M) had none, but its title says the topic in Malayalam plus "Shorts Malayalam". alexplain puts its own #alexplain on 45 of 50 videos.
- So: the searched words go in the TITLE (Malayalam + the English/Manglish search word + "Malayalam"); YouTube 3 tags = exact topic, #malayalam, our series tag; Instagram 5 as in the table above.
- One series tag each, always the same: #orurupayudekanakku (split), #insidemalayalam (അകത്ത്). Tap #insidemalayalam on Instagram first to see that nobody else owns it.

## Film by Rocky (31 Dec 2026)
What three big blocky story channels do (YouTube Data API, last 27 to 50 uploads each): they pick one set and keep it on almost every video. The set never decides the result:

| channel | one identical set on | lowest | middle | highest |
| --- | --- | --- | --- | --- |
| RibutApaSih (animation in Indonesian) | 14 videos | 213K | 1.7M | 9.4M |
| Eyeris | 14 videos | 917K | 3.6M | 36.4M |
| Ok Corz | 23 videos | 1.8M | 19.8M | 68.1M |

Their set = what it looks like + what kind of story + (Ok Corz) the channel's own name. #shorts is on only 21 of RibutApaSih's 50 and on none of Eyeris's top 3, so we use that place for the story type.
Only winners were looked at, so this shows how they tag, not that the tags made them win.

| story | Instagram (5) | YouTube (3) |
| --- | --- | --- |
| The Boy Who Broke the Night | #animatedstory #3danimation #animation #fantasystory #filmbyrocky | #animatedstory #3danimation #fantasystory |
| Nine People | #animatedstory #3danimation #animation #mysterystory #filmbyrocky | #animatedstory #3danimation #mysterystory |
| next stories | the same, with the story type changed | the same, with the story type changed |

Never #roblox, #minecraft or #lego, although the big channels use the first two: our films are not made in those games, so it would mislead people and use somebody else's brand.
Instagram tag sizes are still not checked (no access).
Skills: `hashtag-strategy` (installed, the most installed hashtag skill on skills.sh). The live-trend one (apidojo-io, 1.1K installs) needs an Apify account key and has two security warnings on skills.sh: not installed.
