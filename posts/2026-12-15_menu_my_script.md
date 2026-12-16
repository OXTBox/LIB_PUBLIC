# OXTBox: menu items with their own script (15 Dec 2026)

The next step of the menu screens (LIB_SCREENS, step s1-14). A menu item can now run a script of its own, written in the Menu Screen
Maker and checked before anything uses it.

**LIB_SCREENS: an item's own script**
- A menu file can have a script beside it: `Pause.txt` gets `Pause_script.livecodescript`. Loading and saving the menu carry it along.
- Handlers are named after the message, a dot, and the item, as if the menu were a giant popup menu and each line one of its items:
  - `on menuPick.sound pName, pHost`: picked (a click, Return or Enter), for an item whose Does is **My script**
  - `on mouseEnter.sound pName, pHost` / `on mouseLeave.sound pName, pHost`: lit by the mouse or the arrow keys / no longer lit
  - `on arrowKey.sound pKey, pName, pHost`: Left or Right while it is lit; with no such handler the game keeps the key
- `pName` is the line's name in a list that fills itself (a level, a saved game); `pHost` is the game showing the menu. The script runs
  in a hidden button, so it reaches the game with `dispatch "MyHandler" to pHost`.
- A script is tried on a spare hidden button first. Only one with no mistake is used; the last good one stays until the new one is
  right. A mistake while a handler runs is caught and kept, and doesn't stop the game. An item with no handler tells the game its pick,
  as before.

**Menu Screen Maker: the Script tab**
- A fourth tab, **Script**, beside Game, Menu and Overlay. The items are on the left: a click goes to the item's handler (an item
  that only tells the game gets one, and Does: My script). The script fills the space of the picture.
- **Add a handler** makes any of the four from a template for the chosen item, or all of them.
- The script is checked as it is typed: "Line 4, character 7: ..." with the engine's own words. **Check** selects the line. A handler
  written twice is caught too (the engine allows it, and only the first would run).
- Save keeps the script as typed, also with a mistake, and says so. Nothing runs in the Maker: a pick in the picture only says which
  handler a game would run.
- The engine's words for a mistake come from a list LiveCode has built in; OXT-Beyond's copy of that list is empty, so the library
  carries its own (`default/script_errors.txt`).
- Example: `Data/Default/MyGame/Screens/Script_Example.txt`.

Checked: 22 menu tests, each on two engines (OXT-Beyond and LiveCode 9.6.3 server, no window), all pass, among them two new ones (the
library's scripts; the Maker's Script tab); the Maker's layout test passes; and the owner's own hand tests of the mistake finding.

Not yet: games don't load menu files yet (step s1-16). Next on the list: a name to type (s1-15).
