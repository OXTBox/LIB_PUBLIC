# OXTBox: what a menu item does, grey items, and pages for Screen, Sound and Controls (14 Dec 2026)

Until now a menu made with the Menu Screen Maker only looked like a menu. Now each item can say what it does when it is picked, and what it
needs to be picked at all. Items that can't be picked show grey, and the arrows skip them. The tool's owner looked it over and shaped two parts
of it: Screen, Sound and Controls open whole pages, and the preview switch got clearer names.

**LIB_SCREENS: what an item does**
- **Where:** under the list in the Maker, for the item the cursor is in: a **does** menu and a **needs** menu.
- **The choices are lines of a text file,** `menu_maker/menu_actions.txt`. A line more there is a menu line more; no script changes.
- **The same names as the three dot menu:** Continue, Restart, Exit, Glow, Choose sounds, Console end in the Game Player's own handlers.
- **Nothing chosen:** the game is told the item's name. EASY, MEDIUM and HARD on a title screen need nothing set; the game hears "easy".
- **In the file:** `item  load  Load game  do: load game  needs: saved game`.
- **A renamed line keeps its action;** a pasted or imported list keeps actions only where the words are the same.
- **Nothing happens in the design view.** A pick there only says what it would do, for example "The game ends and its window closes".

**Grey items**
- **An item can need something:** a saved game, a next level, levels, its own controls.
- **Example:** CONTINUE on a title screen needs a saved game. A first-time player sees it grey and the cursor goes straight to the next line.
  After a save it is lit. One menu file covers both.
- **Example:** one pause screen with a Controls line, used in every game. In a game with a keys file it opens the keys window; in a game
  without one it is grey, so nobody picks it only to be told "these keys can't be changed".
- **The grey is worked out,** from the item's own lightness and the colour behind it, so it fits any look without a new colour control.
- **The game is asked once,** when the menu is built, never per key press.
- **Preview: Init / Active.** The Maker can't know whether a save exists while you design, so this switch shows both: Init is the screen a new
  player first sees, Active is the screen once everything is there. It changes only the preview, never the menu.

**Screen, Sound and Controls open pages**

The owner's point: in the three dot menu, single settings like Full screen or Music volume are quick and clean. But a player who clicks
"Screen" on a menu screen expects a page with every screen setting.
- **A page is a file,** in a folder of its kind: `Data/GUI/Screen_Options`, `Data/GUI/Sound_Options`, `Data/GUI/Keybind_Editor`.
- **Two ways to make one:** `default_screen_options_card.livecode` for most games, or a game's own, such as `MeadowMarsh_screen_options_group.livecodescript`.
- **Which file:** the one the item names, else the game's own, else the default. The player's own Documents/Data is looked in first, so their copy wins.
- **In the Maker,** the needs menu of such an item has "Its page file": found by its name, or a file chosen. A chosen file is kept relative to its
  Data folder (`opens: GUI/Screen_Options/...`), so the menu works on any PC; a file outside a Data folder is refused.
- **Not built yet: the pages themselves.** Today Controls opens the keys window we already have; Screen and Sound say their page comes later.
- Full screen, the volumes and Window size left the does menu. The three dot menu keeps them.

**For those who script**
- `Screens.MenuHost target, "Pick", "Has"`: the pick gets line, id and action; `Has(need)` answers true or false.
- `Screens.MenuGrey(line)`, `Screens.CheckMenu` (ask again after something changed), `Screens.ItemPart` / `Screens.SetItemPart`.
- `Screens.PageFile(opens, folder, name, game)` finds a page's file; `Screens.DataRoots()`, `Screens.DataRelative(path)`.
- **LIB_DEV, the Game Player:** `Player.MenuDo` and `Player.MenuHas` answer these actions. What they don't know goes to the game as
  `<Prefix>.MenuPick id, action` and `<Prefix>.MenuHas(need)`. No game loads a menu file yet; that is a later step.

**Tests**
- New: `tests/t96_actions_grey.txt` (actions, needs, grey, pages, the lookup) and `tests/t97_player_menu_actions.txt` (the Game Player answers).
- All pass in both engines, OXT-Beyond and the older headless engine. All 62 games still play under the menu.
- Not tried yet: the file chooser for a page in a real window, and the xRay bench, which doesn't answer these actions yet.

**Also in this push**
- **LIB_VectorMap:** this morning's work sessions are on the calendar map.
- **LIB_DEV:** the Priority Tube and the notes for the next step.

**Next:** long lists that scroll. The Screen, Sound and Controls pages themselves come with the settings step.
