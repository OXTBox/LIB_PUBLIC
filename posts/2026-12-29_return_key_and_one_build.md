# Return did nothing, and one build for zip and installer (29 Dec 2026)

**The Vibecode3D Library told you to press Return, and nothing happened.** Its list has the keyboard from the start, and in xTalk a field that has it gets `returnInField`, not `returnKey`. We listened only for the second, so Return worked only after a click on a button. Now Return and Enter start the title you picked. For your own stacks: as soon as a window has a field that can have the keyboard, "press Return" needs `returnInField` and `enterInField` too.

Two more came up on the way:
- The arrow keys moved the line in the list, but not the title that would start.
- Control-C on the help text copied nothing.

**One build makes both.** The next zip opens the Library, like the installer, and one run makes the two from the same files. A new test compares them file by file. Comfy Games stays out of both for now.

**The guide for AIs** now says that the tools open through the AI port like the games, and how Audit saves its report without a person at the window. Both came from a test of a trial zip, driven by an AI through that port.

**Smaller GIFs at full size.** `small_gifs.py --nodither_64_12fps` makes a full-size copy of a GIF or a video without dithering, in 64 colours and about 12 pictures a second. In one try on a recorded duel, those settings took 53% off the file.

0.9.4 is not on the download page yet.

**Changed**
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the Library, the change lists, the guide for AIs; `make_itch.py` no longer makes the Vibecode3D zip.
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): `make_setup.py` makes both files, `test_zip.py` compares them.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): Audit's README, the Priority Tube.
- [LIB_GIF](https://github.com/OXTBox/LIB_GIF): `small_gifs.py`.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): two tickets, the last run of all tests.
