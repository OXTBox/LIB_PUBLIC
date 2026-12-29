# For an AI working in an installed Vibecode3D

The user turned the AI port on in the Vibecode3D Library. You can make games here, start them, see them and read their errors.

**Connect.** `http://127.0.0.1:PORT` (8771 unless the user changed it). Every request needs the header `X-Token:` with line 1 of
`C:\LIB_MCP\devtoken_PORT.txt`. A game started while the port is on listens on PORT + 1, with its own token file. Bodies are UTF-8 text.

- **From WSL, use `curl.exe`, not `curl`.** WSL's `127.0.0.1` is usually not Windows' own, so plain `curl` is refused. The token is at `/mnt/c/LIB_MCP/`.
- **A game that was already open when the port was turned on cannot be reached:** PORT + 1 refuses, even if an old token file for it is there.
  Ask the user to close it and start it again from the Library, or start it yourself with `VL.PlayNamed` (below).

| Request | What it does |
|---|---|
| `GET /ping` | is it there |
| `POST /run` | runs xTalk statements in the Library (or in the game, on PORT + 1); what they `put` comes back |
| `POST /eval` | the value of one expression |
| `POST /compile` | a whole script: "COMPILES OK", or the errors with their lines |
| `GET /snap?file=C:/some/folder/look.png` | a picture of the window, written to that file |

**You need to be able to run commands, or to have tools.** In a plain chat you cannot use any of this: say so and stop.
If your program speaks MCP (LM Studio does): `LIB_MCP/python/lib_mcp/vibecode3d_mcp.py` (Python 3) turns both ports into tools: list, open, close, read, copy, change and write
games, errors, a picture. The Library's "Copy for LM Studio" gives its entry; `--setup` prints it.

**Where things are.** "Common" is the folder two above this file's own (`...\vibeapps\common\Vibecode3D Common`).
- Games that came with Vibecode3D: beside Common, a folder each. Read them, do not change them: an update or Verify Files expects them as they are,
  and Windows may not let you write there.
- **New games go in the user's own folder:** `/eval` with `VL.MineFolder()` says where (`Documents\Vibecode3D\Data\Games`).

**Make a game**
1. Read `Common/Vibecode3D/LiveCode_Claude_Kit/kit/docs/game-cards.md` (how a game is written) and a short game, such as
   `Bounce Rally/Vibecode3D_Play_BounceRally.livecodescript`. Paths in the kit that start with `~/projects` are its makers' own: look in Common instead.
2. Make the folder `<Name>` in the user's own games folder, with letters, digits, `-` and `_` only. In it:
   - `Vibecode3D_Play_<Name>.livecodescript`: the game. Lines starting with `##` at the top become the text the Library shows: a line with `CONTROLS`,
     a line with `RULES`. Send it to `/compile` first.
   - `game.txt`, with a tab between the words of each line: `name<tab>My Game` and `script<tab>Vibecode3D_Play_<Name>.livecodescript`
3. On PORT, `/eval` with `VL.PlayNamed("<Name>")`: the Library reads its folders again and starts the game. `VL.Titles()` gives the list.
4. On PORT + 1, `/snap` shows it.
   To ask the game itself something: `/eval?in=server` with `value("Prefix.State()", card 1 of stack "Play <Name>")`. Give your game a
   `<Prefix>.State` function, and a `<Prefix>.TestKeys` handler that stands in for the keysDown, and you can play it from here.
   `Soft Landing/Vibecode3D_Play_SoftLanding.livecodescript` shows both.
5. Changed it? Close the game (`/run` with `quit`) and start it again. One game at a time has the port.

**The tools open the same way:** `VL.PlayNamed("Audit")`, and so on with BitEditor, Energy Editor, Face Studio, Menu Screen Maker. A tool listens on PORT + 1 too, but
its stack has a name of its own, not `Play <Name>`: ask `/eval?in=server` for `the openStacks`. `/run?in=server` works as `/eval?in=server` does. Do not press a button
that opens a file window (Collect in Audit does): it waits for a person. Audit's `README.md` in Common says how to save its report without one.

**Errors** are in two files: `%LOCALAPPDATA%\Vibecode3D\logs\game_errors.txt` has those that stop a game (it then shows STOPPED in its window);
`C:\LIB_MCP\livecode_errors.txt` has the others. On PORT + 1, `/eval?in=server` with `the uLastError of stack "Play <Name>"` gives the last one.

**Manners.** Write only in the user's own games folder unless the user asks. Copy a game before you change it. Ask before you delete anything.
