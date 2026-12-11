# OXTBox: a glow setting for one game only, and cleaner recordings (10 Dec 2026)

The Glow panel (**... > Options > Glow...**) has a new first row: **THIS GAME ONLY**. Until now, changing the glow
changed it for every game. Now a player can give one game its own glow and leave the rest alone. It works in xRay
(our raylib engine) and in the Game Player (our pure xTalk engine).

**How it works for the player**
- **ON:** the game starts with a copy of the glow used for every game. From then on, changes stay with that game.
- **OFF:** the game's own glow is forgotten, and it follows the one for every game again.
- **DEFAULTS** depends on the row. With it ON, the game goes back to following every game's glow. With it OFF, the
  glow for every game goes back to standard.
- The panel is a little wider, so the new label fits.

**LIB_SCREENS (the panel)**
- The host names the game with `Screens.GlowGame "VectorToss"` just before it shows the panel or applies the saved
  glow. Both hosts now do: the xRay bench and the Game Player. A window that names no game gets no row.
- A game's own glow is saved as a LIB_CONFIG section of its own, `neon_<game>`, beside `neon`, the one for every
  game. Turning the row ON copies all five settings, even from the Game Player's shorter panel.
- The panel remembers which game it was opened for, so another game window opening meanwhile can't redirect its
  changes.

**LIB_CONFIG**
- New `Config.Clear section`: forgets a whole section and deletes its file.

**Vibecode3D (the xTalk engine)**
- Fixed: turning the glow off in one game kept it off in the next game of the same session (Issue 0055). A new
  `Neon.Reset` runs at every game start, so nothing carries over. The generated xRay engine has it too.

**xtalk_py (the Python engine)**
- `delete file` works now; it used to stop with an error (Issue 0056). In a real app window the file is deleted, as
  xTalk says. In hidden tests and recordings only the test folder's copy goes: a real file is never touched, and the
  run simply stops seeing it.

**LIB_GIF (the recorder)**
- Hidden recordings were reading the saved settings of whoever ran them, so a personal glow would have shown up in
  the GIFs. Games are now always recorded at the standard settings, and tool recordings ignore saved glow, volume
  and window size. Checked with extreme settings planted on purpose: the GIFs came out byte for byte the same, and
  with the protection taken out they did not.

**Tests**
- New `t89_glow_per_game` (LIB_SCREENS): 32 checks, passing on both headless engines. Its partner
  `t89_glow_per_game_xray.py` plays two games in the real xRay bench, hidden: 11 checks.
- `t86_config` gained six checks for `Config.Clear`; the Python engine's stack tests now number 209.
- Still passing: the glow, reveal, pause, options and volume tests, and the xRay example checks (383 of 383).
- With the glow off, three games still record byte for byte the same GIFs as the day before.

**Next**
- Recording every game again in xRay with the glow on, at the standard look.
