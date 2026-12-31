# Blender skills: how they run in this project

Installed 31 Dec 2026 from public MIT repos (read in full before install):
- roble3/cc-blender-skill: animation-quality-gate, blender-cameras, blender-lighting
- el4cteo/blender-skills: blender-core, blender-weather-fx, blender-facial-shapekeys
- arjun988/blender-skills: camera-cinematography

Here Blender is the `bpy` Python module (Blender 5.3, run with plain `python3`), not the Blender app and not an MCP server.
- el4cteo tool scripts run directly: `python3 .claude/skills/blender-weather-fx/scripts/precipitation.py -- --help`
  (`run_in_blender.py` needs a Blender executable, which we don't have; call the tool script with python3 instead.)
- roble3 skills mention `mcp__blender__*` tools and `../text-to-blender/...`: not installed here; use their recipes as bpy code inside tools/blender/*.py.
- Our own pipeline (tools/blender/bkit.py, b2world.py, blade02.py, b2post.py) stays the base; use these skills for camera, light, weather and face decisions and for the animation quality gate (contact sheets before every final render).
