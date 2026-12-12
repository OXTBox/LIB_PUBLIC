# OXTBox: the tools behind the hand-played GIF gallery (11 Dec 2026)

Earlier tonight's post put our hand-played GIF gallery online. This one covers the tools that made it, plus two
experiments. All of it is now in LIB_GIF.

**hand_gallery.py (new): a gallery from your own recordings**
- `python/hand_gallery.py RUNNER_LOGS/<run>` turns a Sequential Runner log into a gallery: one GIF per recording,
  with pages by game style, a page of tools and a list of the biggest GIFs. It also writes a README.md, so GitHub
  shows the GIFs straight away. The runner's log is only read, never changed.
- `--trim` cuts the warm-up off the start: every frame before the first key press or click, less a quarter of a
  second. Nothing is compressed again. The new first frame is written fresh in its exact colours, and the rest of
  the GIF is copied byte for byte. Short cuts (under 0.4 s), and cuts that would leave less than 3 s, are skipped.
  Checked frame by frame on all 19 trimmed GIFs.
- A game with several takes shows them all (`<Game>_take02` ...).
- `tags/hand_names.txt` corrects a recording whose file name names the wrong game. The first entry: a "Sonnet
  Arcade" take that is really Sonnet Rain.

**gif_log.py: replay your own key presses**
- `game_play: replay` with `runs: RUNNER_LOGS/<run>` plays each game hidden in xRay with the key presses of your
  recording, instead of the automatic play. Held keys come out right: an arrow key logs a quick "down, up" every
  time it repeats, and a letter key logs only "downs". The replay works out how long each key was really held.
- A game you did not record, or played only with the mouse, falls back to the automatic play, and its card says so.
- When `runs:` is set, each card also shows the game's own state at the end (score, lives, progress), so two plays
  can be compared.
- Tried on every game: your keys did better than the automatic play in 16 games. It holds "go" for 15 s, so it
  still wins most racing games. Games with random targets drift away from the recorded play.
- New settings: `neon_gallery.txt` (every game in xRay with the glow at its standard look), `neon_replay.txt`
  (three games), `replay_gallery.txt` and `replay_control.txt` (every game, your keys and the automatic play).

**What we chose**
- The gallery that went online is the one made by hand. The xRay recordings have clear lines but show too little
  play, and the smaller copies looked poor. No opening wipes in the GIFs.

**Also in this push**
- LIB_SYSTEM: the day's status notes.
- LIB_DEV: the handoff for the next session.

**Next**
- A plan to join all our sessions into one game grid of passages (LIB_VectorMap, step 2).
