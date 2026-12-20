# OXTBox: one letter table for games and menus, and fonts in and out of the BitEditor (20 Dec 2026)

New project: **[LIB_FONT](https://github.com/OXTBox/LIB_FONT)**, our ways of making letters and fonts in one catalogue: where each one lives, what goes in, what
comes out, and whether it works today.

**One letter table**
- The glowing line letters of the games, the menus and the Sequencer used to be kept separately in each program. Now there is one text file, 61 signs:
  `LIB_FONT/Data/Scripts/GUI/Text/letters.txt`. Each program has a built-in copy for when the file is missing.
- The menu styles Plain, Wide, Tall, Dotted and Broken are small scripts beside it.
- **Your own letters and styles** go in `Documents/Vibecode3D/Data/Scripts/GUI/Text`. Yours are used first, and a new style folder appears in the Menu
  Screen Maker's list after a restart.
- Game text now shows 15 signs it used to leave blank, such as ( ) [ ] = _ % #. `?` and `,` have the same shape as in the menus. Every other letter is as it was.

**The BitEditor and BitFontMaker2**
- **File > Export Font As JSON...** writes the font file of the free BitFontMaker2 web page, which can make a `.ttf` of it.
- A font keeps its own credit line and settings when it goes in and out.
- Two Python scripts in `LIB_FONT/bitfontmaker2`: a folder of pictures to such a file, and a file to pictures. They read and wrote letters mirrored; that is mended.
- A BitFontMaker2 font can be used from its JSON file, with no `.ttf` to install. Other people's fonts have their own terms: read them first.

**Also changed**
- The engine has `VectorText.Table()`, the signs for any script to draw with, and the xRay engine file was made again.
- The installer takes the letter file along. `LIB_FONT/tools/sync_letters.py` renews the built-in copies.
- The catalogue keeps the method for saving a see-through PNG from a stack, from an old iGame3D tool.
- The project's status, map, handoffs and Priority Tube are up to date.

**Good to know**
- The styles work in menus, not yet in the games' own text.
- The export was checked by script against the three fonts' original files. Pasting it into the web page was not tried.
- Nothing of ours makes a `.ttf` by itself yet.

**Tests**
- Every letter was compared point by point before and after, in both headless engines.
- 136 older test files give the same results before and after, apart from three that depend on timing. 22 fail, and failed before this work.
- Three games ran in the Python window.

**Next**
- Ready-made menu screens: game over, levels, characters, load and save, high scores.
