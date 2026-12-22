# Title card, the keepsake look on every menu, DeepDive's preferences (21 Dec 2026)

## The title card (tube s1-02)
- **MAIN** on the pause screen (above EXIT). It asks "Are you sure?" first, then the game stops and its title card shows over the
  darkened game: the game's name ("DeadDays" reads "Dead Days") and **PLAY**, nothing else. PLAY starts the game over. Escape does
  nothing there; the ... menu stays above it and its Resume is PLAY too.
- A game with its own title card (`<Game>_title.txt` in a Data folder) opens on it once the loading screen is gone; PLAY then lets
  it begin. Reset and picking a level never bring it back. Every other game starts straight away, as before.
- Every game gets `Data/GUI/Menus/default_title.txt`; a player's own copy wins, as with every menu file.
- Both players: the Game Player and the xRay bench (painted there).

## The keepsake look
Our menus now look like the old Vibecode3D Title card: black bold letters (Ebrima) drawn only by a green glow, no boxes behind
the lines or around the menu; the lit line has dark green letters and a bigger, lighter glow. On the pause screen, the title
card, uDead's pause screen and the GAMES list; the ready-made screens and the Screen / Sound / Controls pages wear the look of the
menu that opens them. The old green boxes are kept as examples (`Data/Default/MyGame/Screens/Green_*_Example.txt`).
New lines a menu file may have:
- `title glow  121,126,180  size 30`: the title's own glow (blue-grey here). Without one the title and the hint glow as the lines.
- `title pulse  on`: the old Title card's TitleGlow, alive again: every 100 ms the title's glow grows or shrinks two steps between
  22 and 35 and its colour drifts a little (kept near the file's colour). It is on for the title card.
- The pause screen's lines are 50 high (were 58) so all seven fit the xRay bench's view.

## Fixed from play notes
- The ... menu could not be clicked over the title card (nor over the pause screen): the click fell through the ... onto the menu's
  dark veil, which kept it. A click beside every line now goes to the player, which opens the ... menu.
- No roll-over on the title card: PLAY was its only line, so always lit. A menu with one line now shows it lit only while the
  mouse is on it (or after a key); Return still plays.
- **DeepDive**: its preferences panel came up on Escape. Now its pause screen (`DeepDive_pause.txt`) has **PREFERENCES**, a page
  with Most air and Danger, stepped with Left / Right or a click on < >; the game takes a new value at once. A menu line
  `set: game:<name>` asks the game itself: it answers `function Game.OnSetting pName, pStep` (new in LIB_ig3d's engine contract),
  so any game can put its own settings on its pause screen.

## Tests
New: LIB_SCREENS t122 (the title card, 25 checks) and t123 (DeepDive's preferences, 9 checks), each in the two xTalk engines and
the Python runtime; the bench's title card test (12 checks). The whole LIB_SCREENS set and the bench's menu tests pass in both
engines (3288 checks); the tests of the old boxed look use the green example now.

Changed: LIB_SCREENS, LIB_DEV (Game Player), LIB_GAMES (DeepDive), LIB_ig3d (engine contract), raylib-xtalk (the xRay bench).
Next in the tube: s1-23 (fonts that travel with a game) or s1-33 (a mouse-lag test).
