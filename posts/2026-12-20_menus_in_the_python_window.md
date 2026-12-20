# OXTBox: the menu screens, now in the Python window too (20 Dec 2026)

`xtalk_py` runs our xTalk stacks and games in Python, in a window of its own. Our menu screens now work there, from the same files and scripts.

**What you can see**
- The GAMES list, with glows, and the picture of the lit game moving
- The pause menu with its Screen, Effects and Sound pages
- The nine ready-made screens, from Game over to Credits
- The "..." menu, all of it inside the window, its submenus too

**Try it** (Linux, or WSL on Windows, with the projects side by side in one folder and the `.venv` xtalk_py uses)
- `xtalk_py/tools/play_xt.sh GameList` opens the list of games. Return plays the lit one; close the game and the list is back.
- `xtalk_py/tools/play_xt.sh SquadBuggy` opens one game. Any game's name works.

**New in xtalk_py**
- GIFs play in images, read by a small reader in plain Python. A still menu uses almost no processor time.
- Every font on the computer can be used. Arial, Consolas and others were drawn up to 32% too wide; widths are now 2 to 8% under the original engine's.
- Many details now answer as the xTalk engines do: searching in lines and items, sort, `repeat ... step -1`, deleting a variable's object, a command that
  returns an array, errors through `dispatch`, going to a hidden stack, `ceil`, `floor`, `measureText`, the `mode` of a stack. They are written down in
  `docs/LIVECODE_FACTS.md`.
- A stack made by a script can be deleted, and a closed game no longer stays behind in memory.
- `tools/run_xtalk_tests.py` runs our engine test files in Python.

**Good to know**
- Games are still silent in this window.
- Python cannot read saved binary stacks, so the Menu Screen Maker itself does not open here.
- See-through buttons, fields and groups are still drawn solid. Full screen was not tried.

**Tests**
- All of xtalk_py's own test files pass, with new checks for all of this. All 67 games start and play through the xRay bench with no new error; Sonnet Glaze lost one.
- Of the 29 menu test files, 16 pass completely in Python. Nine need the Menu Screen Maker's stack file. Three have a check that Python answers differently, and one
  has a timing check that passes when it runs alone.

**Also**
- The project's status, issue list, handoff and Priority Tube are up to date.

**Next**
- Overlays in the Menu Screen Maker: a layer that works with the menu, the mouse and the console.
