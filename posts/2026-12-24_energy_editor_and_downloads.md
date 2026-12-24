# The Energy Editor learns three things, and downloads that need no GitHub (24 Dec 2026)

Everything here is in the projects now. The three downloads are built and tried, but **not on itch.io yet**.

**Energy Editor (LIB_EMITTERS)**
- **The arrow keys pick a power** in the list; Space fires it.
- **A console**: F4, or View > Console. Type `Power.` and press Tab for the calls, Return runs the line. Drag it by its bar. The calls, with their meaning, are in
  `powers/console_words.txt`. It needs LIB_ig3d beside LIB_EMITTERS.
- **An AI port**: Help > AI port lets an AI on your own computer use the editor. It is off until you turn it on, and it asks first, because a program that has the
  password can run any script. Help > Copy how to connect gives you the text for your AI. Our first try: "make a slow green lightning ball that bounces the grid", and it
  did. It needs LIB_MCP.
- **Fixed:** looking at a power changed it a little (its sliders wrote rounded numbers back). Field text is no longer cut off, the chosen power can be read,
  View > Grid works, and names keep to plain characters.

**Three downloads (LIB_PUBLIC, `itch/`)**
- **Vibecode3D**, the **raylib-xtalk games** and the **Energy Editor**: each a zip with one program to start, and every script inside to read and change. The builder, the
  launchers and the texts are here, with a check that starts every game or tool and asks how it is.
- **LIB_DEV, Vibecode3D:** the Game Browser is their front window: a Tools button, an AI port of its own, details that fill the right side, Enter starts a game.
  `livecode/FOR_AI.md` is the guide for an AI that connects.
- **LIB_GAMES:** Firefly Jar, a small game made entirely through that AI port.
- **LIB_DATA** now carries the data the games share; LIB_GAMES, LIB_ig3d and the raylib engine look there first. **LIB_COMFY:** Comfy Games runs inside the one program.
- **LIB_BIT:** the BitEditor's menus are readable there. **LIB_EDITOR:** a check for saved games. **raylib-xtalk:** its games window plays games you saved in the Game Player,
  with their shapes.

**Under the hood**
- **LIB_MCP:** `DevServer.Port()` gives the number it listens on. **LIB_PORTS:** 8771, 8772 and 8773 are taken by the two AI ports.
- **LIB_SYSTEM:** the state of things, the last test run (286 of 289 parts; two known faults, and one speed check that passes alone), the answers to our two raylib reports,
  and two tickets: slow program starts on our PC, and a program built without its Ask window (fixed in the downloads).
- **LIB_DEV:** our work list and hand-offs, and a small speed test for a slow Windows. New at the bottom of the list: a plan for an Energy Editor in 3D.
