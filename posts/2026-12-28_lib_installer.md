# LIB_INSTALLER: the installer has a project of its own (28 Dec 2026)

[LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER) now holds everything that makes the Vibecode3D installer for Windows: its source, its tests, the list of titles, the notes on where files go on a PC, and the made-up people who try to break an install. It was a folder in [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC), where the older history stays.

**There is still no installer to download.** A trial version works on a second PC with Windows 11. Then we compared it with our zip on itch.io, and the trial holds less:

- **The AI port is missing.** That is the part that lets an AI on your computer write a game, start it and read its errors. It is off until you turn it on.
- **The tools are missing:** BitEditor, Energy Editor, Face Studio, Menu Screen Maker and Comfy Games.
- **The guide** to writing your own game is missing too.
- The other way round, the trial has the sound maker and Genetic Anomaly, which the zip has not.

The whole table and the steps are in [PLAN.md](https://github.com/OXTBox/LIB_INSTALLER/blob/main/PLAN.md). Until then, [the zip](https://xaction.itch.io/vibecode3dgames) and [the browser version](https://xaction.itch.io/vibecode3d-arcade) are the ones to play.

**Also changed, so that everything points to the new place:**
- `get_everything` fetches it too ([LIB_BAT](https://github.com/OXTBox/LIB_BAT), [LIB_ARRAY](https://github.com/OXTBox/LIB_ARRAY)).
- Links and lists in LIB_BIT, LIB_COMFY, LIB_EDITOR, LIB_ig3d, LIB_SYSTEM and LIB_USERS.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): the installer's steps are on the Priority Tube and the Project Map.

Is there something you would miss in an installer? Tell us here.
