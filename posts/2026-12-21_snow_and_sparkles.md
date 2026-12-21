# OXTBox: snow and sparkles over a game (21 Dec 2026)

**Snow and sparkles for menus and overlays** (LIB_SCREENS)
- A menu screen can have snow falling and sparkles twinkling, over the game and under the words. In the Menu Screen Maker: the new
  **Effects** button, with Snow, Sparkles, A few / Some / Many, their colours, and "Sparkles on the words only".
- They are two lines in the menu's own text file, so an overlay brings its own weather:
  `snow  235,245,255  amount 60  size 4` and `sparkles  255,240,160  amount 24  size 9  on words`.
- One console line switches them while a game plays: `Screens.Effect "snow"`, or `Screens.Effect "snow", 200` for a storm. An overlay's
  menu items can run that line too. Try `tests/fixtures/Overlay_snow.txt`.
- A click on a snowflake goes to whatever lies under it.

**How it is drawn, and what we learned**
- All the snow is one line graphic: a point for each flake, and the flake is the graphic's `markerPoints`, the same trick as Dot Maze's dots.
  Against separate lines for every flake, our script does 2.5 times less work for each drawing (measured without a window: 0.3 ms instead of
  0.8 with 60 flakes and 30 sparkles). Painting costs about the same either way.
- Where markers are not drawn yet (the Python window, menus painted by xRay) it is drawn with lines. We looked at it in the Python window; nobody has
  looked at it in xRay yet.
- The first version made the menu slow to follow the mouse over a busy game. The snow had a clock of its own, and each of its steps repainted
  the picture once more. Now it moves inside the game's own repaint.

**The menu follows the mouse better** (LIB_SCREENS, the Menu Screen Maker)
- Over a playing game, the lit line is now also checked at every step of the game, so a busy game should not keep it waiting. A mouse
  at rest leaves the arrow keys alone.

**Smaller things**
- LIB_SCREENS: a new test for all this, 56 checks.
- LIB_DEV, LIB_SYSTEM: the handoff and status notes, and the finished item is off the Priority Tube, our to-do list.

Next: a ship that aims at the mouse and shoots the words you click.
