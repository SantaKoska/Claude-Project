# January 2027: the Malayalam channel, two a day (owner, 2 Jan 2027: keep making them, no approval needed; send one when asked)

How it works: finished films wait in `out/`, captions in `growth/captions.md` (section number below). When the owner asks "which video today?", take the day's row, recheck the facts marked "recheck", send the film and captions. Topics after 6 January are ideas only: each one gets its study, sources and hook before a script, and moves up or down with the numbers and the week's trends. Two voices a day is what the free voice limit allows when shared with the other channel.

| Day | 1:00 PM | 7:30 PM |
|---|---|---|
| 2 Jan | Aravana, 10 tins (§86) FINISHED, limit rechecked 2 Jan, delivered | Auto meter (§89) FINISHED, fare rechecked 2 Jan, still ₹30, delivered |
| 3 Jan | **HOT: Gulf flight cancelled? (§100)** FINISHED; recheck flights and rules before posting | **Conductor Pinki, Inside EP11 (§98)** FINISHED, moved up from 4 Jan; cause rechecked 2 Jan, none reported |
| 4 Jan | Lorry wheels in the air, Inside EP7 (§92), rendering | **The auto with a steering wheel, Inside EP12 (§99)**, moved up from 8 Jan: its comment has 40 likes, and half the comments say the same. Record FIRST on 3 Jan after 1:30 PM and render at once; recheck the price. Fallback: electric auto (§90) |
| 5 Jan | Your fan drinks 370 litres: Idukki power house, EP8 (§93), in the render queue | A train has no steering, EP10 (§96), in the render queue |
| 6 Jan | Diesel or electric auto, EP34 (§90) FINISHED, moved from 4 Jan; recheck the diesel and GoGo prices | The auto fare decision, if the cabinet decides that day; otherwise why a tanker drags a chain, EP9 (§94), in the render queue |
| 7 Jan | Inside your petrol, E20, EP6 (§91): needs voice and render; recheck Kerala test results | A JCB lifts its own wheels, EP13 (§101): needs voice and render |
| 8 Jan | 4 km bus beats the 50 km scooter, EP35 (§95), in the render queue | NEW: how a snake boat drains its water (a 1,670-subscriber channel got 147,015 views with it); needs study, script, scene, voice |
| 9 Jan | NEW: a "why is it built like that" film, chosen on the week's numbers | NEW: the same |
| Sun 10 Jan | **Long video 03: Idukki dam, the full story** (16:9, about 7 min, §97): script, 80 shots, titles and sounds ready; needs voice (one take, 3 January after 1:30 PM) and about a day of rendering | one Short only, or none, so the long video gets the day |

## Ideas for 7 to 31 January (not researched yet; vehicles and big Kerala things first, because they win)
- Vehicles and roads: how a petrol nozzle knows the tank is full; how an AI camera reads a number plate; FASTag in under a second; why ghat roads have hairpin bends; how an air brake stops a bus (and why it hisses); bike ABS; how a speed breaker should be built by rule; Kuthiran tunnel's fans; 
- Trains and water: why stones lie on a railway track; how a train changes track; Vande Bharat's two ends; Kochi Water Metro charging in minutes; how a houseboat floats without nails; Vizhinjam's cranes; Chinese fishing nets and their stone weights; a lighthouse lamp seen 30 km away.
- Dams and power: Mullaperiyar's lime and surkhi wall (sensitive: only settled facts, both states); how current travels from Idukki to your house; why a transformer hums; what the KSEB meter counts.
- Money, one a day at most: FD or gold (which is better for me); online fraud money back, the new rule; a ₹10 lakh car's on-road price; chicken price farm to shop; lottery prize after tax; Nesto or Lulu or the corner shop; school bag cost; a ₹500 note's printing cost.
- Kerala seasons: Thaipooyam kavadi, Makaravilakku on 14 January (recheck the date; respectful), Republic Day: the flag's size rules.

- Taken out of the plan on 3 Jan, kept as finished reserves: ₹349 recharge (§87) and 80% OFF (§88). Both are plain price films with no object people see on the road; our last ten price films stayed between about 950 and 3,300 views.
- Checked and dropped: railway reservation changes from 1 January 2027 (no official circular found by a fact-check, sites contradict each other).

## Rules for choosing
- A new subject must not repeat the last two days' subject, except when a topic is clearly flying.
- Drop an idea if YouTube shows no interest, or if the facts stay thin after two searches.
- Judge a film at 24 h, and a topic group at 7 days; log both in `growth/log.md`.

## Hot topic rule (owner, 2 Jan 2027)
Every morning at about 4:40 AM IST a scheduled task runs `python3 tools/hotnow.py 30`. Hot subject = made the same morning for the first slot (now 1:30 PM); otherwise the planned film goes out. Keep two voice requests unused every day, because the daily limit only resets at 1:30 PM IST.
