# BitFontMaker2 fonts as shapes: SVG and outlines

1 January 2027

BitFontMaker2, the free font page by Pentacom, saves a font as a small text file of squares. Until now our tools could turn that file into pictures. Now they can turn it into shapes as well.

**What changed**
- **LIB_FONT:** a new script, `bitfontmaker2/bitfontmaker2_vector.py`. It writes all letters on one SVG sheet, one SVG for each letter, or the closed outlines as JSON for a program that draws lines. It can also print letters as bitmaps in the terminal. It needs nothing but Python.
- The guide in `bitfontmaker2/README.md` and the font catalogue list it.

**Tested:** 305 bitmaps, 300 of them random: the outlines enclose exactly the squares that are filled, holes included. A 26-letter font was converted and looked at.

**Good to know:** the outlines follow the squares, without curves. Before you use somebody's font, read what its maker allows; the script keeps the credit line from the file.
