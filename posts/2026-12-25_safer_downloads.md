# Simpler first steps, and downloads that open only their own program (25 Dec 2026)

**First steps (LIB_GAMES, LIB_DEV, LIB_ARRAY, LIB_EDITOR, LIB_CITY, LIB_VectorMap)**
- The first page of each project is shorter: double-click `LIB_SCREENS/games/GameList.exe` and pick a game in the list. No file has to be renamed any more.
- There is a fifth project to download, **LIB_GIF**: the game list takes its names from there. We tried the steps from a fresh copy.

**The itch.io downloads (LIB_PUBLIC, `itch/`)**
- **A program of their own.** It opens the one script of ours beside it, whatever the program is called. A file dropped on it is refused, and so is a path.
  The old one opened any stack it was given. We planted a script and tried to make the new one run it, more than thirty ways: it never did.
- **Four downloads now:** Vibecode3D 0.9.1, raylib-xtalk games 0.2.2, the Energy Editor 0.9.1, and new, **raylib-xtalk examples 0.2.2**: raylib's 227 examples in xTalk, with a
  program to start them. It brings raylib in its own folder, so no xTalk IDE is needed. The zips go to itch.io next; the pages are not open to everyone yet.
- The scripts are still plain text, made to be changed. So a download somebody else has changed is somebody else's program: get it from our page.
- **Every download has a number, a list of changes inside, and a line in a registry**: `Changes/` in LIB_PUBLIC.
- All 64 games and 5 tools of the two big downloads were started once more, with no script errors.

**Under the hood**
- **LIB_DEV:** the Game Browser starts games by name, not by file; the Game Player waits until its window is closed before it quits (it could crash there). Our work list, with a
  new idea on it: **xVectorFilm**, a film editor for vector graphics, with shots and procedures in layers.
- **LIB_COMFY:** Comfy Games hands over a game's name, not its file.
- **LIB_SYSTEM:** the state of things, two tickets about programs built in OXT-Beyond (messages nobody sees, a crash on closing), and the last test run: 298 of 300, the two others are known faults.
- **LIB_GAMES:** small tidying in the credits of Bank Shot Bounce.
