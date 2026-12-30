# TEN TON BLADE Part 2: visual plan (the quality jump)

Owner, 29 Dec 2026: "I need more quality in the animation... their animation is so good."
What changed versus Part 1 (three.js, rasterised):

- **Renderer:** Blender 5.3 Cycles path tracing (bpy module, CPU): real global illumination, soft shadows, bounce light from the snow, true depth of field, AgX film tone, bloom on lanterns, compositor depth fog (mist pass). 648x1152, 8 samples + OpenImageDenoise, upscaled to 1080x1920 with sharpening, vignette and fine grain (`tools/blender/b2post.py`). About 12 s/frame on 4 cores.
- **Characters:** the same blocky cast rebuilt in Blender (`tools/blender/bkit.py`): bevelled rounded parts bone-parented to the Quaternius CC0 mocap rigs (UAL1 + UAL2), painted faces with moods, blinks, eye direction and **lip-sync from the voice envelope** (the monk), an additive acting layer (lean under the weight, head looks, shaking legs on the ledge), wind-driven scarf.
- **Worlds** (`tools/blender/b2world.py`): displaced snow terrain with sparkle and bump, jagged White Teeth peaks, CC0 pines and rocks snowed by surface normal, a cliff with a narrow ledge, pegs and a rope, falling pebbles, a procedural mountain monastery (stone walls, stairs, lacquered gate with studded doors open, curved tiled roofs, stone and paper lanterns with real light, a bronze bell in a tower that swings on each ring), deterministic snowfall with streaks.
- **Blade:** black-steel greatsword, brushed metal roughness, fuller, glowing runes (they wake when he takes one more step), M.Y. engraving, wrapped grip.

## Shots (24, cut on the voice, 85.5 s)
1 macro push along the blade (hook card) / 2 drone: tiny hero, footprints / 3 side track, counter 10.0 -> 9.6 / 4 low front, his face / 5 behind, climbing / 6 crane reveal of the White Teeth / 7 macro hand on the rope / 8 the ledge, legs shaking, pebbles into the clouds / 9 crushed to one knee, counter red 9.9 / 10 he rises, runes glow, counter green 7.2 / 11 night 4, storm / 12 hand vanishes in the white / 13 silence, he looks up, warm glow / 14 the bronze bell: one ring, then another / 15 the wall rises out of the clouds / 16 symmetric gate wide / 17 the old man in the doorway, lantern / 18 he looks at the blade / 19 his POV onto the blade / 20-21 "That sword left this mountain thirty years ago... never come back without its master" (lip-sync) / 22 hero reaction / 23 his eyes move to you / 24 ECU "So where is he?" + end card PART 3 · THE FIRST LESSON.

Sound: tools/audio.py dark score in D, footsteps matched to every walk cycle, blade groan at the kneel, shimmer when the runes wake, blizzard layers, temple bell (new inharmonic bronze synth) on the words, music dips for the silence beat and the last line.
