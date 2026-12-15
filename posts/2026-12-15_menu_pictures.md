# OXTBox: pictures beside menu lines, and a GAMES list to choose a game (15 Dec 2026)

A menu made with the Menu Screen Maker can now show a picture beside each line: a still, and the lit line plays its GIF. On top of
that comes the first real use: a GAMES list that shows all our games, each with its own small moving picture, and plays the one you
pick in the same window, then brings you back to the list. The tool's owner tried it by hand: "very nice", then "Excellent".

**LIB_GIF: small copies of the hand recordings**
- `python/small_gifs.py` makes half-size copies (240 x 160) of a GIF log, and leaves the originals untouched (checked by hash).
- Halving greys one-pixel lines, so five ways were compared on one page. The owner picked **thin**: the lines are made twice as
  wide first, then halved. A still (the first good frame) is made beside each small GIF.
- 71 recordings: 21.0 MB became 14.6 MB, plus 71 stills (0.5 MB in all). The recordings themselves stay local.

**LIB_SCREENS: pictures beside menu lines**
- **In the file:** `picture  left` (or `right`, `above`, `off`), with a size if you like: `picture  left  240,160`.
- **A line's own picture:** `picture: Box` in its line (Box.png as the still, Box.gif plays while it is lit).
- **Found by name:** `picture  left  by name`. A line with no picture of its own takes the one named after its words, in either place:
  `Data/GUI/Menus/<menu>/<line>.png` or `Data/Images/GUI/<menu>_<line>.png`. `<menu>` is the menu file's name. Spaces may be `_`.
- **Defaults:** after those, `Data/Images/GUI/Default/<line>.png` (one for those words in every menu), then
  `Data/Images/GUI/Default.png`, one picture for every line: the owner's gradient, black to 54 % grey.
- **Nothing found is no problem:** the line's picture stays there, empty, and holds the space.
- **The player's own Data folder** (Documents/Data) is looked in first, so a player's picture wins over ours.
- **Mouse over pictures:** `picture mouseover  on`. Pictures take the mouse like the words do (pointing lights the line, a click picks
  it), and the lit line's picture wears the lit shadow and glow. The arrows and the mouse always show the same line.
- **Speed:** only the lines on screen have pictures; stills are kept in memory once read, so scrolling reads nothing. Seen at 30 fps.
- **In the Maker:** a Pictures button: Off / Left / Right / Above, a line's own picture, Find by name, Mouse over pictures.
- **Found on the way:** on Windows, loading a GIF by file name from the Linux side took 1.7 to 14 s; reading its bytes takes 6 to
  65 ms. The library reads bytes now (LIB_SYSTEM ISSUES 0060).

**The GAMES list (LIB_SCREENS/games)**
- Every game we have, in one scrolling list with its picture; Left and Right go through the styles; the newest small GIFs are used.
- Pick one and it plays in the same window; quit it and you are back in the list, on the game you played.
- `GameList.exe` starts it on its own (the Game Player launcher, renamed). LIB_DEV's game launcher now finds games there too.

**Tests**
- New: `tests/t100_pictures.txt` (78 checks: sides, sizes, by name, defaults, empty pictures, mouse over, the Maker) and
  `tests/t101_games_list.txt` (18 checks). All menu tests pass in both engines, OXT-Beyond and the older headless engine.
- A small fix inside: the file reader took `picture` for `picture mouseover`; it now takes the longest setting name that fits.

**Also in this push**
- **LIB_DEV:** the Priority Tube (the next item is the GAMES list in xRay) and the handoff notes.
- **LIB_SYSTEM:** ISSUES 0060 and the status page. **LIB_VectorMap:** the session maps redrawn.
