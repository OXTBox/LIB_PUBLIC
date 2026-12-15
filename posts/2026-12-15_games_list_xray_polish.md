# OXTBox: the GAMES list in xRay, polished after a hand test (15 Dec 2026)

A follow-up to today's post on the GAMES list in xRay. The tool's owner played it by hand in the games bench and sent three notes;
all three are fixed, tried again by hand: "everything works fine".

**xt3D bridge: the games bench**
- **Thinner letters.** The menu's vector letters were 4 pixels wide (the menu file's `style bold` doubles its `line width 2`); the
  bench now draws them at half the file's width (`kMenuLineK 0.5`), so 2. The menu file itself is unchanged, so the XT list keeps
  its look.
- **Subtler glow, so the names read.** While a painted menu is up, the lit line's own glow strokes are a quarter of the file's size
  (`kMenuLitGlow 0.25`) and the neon blur over the picture is 0.128 of the usual (`kMenuGlow`), the only glow the other lines have.
  Games keep their full glow. The owner: "subtle but effective".
- **Return and Space belong to the game.** After a click on the bench's Game list button the keyboard stayed on that button, so
  Return or Space inside a game pressed it again and the list came back. Now the bench's buttons never take the keyboard, a game
  started from the bench clears it, and while a game plays Return, Enter and Space never press a bench button. They do nothing
  unless the game or a menu that is up uses them. Games that start from a click (Antack) were never affected.
- Left / Right on the list step through the game styles (road, ball, maze...), all of them first; that already worked.

Checked: the bench script compiles (LiveCode 9.6.3 server, no window); every change tried by hand in the games bench.

Next on the list: menu pages with Back, and "Are you sure?".
