# OXTBox: menus in vector letters, and tabs for the Menu Screen Maker (13 Dec 2026, night)

Third and last post of the day. The Menu Screen Maker, where you design a game's menu and see it at its real size, now writes in the same glowing
wireframe letters our games use, and its window has the tabs its owner drew for it.

**LIB_SCREENS: vector letters**
- **A new menu starts in vector letters.** They are lines drawn by our own script, so they need no font file and look the same on every computer.
- **Five ways to draw them:** Plain, Wide, Tall, Dotted and Broken. Bold (thicker lines), Italic (slanted), Underline and 3D (a wireframe with depth)
  work with every one of them.
- **Line** sets how thick the lines are, **Spacing** how far apart the letters stand. Colour, shadow and glow work as they did.
- **Fonts are still there.** A menu made with a font opens as it was. When a computer doesn't have the font, the menu is drawn in vector letters
  and the tool says so; until today another font took its place without asking.
- Capitals only: small letters show as capitals. A character nobody has drawn yet shows as a small box, and the tool names it.

**LIB_SCREENS: the tabs**
- **Game | Menu | Overlay**, and inside Menu **Font | Vector**. The layout is the owner's own sketch, made as a stack; the tool's controls were moved to
  match it, to the pixel.
- The open tab, Font or Vector, is what the menu uses. Each remembers its own settings while you look at the other.
- The list of games that can play under the menu now has the Game tab to itself. Overlay is a place kept for later.

**What it costs**

Measured in a real OXT-Beyond window over Antack: 30 frames a second with big dotted 3D letters and a glow on every item. A whole menu is built in about
2 thousandths of a second.

**For those who script**
- `Screens.VectorWord(text, size, style, line, spacing)` gives the points of a piece of text, plain sums with no engine needed. `Screens.BuildMenu` uses it.
- A menu file has four new lines: `letters`, `vector style`, `line width` and `letter spacing`. A file without them is a font menu, as before.

**Tests**
- New: every promised character has a shape, every style stays inside its box, old files load unchanged, a missing font falls back.
- The menu tests are brought up to date for the tabs. They pass in OXT-Beyond and in the older headless engine, and all 62 games still play under the menu.
- Not tried yet: LiveCode's own editor, and the Python window.

**Also in this push**
- **LIB_VectorMap:** the calendar of work sessions is refreshed. This evening's session joins it next time, once it is over.
- **LIB_DEV and LIB_SYSTEM:** notes for the next step, and the Priority Tube brought up to date.
- **Plans:** vector letters (built), and fonts that travel with a game (later).

**Next:** a Fade slider, the owner's idea: a veil between the game and the menu that dims the game as much as you like, so the words stand out.
