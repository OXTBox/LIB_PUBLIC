# Installed from a GitHub download, 27 December 2026 (tg-13)

**All games install from a GitHub download now, but the program that plays them is not on GitHub yet.** For this test it was built on this PC from the
downloaded stack. Everything else came from GitHub. The script that does all steps in one go is still to be written.

`get_everything.bat` from GitHub, run on Windows without a login, into an empty folder; then `vibeinstall.py install --user Public` with `VIBE_PROJECTS` on that folder.
69 titles installed (54 at first; the 15 newer games joined the list the same evening). 32 were started as real programs with the way back to our own PC
switched off, the 15 new ones among them: all start, draw their first screen and close clean. The library window opens and lists the titles.

## Found
| | What a stranger meets | Now |
|---|---|---|
| 1 | **The program is not on GitHub**, only its stack; without it nothing starts, and the installer did not say so | it says so; for this test the program was built in OXT-Beyond from the downloaded stack. Open: a release with the program in it |
| 2 | The installer stopped halfway: LIB_GENERICA is not public | it is public again (27 Dec, evening); the installer also goes on when a project is missing |
| 3 | It stopped again at Photon Ball: a fresh download has only the main branches | takes main. Our own installs took an older copy of the game from that branch; the list says main now |
| 4 | Amazing Couple did not start: three parts were never packed | packed, plays |
| 5 | Photon Ball and Vector Toss played without their stamina rules | packed |
| 6 | `get_everything.bat` asks for LIB_GENERICA: a login window is expected (seen here: "could not read Username"; prompts were off). It says "Done" even when every download fails | LIB_GENERICA downloads without a login now. Open: the "Done" |
| 7 | Genetic Anomaly asks for LIB_GENERICA's word sets; it plays without them | packed |
| 8 | The sound editor's sound maker (xtsfx) has no built copy on GitHub | open |
| 9 | 15 games on GitHub are not in the installer's list (`catalog.tsv`) | all 15 are in, with what three of them need: LIB_RAYCAST (Corridor Lab), LIB_POWERBAR (Cone Probe 3D), LIB_EMITTERS (Meadow Marsh) |
| 11 | Meadow Marsh played without its spells: Git on Windows gives text files Windows line ends, our libraries read them raw, so every name ended in an invisible character. 45 other installed files had it too (menus, themes, key names, sounds) | the installer writes plain line ends. Open: anything run straight from the downloaded folder, without the installer (the Energy Editor, for one) still meets them; `get_everything.bat` could switch it off with `git clone -c core.autocrlf=false` |
| 10 | The installer runs in Linux (WSL) only | open: a stranger needs a Windows installer, or a zip |

## Good to know
- `verify` checks a game's data only when the program is there. "owner PC only" in its list means: found in the projects folder it was pointed at.
- Build the program with its stack visible; an invisible stack makes a program without a window. The builder never overwrites: a second build goes to `Vibecode3D Library1`.
- `V:\from_github\projects\LIB_PUBLIC` holds the changed installer and list and the built program: no longer what GitHub gives.
- A first picture proves little: Meadow Marsh looked right without its spells. A game that goes on without a library should say so somewhere.
- The installed scripts can still find our projects folder on this PC (their last way out). It was off for the test plays and is on again.
- Not tried: PLAY clicked in the library window, the Desktop shortcut, the pause screen, Controls, a second Windows account, the "not signed" warning of a file from a browser, the other 37 titles, sound.
- Seen once: in Vector Toss the STAMINA line runs over the words under it.
