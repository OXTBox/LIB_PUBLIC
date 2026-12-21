# OXTBox: overlays, the next steps (20 Dec 2026)

A short one after today's overlays post: plans only, no new code.

**Who gets a click**
- When a menu is on the screen, it gets a click first. Then the overlay, then the game under them.
- In time this will depend on what is under the mouse and on parts of the screen, for an overlay that works as a tool palette, a
  menu bar at the top, or an app's own panels. That is a job for LIB_GUI, our windows-as-text-files library, and is noted in its
  `NEXT.md`.

**On the list for overlays** (LIB_SCREENS)
- The click order above, in the Menu Screen Maker
- Sparkles and snow
- The game under the menu getting the live mouse position
- The game's ship aiming at the mouse and shooting the words clicked
- A game's own overlay file in the Game Player
- The console and a comment field taking the mouse while they are open

**Changed**
- LIB_SCREENS: the menu plan has these steps.
- LIB_GUI: the note on who gets a click.
- LIB_DEV: the Priority Tube has the six new steps, and the handoff has them too.
