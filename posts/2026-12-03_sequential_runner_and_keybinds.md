# OXTBox: a runner for everything we made, F11 / F12 recording, and keys you can change (3 Dec 2026)

A day about seeing our own work. We have made a lot: about 70 games and tools in xTalk (the HyperCard family of
languages), and all 227 raylib examples. Today's work makes it easy to go through all of it, one after another,
and keep a short moving picture of the parts worth seeing.

**Morning: the tools log**
- **All 16 of our tools recorded:** LIB_GIF's recorder now plays our tools (editors, boards, pickers, the audio
  window, the library) from a written recipe: clicks, drags, right clicks, held keys and popup menus. It never
  touches the real files: anything a tool saves goes to a work copy, and the log lists it.
- **Shrinking and sizes:** `gif_log.py shrink` makes a smaller copy of a log, and every log's index now ends
  with a list of its biggest GIFs.

**The Sequential Runner**
A window that lists every game, tool and raylib example we have. You pick an order and press Start, and it opens
each one in turn, all in one program:
- **Escape** goes to the next one.
- **Quit** (or the window's close box) ends the whole run. Start then goes on from the next line, so a long list
  can be done in several sittings.
- The keys you press and the clicks you make in each item go into a small text log, with the time of each.

**F11 / F12: record only the good part**
Reaching something worth seeing can take a while, and a GIF of the whole wait is long and big. So now:
- **F11** starts a recording. Pressed again it pauses, and again it carries on.
- **F12** ends the recording, and the game keeps going. The next F11 starts recording 2, and so on, so one
  game can give several short GIFs.
- While a recording is on, the game's picture is saved about 10 times a second. At the end, ffmpeg turns the
  pictures into `NN_name_01.gif` in the background, beside a log of the keys pressed during it.

**Keys you can change**
The F11 / F12 keys are not written into the runner. They come from a plain text file through a new part of
**LIB_INPUT**: user keybinds.
- Every app ships its own default keys.
- A user can override any of them by editing `Documents/Data/Keybinds/<App>_keybinds.txt`: one line per action,
  the action and its key by name (F11, Escape, Ctrl+S ...).
- A key can be marked fixed (the runner's Escape is), and a clash is reported, not guessed at.
- The same key names also give the raylib key numbers, so the raylib side can read the same files later.
The runner is the first app to use it. The rest of our games and tools will follow, one at a time.

**The first real run**
The first try in OXT-Beyond, over about 70 games, gave 94 recordings, and every F11, F12 and pause was logged at
the right moment. It also turned up two faults, both fixed tonight:
- **No GIF was made at all.** A game sets the program's current folder to a network-style path (our projects live
  on the Linux side of a Windows PC). From there, Windows quietly refused to start ffmpeg. The runner now steps
  into a plain Windows folder just for the moment it starts ffmpeg, then steps back.
- **Three GIFs came out short.** The engine saves a picture with few colours in a smaller colour-table PNG and
  the rest in full colour, and ffmpeg was keeping only one kind. One switch (`-reinit_filter 0`) fixed it.
All 94 recordings were then turned into GIFs with the fixed settings, and every frame count matches. These GIFs
stay local: only hand-picked ones go online.

**Tests**
Two LIB_INPUT test faults were found and fixed on the way: profiles came out in the disk's own order, and a
walking check depended on luck (it stepped the game faster than real time). Everything passes on both of our
engines: LIB_INPUT 114 of 114, user keybinds 54 of 54, the Sequential Runner 74 of 74.

**Not done yet**
- **raylib examples** read their own keys in their own window, so F11 / F12 don't reach them yet. That needs the
  bridge side.
- **Some tool stacks** didn't show their window when the runner opened them.
- The runner making its own GIFs during a real run is the next thing to see.

**Thanks**
- To Seth Morrow for OXT-Beyond.
- To the ffmpeg developers.
