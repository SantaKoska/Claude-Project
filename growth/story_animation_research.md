# Making our story videos more realistic: research (26 Dec 2026)

Owner ask: research free skills and repos that make story videos (THE KEY, FLOOR ZERO) look more real, with better animation.
Everything below is free. Each option was cloned and read, or tested in this container (4 CPUs, no GPU).

## What I tested here
| approach | result in this container | verdict |
|---|---|---|
| **three.js real 3D characters** (rigged glTF + AnimationMixer, PBR, soft shadows, ACES, fog) in our headless Chromium | **0.4 s per 1080x1920 frame** (60 s video ≈ 4 min on 4 workers). Frame: `growth/story_3d_test_frame.png` | **Use this.** Fits our time-only pages, render.js and glitchscan as-is. |
| Blender as a Python module (`pip install bpy`, Blender 5.3, from PyPI) | Cycles CPU: 28.6 s/frame on a one-ball scene. EEVEE (software GL): 78.6 s/frame | Too slow for daily reels (60 s ≈ 14+ h). Only for one hero still, or on the owner's own GPU computer. |
| AI video models (LTX, Wan) | Need a GPU; none here | Not practical in this container. |

## Repos worth using (all MIT, read-only clones, nothing installed from them)
1. **mromidev/claude-animated-shorts** ("cartoon-3d-short" skill): 2D cartoon characters inside a painted, ink-outlined 3D world, three.js in Remotion.
   - Reusable techniques: ink outline pass on 3D geometry (depth + crease edges, `ink.ts`), two-tone toon shading, characters lit by the scene light and casting shadows (`cardshade.ts`), lens-blur depth of field, colour grade, painted textures.
   - Directing rules from its style study: the camera holds about 80% of frames, and moves are ease-out bursts that start fast and settle in 8-10 frames. Almost no hard cuts; transitions follow an object, whip-pan with motion blur or fly through a window. Every reaction lands 0-3 frames *before* its word. Light changes with the story beat (noon, sunset, night blue).
   - Caution: its `references/frames` are stills from another creator's channel. Never use or publish them; take only the MIT code and the general rules.
2. **cth9191/animate**: procedural story animation as one canvas page.
   - Styles: cut paper, crosshatch ink, riso, sketchbook, pixel, isometric.
   - Story grammar (`grammar/STORY.md`, `FRAME.md`).
   - "Boil": a per-step line wobble for a hand-drawn feel.
   - A measured review script (`tools/review.mjs`) and contact sheets before "done".
3. **digitalsamba/claude-code-video-toolkit**: a Blender shot-spec skill (acting as verbs: `expression`, `pose`, `shake_head`; auto-placed cameras; sound times exported from the motion). Good ideas for our own shot specs; Blender itself is too slow here.

## Free character and asset sources
- **Mixamo** (Adobe, free account): hundreds of rigged characters and about 2,500 motion-capture animations (walk, run, sad idle, point, fall, sit, talk gestures). Free to use in videos. The owner downloads them on their computer (FBX, "with skin") and sends them; I convert to glTF.
- **Quaternius** (CC0): Universal Base Characters + Universal Animation Library 1 and 2 (glTF, humanoid rig, retargetable). Needs quaternius.com allowed in this environment.
- **KayKit** by Kay Lousberg (CC0): 100+ humanoid animations and stylised characters (itch.io).
- **Kenney** (CC0): buildings, props, nature kits for the world.
- In three.js's GitHub repo: RobotExpressive (CC0, has face morphs) and test characters. Good for tests only; they don't fit our stories.

## What makes it look real (applies to any of these)
1. Real 3D characters with motion-capture animation instead of drawn limbs: weight, balance and follow-through come for free.
2. Light: one warm key + a cool rim, soft contact shadows, fog for depth, light that changes with the beat.
3. Camera: holds plus ease-out bursts, low heights, slow push-ins, a dutch tilt for drama, shallow depth of field.
4. Continuous transitions instead of cuts.
5. Secondary motion: blinks, breathing, hair and cloth lag, dust and sparks.
6. Reactions just before the word.
7. Grade + bloom + grain on top, like the THE KEY rebuild.

## Recommended plan
- **Path A, real 3D (most realistic):** THE KEY in a three.js world (misty stone city, glowing keys), with Mixamo or Quaternius characters acting from motion capture. First a 10 s test shot of Arin walking through Halden at night.
- **Path B, cartoon in 3D:** keep our doodle characters as lit, shadowed cards inside an ink-outlined 3D Halden (mromidev techniques). Closer to the current look, more depth.
