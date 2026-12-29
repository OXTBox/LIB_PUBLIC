# The installer without Comfy Games (29 Dec 2026)

The coming installer, Vibecode3D Setup 0.9.3, was tried on a second PC, a laptop with Windows 11. The games play, changing a game's effects works, and the other tools work too. One thing did not: in Comfy Games, "Make a new one" failed for Photon.

**Why.** Seven of its ten kinds of game are put together from parts, and those work (four new Rocks games were made on the laptop). Squad, Toss and Photon are remixes: they start from the text of Squad Buggy, Vector Toss or Photon Ball, and look for it in the `LIB_GAMES` folder. An installed Vibecode3D keeps its games somewhere else, so the file was not found. We had not tried every kind from an installed copy ([ticket 0116](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0116_make_a_new_one_fails_on_the_laptop.md), still open).

**What we did.** Comfy Games is out of this installer. It gets one of its own later, with that fault fixed. Setup 0.9.4 has the same 66 titles and four tools: Menu Screen Maker, BitEditor, Energy Editor and Face Studio. Comfy Pong 1 stays, as it is a finished game. Installing over 0.9.3 takes Comfy Games away; games made with it stay in Documents. There is still no installer to download.

**Changed**
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): Comfy Games is not packed; the installer's test checks for that; the plan and START_HERE say so.
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the change list of Setup 0.9.4; 0.9.3 is marked as a trial.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): ticket 0116, and the last run of all tests.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): the Priority Tube follows.
