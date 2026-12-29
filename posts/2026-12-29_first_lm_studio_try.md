# A 4B model makes a sphere: the first real try in LM Studio (29 Dec 2026)

Vibecode3D 0.9.4 went onto a second PC, a laptop with Windows 11, with LM Studio and Qwen3 4B 2507. "Copy for LM Studio" worked in LM Studio's own window: the model opened Simple Test1, was told that a shipped game is not changed, made a copy and changed that. "Change the cube to a sphere" then took five rounds.

**What went wrong, and nothing said so.** All of it compiled:
- a sphere with 160 rings and 160 sides: over 25,000 faces, and the game stood still
- a sphere with no rings and sides given: a diamond
- a sphere with no numbers at all: tiny
- a new name for the shape, while the game still used the old one: nothing to see

**Now the tools say so.** A shape with wrong numbers is refused, with the right form in the answer. A shape that would not be seen is named. After opening a game, the tools remind the model that it has not seen it and should ask. The check finds nothing to refuse in 132 game scripts of ours. The same request, with another 4B model on another PC, gave a round ball at once, but twice the cube's size. Qwen has not tried the new tools yet.

**The AI port is off after an update or a new install.** The setting lives in Documents and outlives an uninstall, so a fresh install opened with the port on. Now each install starts with it off.

There is still no installer to download.

**Changed**
- [LIB_MCP](https://github.com/OXTBox/LIB_MCP): the checks in `vibecode3d_mcp.py`, with tests.
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the Library, the change list.
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): START_HERE.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): one phrase of Audit's Python Path; the Priority Tube follows.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): the last run of all tests.
