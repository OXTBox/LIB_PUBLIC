# OXTBox: our games now play under the menu you are designing (13 Dec 2026, evening)

This afternoon's post introduced the Menu Screen Maker. Tonight it got the owner's next idea: load a real game into the picture,
and see your menu over it while it moves.

**LIB_SCREENS: a game under the menu**
- **File > Load...** now has three choices: **Game**, **Menu** (the Load of before) and **Overlay** (later, see below).
- **Game** opens a list of our 62 Vibecode3D games. Click one, or go through them with the arrow keys; each starts in the picture at its real
  size, under the menu. Everything else keeps working: type in the list, change the font, switch the glow on.
- **The games play themselves.** For the GIF gallery the owner's own play was recorded, key by key. Those recordings now steer the games; a
  game without one gets a simple automatic play. A replay isn't exact, because most games roll the dice differently each time. The recordings
  stay on our own computer, so in a fresh download every game gets the automatic play.
- **Escape** freezes the game under the menu, as a pause screen would, and starts it again. **(no game)** takes it away.
- **The frame rate is shown above the picture**, so anyone can test what a menu costs on their own computer.

**What the glow costs: nothing you'd notice**

Measured in a real OXT-Beyond window, in frames a second, with shadow and glow on all six items:

| Game | Effects off | Effects on |
|---|---|---|
| Dot Maze Lean | 30 | 30 |
| Squad Buggy | 28 | 30 |
| Dead Days | 13 | 13 |

**How it works, for the curious**
- The game runs in a hidden window, on the same engine and from the same script as always. Its lines are drawn into the tool's picture, below the menu.
- A script can't press keys. So in the copy that plays, the one question every game asks, "which keys are down?", is answered from the
  recording. The real keyboard stays with the menu.
- No game file was changed for this.

**Not there yet**
- There is no sound under the menu.
- Cone Probe 3D, Corridor Lab, Lantern Ladders and Thrmnlra draw part of their screen in another way, and that part doesn't show.
- **Overlays:** a layer that can work with the menu, the mouse and the developer console. The menu entry is there; the rest is planned for later.

**Also in this push**
- Another menu made with the tool, a main menu for Antack: `Data/Default/MyGame/Screens/Antack_Main_Menu.txt`.
- The colour chooser has been tried by hand and works.
- **LIB_VectorMap:** today's first working session is saved on the calendar.
- **LIB_DEV:** notes for the next step, and overlays on the Priority Tube.

**Tests**
- A new test plays all 62 games under the menu for about a second each, in OXT-Beyond and in the older headless engine. All of them start and play.
- The menu tests from this afternoon still pass.

**Next:** saying what each menu item does, with ready-made actions, and items that turn grey when they can't be used.
