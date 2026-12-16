# OXTBox: a name to type, and the pause screen is a menu file (15 Dec 2026)

Two more steps of the menu screens (LIB_SCREENS s1-15 and s1-16). Menus are plain text files made with the Menu Screen Maker;
now a menu can ask for a name, and the games' own pause screen is one of these files, in the Game Player and in the xt3d bench.

**LIB_SCREENS: a name to type (s1-15)**
- An item with `ask: name` in its line (`item  save  Save as *  ask: name  do: save game`) becomes a box typed in place: pick
  it, and the line shows the name where its `*` is, with a `_` after it. Up to 20 letters, spaces too.
- Every key goes to the name while it is typed, never to the game. Backspace takes one back; no space first, never two together.
- Return (or a click on it) keeps the name and the game hears the pick with it; an item with its own script gets it as `pName`.
  Escape, or a pick of another line, leaves it and keeps nothing.
- The name is made safe for a file name: no `\ / : * ? " < > |`, no dot at the end, and names Windows keeps for itself (CON,
  LPT1...) get a `_`. A name not given yet shows "...". The game can give one first (the last one used).
- Only plain letters, digits and signs for now (no é or ü).
- Menu Screen Maker: Does > **Asks a name first** (with any action); typing in the picture says what would go to the game.
  The Maker now also reloads a menu library that is too old to know names (it threw an error the first time).
- Example: `Data/Default/MyGame/Screens/Name_Example.txt`.

**LIB_SCREENS: the frame of a menu (s1-16)**
- Five more lines a menu file may have: `title` (words above the lines), `hint` (words under them), `box` (round it all: colour,
  edge, how see-through, room around), `line back` (a box behind each line) and `lit back` (the lit line's box).
- They work in the Maker's picture and in hosts that paint the menu themselves (the xt3d bench).
- Menu Screen Maker: Menu tab > **Frame v**: Title..., Hint..., the three boxes, "As the pause screen", None.

**Game Player: the pause screen is a menu file (s1-16)**
- `LIB_SCREENS/Data/GUI/Menus/default_pause.txt`: PAUSED, RESUME and EXIT in the dark box with the green edge, the lit one solid
  green, the hint under them. Compared with the old one place by place: the box 285 wide instead of 280, RESUME 3 pixels lower.
- EXIT now asks "Are you sure?" first (No lit first). Escape goes back a page, then goes on with the game.
- The mouse is the menu's: the game under it never hears the click.
- Your own file wins: `Documents/Data/GUI/Menus/<Game>_pause.txt` for one game, `default_pause.txt` for all of them.
- No file, or a menu already up (the GAMES list): the old pause screen, as before.
- Installed games get the file (and the list of script error words from s1-14).
- Tried in the Game Player by hand: works.

**xRay (xt3D bridge): the games bench pauses the same way**
- Escape in a game shows the same pause file, drawn by raylib over the last picture (as the GAMES list is). While paused nothing
  moves, so the picture is drawn again only when the menu changes: a key, the mouse, a page.
- Keys, mouse hover and clicks work; RESUME goes on, EXIT asks and stops the game, Restart restarts it.
- The veil under it is black (it first took the bench window's own light colour and the view went white).
- Tried in the bench by hand: works.

Checked: every LIB_SCREENS test, each on two engines (OXT-Beyond and LiveCode 9.6.3 server, no window), all pass, with four new
ones (a name, the Maker and names, the pause screen from the file against the old one, the Maker's Frame menu); the Game Player's
other tests and the bench's console test pass; a new no-window test for the bench's pause.

Not yet: the Python window. Next on the list: the Screen, Sound and Controls pages (s1-17).
