# Vibecode3D Library (the launcher)

The library app for an installed PC (`LIB_INSTALLER/LAYOUT.md`): Steam's library window for the
Vibecode3D install on V:, made in OXT-Beyond. Draft 1, Opus, 15 Nov 2026.

- `vibe_launcher.livecodescript` is the whole app: the stack script makes its window
  the first time it opens.
- `Vibecode3D_Launcher.livecode` is the stack saved with that script, which is what gets built.
- `build/Vibecode3D Library/Vibecode3D Library.exe` is the standalone (64-bit only: Windows 32-bit off in the
  standalone settings, so there is no `Windows x86-64` folder; owner, 23 Nov). `LIB_INSTALLER/vibeinstall.py`
  copies it to `Program Files (x86)\Vibecode3D\` beside `Vibecode3D.exe`.

## What it does

| Started | It shows |
|---|---|
| with no arguments | the library: every title in every library folder (`vibeapps\` beside the exe, then `libraryfolders.txt`), filtered by All, Games, Betas or Tools, with the game's header text and its app id, size and folder |
| `"Vibecode3D Library.exe" -game <folder>` (or just `<folder>`) | that game in its own window; closing the window ends the program |

- **Play** (or Return, Enter, or a double-click; the arrow keys choose in the list) starts a second copy of the program with the game's
  folder. That's one game per program, because the engine keeps its state in globals.
  Closing the library leaves games running.
- **Your own games** (Documents\Vibecode3D\Data\Games): the ones kept with "Save game as..." and whole ones, marked (yours).
  They play without the question a game from elsewhere gets.
- **AI port** (top right): LIB_MCP on 8771, off until the user turns it on; a game takes the next number. `FOR_AI.md` is what an AI reads.
- **Show Folder** opens the game's folder in Explorer.
- **Verify Files** checks every folder: game.txt, the script, the data folders, the manifest
  and the engine in Vibecode3D Common.

`game.txt` in each folder is the truth; the appmanifests only give the date and size.

## What it loads to play

It loads everything from `vibeapps\common\Vibecode3D Common\Engine\`, which the installer
fills from the projects:

- `vibe_engine_xt3d.livecodescript`
- `game_player.livecodescript`: the installed copy logs errors to `the uErrorFile` the launcher
  sets, `%LOCALAPPDATA%\Vibecode3D\logs\game_errors.txt`, instead of the owner's inbox
- `GameNotes.livecodescript`

It never uses a path to the owner's PC, but the games' own data lookups still do
(LAYOUT.md finding 1, the `Game.FindFile` fix). Skins aren't loaded.

## Build (OXT-Beyond)

First: the program is built from `Vibecode3D_Launcher.livecode`. After a change in `vibe_launcher.livecodescript`, put that script (without its first line)
into the stack and save it; `xtalk_py/tools/own_apps_check.py library` shows a difference when it was forgotten.

The stack's `cRevStandaloneSettings` are: name `Vibecode3D Library`, Windows only, inclusions
searched. Open the stack so that you see it (a hidden stack makes a program without a window). In the message box:
`revIDESetUnedited the long id of stack "Vibecode3D_Launcher"`, then
`revSaveAsStandalone "Vibecode3D_Launcher", <LIB_PUBLIC/launcher/build>, false, true`. If a program is there already,
the new one lands beside it as `Vibecode3D Library1`: move the old one away first. If it asks to save, answer "Don't Save". Then
`python3 -I ../LIB_INSTALLER/vibeinstall.py install` to put it on V:.

Test: `OXT-BEYOND/tests/t27_vibe_launcher.txt` runs headless on the V: install: the titles,
the filters, Verify, and Bounce Rally opened and drawn from the installed engine.
