# Itch_Program: the program in the itch.io downloads

One small program, the same in all three zips, under each download's name. It opens the one script of ours beside it and nothing else:
no file dropped on it, no path on the command line, whatever the program is called. What it takes is at the top of `program_script.livecodescript`.

The scripts in the folder are plain text, made to be changed. So a folder somebody else has changed is somebody else's program, as with any download.

| File | What |
|---|---|
| `program_script.livecodescript` | its script |
| `Itch_Program.livecode` | the stack it is built from: holds the same script, change both |
| `build/Itch_Program.exe` | the built program (not in git) |

**Build** (OXT-Beyond 0.2.7, Message Box, a new empty folder): `revSaveAsStandalone "Itch_Program", "<folder>", false, true`; answer "Don't Save" if it asks.
Copy the .exe to `build/`. Then `make_itch.py` puts it into the zips.

**Test:** `LIB_PUBLIC/tests/t_itch_program.txt` (hidden, both engines), then on Windows `sweep.py`, `tests/attack_windows.py`, `tests/close_windows.py`.
