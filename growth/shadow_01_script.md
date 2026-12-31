# THE BOY WITH NO SHADOW: Episode 1, "The lights went out"

Original story, world and characters (31 Dec 2026). English, first person, character voices. Final: 81 s, 59 shots (typical shot 1.3 s), 218 words, 2.7 words a second.
Upload title: **He was the only kid without a shadow. Then the lights went out.** (best of 4 in hookscore: 60, "OK" not "strong")

## The world in one line
In Lantern City your shadow wakes up when you turn twelve, and fights for you.

## The secret (never said in Episode 1)
The night over the city *is* Milo's shadow. Wick, the lamplighter, has kept every lamp burning since the night Milo was born, to keep it asleep.

## Cast
| | Look | Shadow | Voice |
|---|---|---|---|
| **Milo**, 12, narrator | silver hair, amber eyes, yellow raincoat, red boots | none | young, dry, quick |
| **Dax**, 13, rival | black hair with violet streaks, uniform | violet dragon | loud, cocky, cracks at the end |
| **Nora** | teal scarf | teal wolf | no line |
| **Otto** | huge, orange vest | orange bear | no line |
| **Wick**, lamplighter | wild grey hair and beard, long brown coat | small flickering one | old, rough, frightened |

## Script
| # | Who | Line | Picture |
|---|---|---|---|
| 0 | DAX | Turn the lights back on! | Dax's face, terrified, last floodlight dying behind him. Black. |
| | CARD | ONE WEEK EARLIER | Lantern City at golden hour, camera flying in |
| 1 | MILO | In this city, your shadow wakes up when you turn twelve. | a girl's shadow stretches and stands up |
| 2 | MILO | And then it fights for you. | two shadows collide, shockwave |
| 3 | MILO | Nora's is a wolf. It can outrun a train. | teal wolf beside a train, passes it |
| 4 | MILO | Otto's is a bear. It once held up a falling bridge. | orange bear under the bridge |
| 5 | MILO | And Dax? Dax has a dragon. | tilt up, up, up |
| 6 | MILO | Then it was my turn. I stepped into the light. | red boots enter the circle |
| 7 | MILO | And... nothing. | empty floor behind him. Music stops |
| 8 | MILO | No wolf. No bear. Not even a normal shadow. | everyone else has one, he does not |
| 9 | DAX | He's empty! | crowd laughs |
| 10 | MILO | Everyone laughed. Except Wick, the old man who lights the street lamps. | one still face in a laughing crowd |
| 11 | MILO | He looked at the ground behind me. And dropped his lantern. | lantern breaks, slow |
| 12 | WICK | Boy. Never stand in the dark. | night street, he grabs Milo's sleeve |
| 13 | MILO | Why? | |
| 14 | WICK | Who do you think I've kept these lamps burning for? | camera rises: thousands of lamps |
| 15 | MILO | Then came the Shadow Games. | full arena, floodlights on |
| 16 | MILO | A shadow wins by grabbing yours. Once it has it, you can't move. | quick demo: a boy frozen |
| 17 | MILO | But I didn't have one. | small smile |
| 18 | MILO | The wolf jumped. It grabbed nothing. Out of the ring. | card FIGHT 1 |
| 19 | MILO | The bear. Nothing. Out of the ring. | card FIGHT 2, faster |
| 20 | MILO | And in the final... Dax. | card THE FINAL, violet sky |
| 21 | DAX | No shadow to grab? Then I'll make everything a shadow. | he points at the floodlights |
| 22 | MILO | His dragon smashed the first light. Then the second. | light by light, arena darkens |
| 23 | WICK | No! Keep the lights on! | running down the stands |
| 24 | MILO | The last light went out. | black, one second of silence |
| 25 | MILO | And Dax's dragon... hid behind him. | tiny violet eyes behind Dax's legs |
| 26 | DAX | What is that? Turn the lights back on... Turn the lights back on! | same frame as second 0 |
| 27 | MILO | My shadow was never missing. | Milo, calm, back to camera |
| 28 | MILO | It was just too big to see. | two amber eyes open across the whole sky |
| | CARD | THE BOY WITH NO SHADOW · END OF PART 1 | |

## Why it should hold
- The weakness is the power (nothing to grab), and it is shown, not told.
- The rival causes his own disaster.
- Wick's lamp line is explained by the last shot; people who missed it watch again.
- The last line before the reveal is the first line of the video, so it loops.

## Next episodes (one fight and one reveal each)
2. The shadow looks down at Milo and says one word: "Finally." Wick's story: the night Milo was born, the sun went out for an hour.
3. Dax's dragon will not come back. It wants to follow Milo.
4. Someone is putting the lamps out on purpose, street by street.
5. Milo must stand in the dark, alone, and ask his shadow what it wants.
Decision point: make Episodes 1-3, then look at the numbers before writing more.

## As built (31 Dec 2026)
- Film: `tools/blender/shadow01.py` (59 shots), characters, beasts and arena in `tools/blender/shadowkit.py`, voice cut `shvoice.py`, captions and cards `shpost.py`, score and sound `shmix.py`. Final voice: `audio/shadow_01.mp3`.
- Voices (Gemini): Milo = Leda, one continuous take, Dax = Fenrir, Wick = Charon.
- Changes against the table above: Dax's line 9 is "Ha ha! He's empty!"; lines 18 and 19 end on "Out of the ring!"; the overhead shot shows three beast-shaped shadows and one boy with none.
- Word captions on screen, one to three at a time, key word in the hero's colour (allowed for this channel only).
- Real recordings used are CC0, listed in `assets/sfx_cc0/SOURCES.md`. Music is written in code for this film.
