# Using these Blender skills in this project (31 Dec 2026)

We run Blender as the Python module `bpy` (pip install bpy==5.3.1), not a Blender binary, and there is no Blender MCP server.
So the `run_in_blender.py` launcher and the `mcp__blender__*` calls in these skills do not apply. Instead:

- Run a tool script inside our own python3 process: set `sys.argv = ['tool.py', '--', <tool args>]`, put the tool's `scripts/` folder
  on `sys.path`, then `runpy.run_path('<tool>.py', run_name='__main__')` (tested: blender-weather-fx precipitation.py made a
  48-frame looping snowfall, 30k flakes, and saved the .blend).
- Or read the skill for its values and methods (lighting, cameras, fog, snow) and build them into our own scene script,
  e.g. tools/blender/inside01.py.
- animation-quality-gate: our contact sheets are made with ffmpeg tile; its "no final render without a contact sheet" gate matches our rule.
Sources and licences: SOURCE.md in each skill folder (all MIT).
