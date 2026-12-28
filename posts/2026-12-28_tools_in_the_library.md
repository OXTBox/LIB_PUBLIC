# The AI port and the tools are in the Library (28 Dec 2026)

This morning we listed what the trial installer lacked next to our zip. Most of that list is now in, in one program: the **Vibecode3D Library**. **There is still no installer to download**: the next one gets built fresh from GitHub and tried first.

**New in the Library** ([LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC))
- **The AI port**, top right: an AI on your computer can write a game, start it, look at it and read its errors. It is off until you turn it on, for programs on your own computer, and needs a password. While it is on, a program with that password can run any script with your rights, so turn it off when you are done. What an AI reads first: [FOR_AI.md](https://github.com/OXTBox/LIB_PUBLIC/blob/main/launcher/FOR_AI.md).
- **Your own games** are in the list: those kept with "Save game as...", and whole ones you or an AI wrote.
- **The tools** are in the list: Menu Screen Maker, BitEditor, Energy Editor, Face Studio, and Comfy Games with its 35 games. Filters: My games, Tools.
- With the port on, closing the window left the program running unseen. Now it ends.

**What the tools had to learn**
- An installed program should not write in its own folder. Menu Screen Maker ([LIB_SCREENS](https://github.com/OXTBox/LIB_SCREENS)), BitEditor ([LIB_BIT](https://github.com/OXTBox/LIB_BIT)) and Comfy Games ([LIB_COMFY](https://github.com/OXTBox/LIB_COMFY)) now save in your Documents when they are installed. We locked the program's folder and saved from all five tools: not one file in it changed.
- Amazing Couple ([LIB_GAMES](https://github.com/OXTBox/LIB_GAMES)) plays the mazes you change in an installed BitEditor.
- The game player finds the shared libraries for your own games too ([LIB_DEV](https://github.com/OXTBox/LIB_DEV)).

**A bug you may meet in the zip:** "Make a new one" in Comfy Games failed in programs built with OXT-Beyond. It is fixed in the source. The zip on itch.io, 0.9.1, is built the same way with the older script, so it probably fails there; we have not checked the zip itself. The story, useful to anyone who calls `shell()` with quotes: [ticket 0113](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0113_shell_quotes_differ_in_oxt.md).

**The installer** ([LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER)) packs all this, with the guide to writing a game and the map editing lessons E01 to E15 as text to read. Its install test now checks the tools as well. Left out: the zip's Games list, since the Library is one, and Vector Map and Vector Grid, which draw our own work history.

**Also:** the Library's port numbers are in [LIB_PORTS](https://github.com/OXTBox/LIB_PORTS); the test list and the ticket index are up to date in [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM); on the Priority Tube the installer's first four steps are done, and a review of the Comfy games waits at the bottom.

**Not tried yet:** "Open in ComfyUI" from an installed copy, and a real install in C:\Program Files with these changes.

What would you make first: a menu, a map, a face or a power?
