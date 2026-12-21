# OXTBox: who gets the mouse, faster dots, and a robot that plays uDead (21 Dec 2026)

**Dot Maze is faster** (LIB_GAMES)
- The 120 dots were 120 little boxes. Now they are one line graphic with a point where each dot is, and the graphic's own marker
  (`markerDrawn`, `markerPoints`) is the dot. One drawing took 48 ms and takes 27 now, and you can see it.
- Give the dots another shape while you play: Entities... > Maze.Dots > Object > Shape.
- Any game can do this. It asks `Engine.Has("markers")` first; where markers are not drawn yet (xRay, the Python window) Dot Maze draws small
  squares instead.

**Fixed: too many points** (LIB_DEV, ISSUES 0069)
- One line graphic takes at most 65,535 points. A detailed shape on every dot was more, and the game stopped with an error. The Game
  Player now splits such a colour over several graphics, in every game.

**Who gets the mouse** (LIB_SCREENS, the Menu Screen Maker)
- A click goes to the menu item under the mouse, else to the overlay's item, else to the game. Only one of them gets it.
- The game playing under your menu now follows the live mouse. Try Probe vs Cone: it aims while you design. Hunter and uDead hold
  the pointer in the middle to look round, so they don't.
- An open console or comment field keeps the mouse from the game. In the Game Player, a click that leaves the console's line no longer
  counts as a click in the game.
- The Maker's sample character list now says that character names are managed by the game's script.

**uDead plays itself** (LIB_GAMES, LIB_DEV, LIB_SCREENS, LIB_PUBLIC)
- Escape in uDead, then ROBOT RUN: a robot plays the 30 maps of 2009 in order, LivingInn to ArcadeTwoHard.
- What it reached fills the game's own LEVELS, CHARACTERS and HIGH SCORES lists: the first real game behind our self-filling menus.
- uDead has a pause screen of its own, and installs ship it.
- The Game Player asks a game for its levels first and only counts Level 1, 2, 3 when it has none to give.
- The F4 console reaches the game's own commands: `uDead.Run` starts the robot, `uDead.Run "stop"` stops it.

**Smaller things**
- Prompt and Glaze Maze: Prompt is light blue and Glaze pink, as in their other games.
- PROMPT_GLAZE: a note on our cast of characters, for later.
- LIB_EDITOR: the Entity Editor says why the Shape tab is locked for things drawn as markers.
- LIB_ig3d: `"markers"` is in the engine contract.
- LIB_SYSTEM: the Priority Tube, our to-do list, is cleaned before every push. A new idea at its bottom: a review and a plan for one console on every
  screen of a game or app.

Next: sparkles and snow for overlays.
