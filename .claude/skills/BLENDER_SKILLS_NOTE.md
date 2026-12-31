# Blender skills: how they run in this project

Installed 31 Dec 2026 from public MIT repos (checked 31 Dec 2026: every script parsed for imports and risky calls, none use the network, `run_in_blender.py` only launches Blender, `animation_contact_sheet.py` writes a report file; not read line by line):
- roble3/cc-blender-skill: animation-quality-gate, blender-cameras, blender-lighting
- el4cteo/blender-skills: blender-core, blender-weather-fx, blender-facial-shapekeys
- arjun988/blender-skills: camera-cinematography

Here Blender is the `bpy` Python module (Blender 5.3, run with plain `python3`), not the Blender app and not an MCP server.
- el4cteo tool scripts run directly: `python3 .claude/skills/blender-weather-fx/scripts/precipitation.py -- --help`
  (`run_in_blender.py` needs a Blender executable, which we don't have; call the tool script with python3 instead.)
- roble3 skills mention `mcp__blender__*` tools and `../text-to-blender/...`: not installed here; use their recipes as bpy code inside tools/blender/*.py.
- Our own pipeline (tools/blender/bkit.py, b2world.py, blade02.py, b2post.py) stays the base; use these skills for camera, light, weather and face decisions and for the animation quality gate (contact sheets before every final render).

Added 31 Dec 2026 (owner said yes): `blender-hair-grooming` (el4cteo, MIT; both scripts parsed: no network, process or file-deletion calls) and `storytelling-hooks` (yaxeen, MIT; text only). House rule wins over the hook skill: no follow/like/comment asks.
