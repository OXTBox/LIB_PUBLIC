# OXTBox: menu pages with Back, and "Are you sure?" (15 Dec 2026)

The next two steps of the menu screens (LIB_SCREENS, step s1-13). Menus are plain text files; now they can hold pages, and they
ask before the picks you can't take back.

**LIB_SCREENS: pages**
- An item with indented lines under it opens them as its own page, in the same place with the same look. Pages can hold pages.
- **Back** is added at the end of every page by itself; Escape goes back one page too. On the first page Escape pauses, as before.
- The example menu `Data/Default/MyGame/Screens/Pages_Example.txt` has an Options page, a Sound page inside it, and Restart, Save
  and Exit.

**LIB_SCREENS: "Are you sure?"**
- Restart, Exit, and Save game over a game already saved ask first: the question in grey, then **No** (lit first), then Yes.
- No or Escape goes back to the line you picked; Yes does the pick.
- One item can say otherwise in its file line: `ask: yes` or `ask: no`.

**Menu Screen Maker**
- The picture turns the pages; the status line says which page is up, or what is being asked.
- Each item's "does" line says when it asks first.
- The Maker checks it has the newest menu library loaded, and Escape goes back even while the item list has the keyboard.

**xRay (xt3D bridge)**
- The games bench draws the pages and the question the same way, with no change of its own.

Checked: 20 menu tests, each on two engines (OXT-Beyond and LiveCode 9.6.3 server, no window), all pass, among them a new one
for pages, Back, Escape and the question; the Maker's layout test passes.

Not yet: the Game Player's pause screen and its ... menu are not menu files yet (step s1-16), so they don't ask yet.
Next on the list: My script (s1-14).
