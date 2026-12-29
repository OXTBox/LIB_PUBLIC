# The AI port: a first session from a fresh start (29 Dec 2026)

A Claude session that knew nothing about the project got the connection note from an installed Vibecode3D 0.9.4 and its guide, and was asked to change a game. It copied Simple Test1, turned the cube into a sphere, checked the script, started the game and looked at a picture of it. It compiled and ran the first time. Three small things came out of it.

**Two notes for AIs** are now in both guides:
- From WSL, use `curl.exe`: WSL's own `127.0.0.1` is usually not Windows' own, so plain `curl` is refused.
- A game that was open before the port was turned on cannot be reached. Close it and start it again from the Library.

**A file left behind.** Each port has a password file that is only good while the port is open. A game's file stayed after the game was closed, and it looked as if something still listened there. Now it goes when the game's window closes. After a crash it can still stay: a password file alone does not mean a game is running.

**Tried** in the installed program on one PC with Windows 10: games closed by their window and by Quit, and a game without a port. There is still no installer to download.

**Changed**
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): the game window closes its AI port and takes the password file along, with a test; the notes in `livecode/FOR_AI.md`; the Priority Tube follows.
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the notes in `launcher/FOR_AI.md`.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): the last run of all tests; one slow test gets 10 minutes instead of 5 ([ticket 0117](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0117_own_apps_test_is_slow.md)).
