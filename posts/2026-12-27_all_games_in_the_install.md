# All our games in the install, and what a GitHub download still lacks (27 Dec 2026)

We tried something we should have tried long ago: download everything from GitHub, as a stranger would, and install Vibecode3D from that alone.

**The first try failed.** The installer stopped twice, and one game did not start. It had only ever run beside our own projects, where every file is at hand.

## What works now: [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC)

- **The installer gets through a fresh download.** A missing project no longer stops it. When the program itself is missing, it says so.
- **Amazing Couple starts.** Its mazes were never packed. Photon Ball and Vector Toss have their stamina rules now, and Photon Ball is the current version.
- **Meadow Marsh has its spells.** Git on Windows changes the line ends of text files, so every spell's name ended in an invisible character and none was found. Menus, themes and key names had the same line ends. The installer cleans them now.
- **15 more titles are in the list, 69 in all:** Bank Shot Bounce, Cone Probe 3D, Corridor Lab, Eagle Dive, Firefly Jar, Lantern and Ladders, Meadow Marsh, Nine Ball, the Sonnet Arcade and its five games one by one, and the uDead Hiding Test.
- **[LIB_GENERICA](https://github.com/OXTBox/LIB_GENERICA) is public again,** so the download asks for no login.

We started 32 of the 69 from such an install, with every way back to our own files switched off. All of them start and close clean. The others have not been tried this way yet.

## What is still missing

- **The program that plays the games is not on GitHub yet,** only the stack it is built from. You can build it yourself in OXT-Beyond; `launcher/README.md` in LIB_PUBLIC says how.
- The installer runs in Linux on Windows (WSL) only.
- `get_everything.bat` says "Done" even when a download failed.
- Files used straight from the downloaded folder, without the installer, still have the changed line ends.
- The sound editor's sound maker has no built copy on GitHub.

The whole list is in `LIB_PUBLIC/install/GITHUB_INSTALL_RESULTS.md`.

Which of the 15 new ones do you want to play first?
