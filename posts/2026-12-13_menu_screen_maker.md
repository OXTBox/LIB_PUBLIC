# OXTBox: the Menu Screen Maker, a tool for a game's on-screen menus (13 Dec 2026)

New today: a small tool for making the menus a game shows on its screen. Type the menu as a list, pick the look, and see
it at the size the game will show it. No game loads these menus yet; that is a later step.

**LIB_SCREENS: the Menu Screen Maker**
- Open `menu_maker/Menu_Screen_Maker_Launcher.livecode`. The list is on the left; the picture on the right is 900 x 600, the size of
  our usual game window.
- **The list:** a line is an item, an empty line is a gap. The ^ and v buttons move a line. Tab indents one: it will become
  a page of the item above it (saved already, not shown yet). A whole list can be pasted or imported, and the old one put back.
- **The look:** font, size, bold, italic, underline, 3D, left / center / right, line height, and nine places on the screen. A font
  the computer doesn't have, or a menu too big for the screen, is reported at the top.
- **Colours, shadow and glow**, set twice: once for the normal items and once for the lit item, the one the player is on. Shadow and
  glow each have on / off, a colour and a size.
- **The picture is live:** the up and down arrow keys and the mouse move the lit item; Enter or a click picks it. For now a pick only says
  which item it was.
- **One text file a menu**, easy to read and to edit by hand. Comments and lines the tool doesn't know stay in place. An
  example is `Data/Default/MyGame/Screens/Example.txt`.
- **The window can be rearranged:** move or resize its controls in the editor and save, and later updates leave them there. Its
  script is a separate text file, put in with `put_script.py`.

**LIB_SCREENS: for game makers**
- The tool's picture is drawn by the library, with the calls a game will use: `Screens.LoadMenu`, `Screens.BuildMenu`,
  `Screens.MenuHost` (who hears a pick), `Screens.MenuKey` and `Screens.LightMenu`. The pause screen is unchanged.
- Only the two items that change are redrawn when the lit item moves.

**Measured**
- Making a six-item menu takes 1 to 2 ms with no window open. Shadow and glow on every item add about 3 ms to a full drawing. How
  they do over a moving game in a real window is not measured yet.

**LIB_SYSTEM**
- Issue 0059, found and fixed: `unlock messages` inside a helper also ends the caller's `lock messages`. Every change in the tool
  took 215 ms in the editor; it now takes 3. The cure is to keep the old value of `the lockMessages` and set it back.

**LIB_VectorMap**
- The working sessions of 12 December are saved on the calendar.

**LIB_DEV and the plan**
- `LIB_SCREENS/MENU_SCREENS_BIG_PLAN.md` has the next steps, and they are at the top of the Priority Tube: ready-made actions and grey
  items, long lists that scroll, lists that fill themselves, pictures beside items, and then **GAMES**, a scrolling list of our games
  with their GIFs, inside the engine. After that come pages with Back, "Are you sure?", and games that load their pause screen from a file.

**Tests**
- The new menu tests and the older pause screen, options and glow tests pass in OXT-Beyond and in the older headless engine. The
  look was checked in a real OXT-Beyond window. The Python window doesn't have these menus yet.
