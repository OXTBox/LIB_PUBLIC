# OXTBox: the game shoots the words you click, and overlays in the Game Player (21 Dec 2026)

**The game's ship shoots the clicked words** (LIB_GAMES, LIB_SCREENS, LIB_ig3d, Vibecode3D)
- A menu laid over a playing game can let the game take part: the ship aims at the mouse, and the word you click is shot, bursts,
  and is then picked. In the Menu Screen Maker: pick a game in the Game tab, then **Effects > The ship shoots the words** in the Menu tab.
  In the menu's text file it is one line, `shots on`.
- Four games can do it: Rock Field (the ship turns to the mouse), City Shield (a shot goes up from the nearest block; a click beside the
  words fires a free burst), Bat Duel (the bat follows the mouse and throws a ball at the word; a click beside the words serves, and it
  serves by itself after a second) and Squad Buggy (the gun shoots while the buggy goes on driving).
- While the mouse belongs to the menu nothing is lost: no blocks, no points, no soldiers. With no menu over them the games play exactly
  as before (checked: the old and new scripts side by side, 1500 steps with three seeds, the same play).
- How a game joins in, in LIB_ig3d/ENGINE_CONTRACT.md: `Game.OnMenuAim pX,pY` and `Game.OnMenuShot pX,pY,pId`, and the game answers
  `Menu.ShotLands` when its shot arrives (if it does not, the word is picked after 0.9 s anyway). The timing is the same in all four.
- The ship is not kept aiming while the console is open: then the console has the mouse.

**A game's own overlay in the Game Player and the xt3d bench** (LIB_SCREENS, LIB_DEV, xt3D_Raylib_Livecode_Bridge)
- An overlay is a menu file drawn over a game while it plays. Save one from the Maker as `<Game>_overlay.txt` (for example
  `BatDuel_overlay.txt`) in `Documents/Data/GUI/Menus` and the Game Player shows it over that game.
- A click on one of its lines goes to the overlay; anywhere else goes to the game. The pause menu opens over it, and its snow stands still
  while paused. The ... menu has Hide overlay and Show overlay.
- To try one without saving: F4 for the console, then `Player.OverlayTry "<a menu file>"` (in the bench `xbOverlayTry`), for example
  `LIB_SCREENS/tests/fixtures/Overlay_snow.txt`.
- Cost: Squad Buggy in the player, measured without a window, 11.4 to 11.6 ms a drawing with no overlay, 11.7 ms with the snow overlay.
- Both hosts make only thin calls: a second copy of lib_screens draws the overlay (`Screens.OverlayOpen`, `Screens.OverlayStep`,
  `Screens.OverlayClick`...).
- Known: a game that reads the mouse button itself (Squad Buggy) also fires when an overlay line is clicked in the Game Player (ISSUES 0071).

**Tests**
- LIB_SCREENS: t120 (the three games shoot, about 45 checks for each game on each engine) and t121 (overlay in the Game Player, 38 checks),
  both on OXT-Beyond and LiveCode 9.6.3, t121 also in the Python window. All older menu tests still pass.
- xt3D_Raylib_Livecode_Bridge: tests/overlay_bench_headless.txt.

**Smaller things**
- LIB_SYSTEM: ISSUES 0071, status notes. LIB_DEV: handoffs, and the finished items are off the Priority Tube, our to-do list.

Next: the Hiding review (hl-01), and a mouse lag test with busier menus (s1-33).
