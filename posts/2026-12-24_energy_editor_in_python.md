# The Energy Editor runs in Python, and texts for our download pages (24 Dec 2026)

**The Energy Editor in the Python window (xtalk_py)**
- The same xTalk script, unchanged, now also runs in our Python engine: the list of powers, the sliders, the cost table, the menus, the F4 console, saving, and the
  SPELL SPLAT duel. It is the seventh of our own apps there.
- We fired all 17 powers and compared every control with the xTalk engine. What still differs is listed, with the reason, in `tools/own_apps_check.py`.
- **Not there yet:** the AI port (Python has no network ports here) and the system's color picker. It is slower too: about 20 to 45 frames a second, and about 20 in the duel.
- To try it on our setup: `tools/open_app.sh energy_editor`, or number 8 in `open_python_app.bat` (LIB_BAT).

**Better for every game and app in the Python window**
- The F4 console no longer mixes up the first letters you type.
- Scripts get `escapeKey` and `functionKey` messages.
- Groups fit themselves round their controls, and a locked group cuts off what is outside it.
- Text margins, tab stops, sliders, borders and the lit line in a list are drawn as the xTalk engine draws them.
- `select after char 3 of tField`, `send "arrowKey down"` and `the controlAtLoc` work as they should. What we measured is in `docs/LIVECODE_FACTS.md`.
- Checked after that: 66 of 68 games play without a script error (the other two are old test scripts), and all 227 raylib examples run.

**Our itch.io pages (LIB_PUBLIC)**
- `itch/pages/ITCH_PAGES.html` has the texts for the three download pages: Energy Editor, Vibecode3D and the raylib-xtalk games. The pages themselves come next.

**Under the hood**
- **LIB_SYSTEM:** the state of things, the last test run, one ticket closed (groups), one extended, and two new: the Energy Editor's speed in Python, and a speed check that fails only
  while the PC is busy.
- **LIB_DEV:** our work list, the hand-off, and the engine table's notes.
