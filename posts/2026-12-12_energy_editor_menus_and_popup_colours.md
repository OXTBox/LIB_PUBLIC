# OXTBox: Energy Editor menus open, popup menus readable in both engines, and two Python window fixes (12 Dec 2026)

A day of repairs. The Energy Editor's menus work, popup menus use the right text colour for the engine they run in,
and two of our tools now look in the Python window the way they do in LiveCode and OXT-Beyond.

**LIB_EMITTERS (the Energy Editor)**
- Power, Element, Form, View and Help at the top now open their menus. The titles were see-through shapes, and
  LiveCode and OXT-Beyond send a click on a see-through shape to whatever lies behind it. They are now filled with the
  bar's own colour, so they look the same and take the click.
- **Help > About** has a way back: a "Click to Return (or Escape)" button. A click anywhere on that screen works too.
- The left and right arrow keys no longer flip to another card by accident. If no script handles an arrow key, xTalk
  turns the page, and one of those pages was blank.
- **Help > Keys** closes with a click as well as with the H key.

**Popup menu colours, in ten projects**
- A script can't set the background of a popup menu, only its text colour. The rule is now the same everywhere: black
  text in LiveCode, white text in OXT-Beyond, chosen on the line before the `popup` command. A stack saved as a program
  from either one therefore gets the right colour too.
- **LIB_MENU**: `Menu.Ink()` answers the colour, `Menu.InkPopups` sets it for every popup button of a stack, and
  `Menu.Environment()` tells OXT-Beyond, LiveCode and our Python engine apart, and whether it runs in the editor, as a
  built program or with no window. An earlier contrast checker was tried on the way and removed: one plain rule
  does the job.
- **LIB_DEV**: Game Player, Project Map / On Git or Not boards, Priority Tube, Game Browser, Status Browser.
- **LIB_GIF** (Sequential Runner), **LIB_AUDIO**, **LIB_GUI**, **LIB_EDITOR**, **LIB_ig3d** (the console and the core script),
  **Vibecode3D** and **xt3D_Raylib_Livecode_Bridge** (the xt3d bench and its generated engine script) follow the same rule.
  LIB_EMITTERS is the tenth.

**xtalk_py (our Python engine)**
- `lock messages` now works. It was ignored, so a stack that changed cards while opening got its messages too early;
  the Energy Editor showed 4 script errors that way. It shows none now, with its script unchanged. `openStack` and
  `openCard` also go to the right card when the card changes during opening.
- A picture set on a single character of a field (its `imageSource`) is drawn. The BitEditor's glyph list showed a * in
  place of each small picture. The pictures stay with their lines when the field is sorted, and a `textHeight` set by
  a script counts.
- Both were measured in LiveCode first; the facts are in `docs/LIVECODE_FACTS.md`.

**LIB_SYSTEM**
- Issues 0048 (Energy Editor errors) and 0049 (glyph pictures) are fixed. 0051 carries the popup colour rule.
- New: 0057, a games survey that drew 16 games darker for a few minutes; not caused by these changes. 0058: our Python
  window still lets see-through shapes take clicks, unlike the other two engines.

**LIB_VectorMap**
- The working session of 11 December is saved on the calendar.

**LIB_DEV (the list of what comes next)**
- New on the Priority Tube: can LibreOffice Calc send commands to a real-time window? Research only, not started.
- Top of the tube: a small editor for a game's on-screen menus.

**Tests**
- Menus and the Energy Editor: 602 checks pass, counted over OXT-Beyond and the older headless engine. One fails in both:
  LIB_ig3d's old core script doesn't compile on its own. It didn't before this work either.
- Python engine: the whole test list passes, and all 67 games ran with no new errors (the games were run before the
  last small fix, the one for sorting).
- Seen in a real window: the Energy Editor's About screen, and the boards' menu colours in both engines. The other
  popups were only tested with no window.
