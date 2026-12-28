# An installer for plain Windows, and two old test scripts gone (28 Dec 2026)

Yesterday we wrote that a GitHub download could not become a working install without Linux on your PC. Now it can. **The installer itself is not out yet:** its source is here, and we are comparing its contents with our last download first.

## The installer: [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC)

- **One .exe for Windows 10 and 11.** The program, 67 titles, the sounds and the sound editor's sound maker, about 15 MB. It needs no Linux, Python or Git. We started every title from it, and it has been tried on a second PC with Windows 11.
- **It is careful with your files.** It installs only into an empty folder or one of its own. If you changed a game, an update keeps your copy beside the new one, and the uninstaller leaves it.
- **Vibecode3D asks first.** When a game comes from outside its library, it says so and lets you decide. A game can do whatever a program can.
- It is not signed, so Windows will warn about it.
- How it is made and tested: `install/windows/README.md`.

## Get everything, honestly: [LIB_BAT](https://github.com/OXTBox/LIB_BAT)

`get_everything.bat` names the projects that failed, where it used to say "Done" regardless. It also stops Git from changing the line ends of text files, which had hidden Meadow Marsh's spells. A folder you got earlier keeps the old line ends: get it again to change that.

## Two old scripts are gone: [LIB_GAMES](https://github.com/OXTBox/LIB_GAMES)

- **Demo and Simple Test 2** were the same early sea scene twice, and both stopped with an error at a key press.
- **Simple Test 1,** the spinning cube, stays as the base test: run it first after any change or port, and in tutorials.
- The guide in [Vibecode3D](https://github.com/OXTBox/Vibecode3D) and the lists in [LIB_DEV](https://github.com/OXTBox/LIB_DEV) and [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM) follow. Last full test run: 301 of 304 parts pass. Two of the others are known tickets, the third looked in a folder we had renamed and passes now.

Next, the installer moves into a repository of its own.
