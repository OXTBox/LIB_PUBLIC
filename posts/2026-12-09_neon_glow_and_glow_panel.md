# OXTBox: a neon glow that sweeps in at each level change, and a Glow panel in the ... menu (9 Dec 2026)

In xRay (our xt3d raylib engine), games now get a soft neon glow, like a vector screen. When a new level draws in
on the loading screen's reveal, the glow sweeps across the screen from the player. Then it stays on. A new
**... > Options > Glow...** panel lets each player turn it up, turn it down or switch it off, in every game.
The Game Player (our pure xTalk engine, with no shaders) gets a simple version of both.

**The glow (xRay)**
- **One extra step, at the very end.** The bench draws each frame at twice the size, then shrinks it to the window.
  The glow pass is added at that shrink step, after the game has drawn everything. Three small shaders in
  LIB_SHADERS do the work:
  - `neon_bright.fs` takes the lit lines, with the game's background colour taken away.
  - `blur.fs` blurs them across, then down.
  - `neon_reveal.fs` adds the blur back onto the picture, wherever the wipe has reached.
- **Five wipes:** radial (the default, out from the player's place on the screen), clock (from 12 o'clock,
  clockwise), diamonds, noise and bars. If a game doesn't name its player, or it's first person, the radial wipe
  starts from the middle.
- **The loading screen drives it.** LIB_LOADING_SCREEN's reveal now calls `Neon.Reveal progress, wipe, playerKey` on
  the game's card every frame: 0 at the start, 1 at the end. A game can pick its wipe with
  `Loading.Wipe "clock"`, or keep its own look with `Neon.Glow false`.
- **Cost:** about 1 to 2 ms a frame in the Python engine.
- **Glow off is the old picture, exactly.** With the glow off, three games recorded byte-for-byte the same GIFs as
  the code from before the glow existed. Tests and GIF logs can pin it off with `gNeonOff` (`neon: off` in
  gif_log settings, the default).
- **Shader files on a WSL path** are copied to the temp folder before raylib loads them, as the raylib examples
  already do. If the shaders don't load, a line in the bench's log says so (Issue 0054).

**The Game Player (XT)**
- There are no shaders here, so a simple stand-in does the job. The glow switches off as the reveal starts, then
  comes back in 4 steps to full strength. Styling every graphic again is slow, so it only happens 4 times a
  reveal.

**Why thin lines glowed less**

After the first try, the comment was that the glow is subtle (and that's fine). Text glowed well, and so did the
point where DodgeTunnel's pyramid lines meet, but the thin tunnel lines barely did. Measured:
- A 1-pixel line loses half its light when the 2x picture is shrunk, and the blur spreads the rest thin. Its halo
  comes out about **28 times fainter** than where several lines meet.
- Pure blue looks about a fifth as bright as green to the eye, so blue lines glow fainter still.

**The Glow panel (... > Options > Glow...)**
- **Where it is:** the line is in both ... menus, the xRay bench's and the Game Player's. It opens a small panel
  in the bottom left of the game view (LIB_SCREENS), so the middle of the game stays in view and every change
  shows at once. Each row has < and > buttons:

  | Row | Choices |
  |---|---|
  | GLOW | on / off |
  | AMOUNT | 25% to 400% |
  | SIZE | 1 to 6 (how far the halo spreads) |
  | THIN LINES | as drawn / brighter |
  | WIPE | the game's own, or one of the five |

  Below the rows: TRY (plays a reveal now), DEFAULTS and CLOSE.
- **THIN LINES: brighter.** `neon_bright.fs` takes the brightest of the 4 big pixels under each window pixel,
  instead of their average. A 1-pixel line keeps all its light, so it glows like text does. Set to "as drawn",
  the picture is exactly as before.
- **The player's choice beats the game's.** If GLOW is off, it stays off, whatever a game or a level change asks
  for.
- **In the Game Player** only GLOW, AMOUNT and SIZE show. They work through the engine's new
  `Neon.User on, amount, size`. A game's own look is only changed if the player has set the glow at least once.
- **Saved for every game** in LIB_CONFIG (Documents/My Games/Vibecode3D/Config, section `neon`).
- The shader example `LIB_SHADERS/examples/neon_reveal_example.livecodescript` shows all of it. Keys 1-5 pick the
  wipe, Left/Right or dragging the bar sets progress, Space plays a reveal, G turns the glow on and off, and the
  new L key switches thin lines.

**Also in this push**
- The Python engine's fast twin of the bench's frame drawing now shrinks through the bench's own `xbShrink`, so
  both engines share one source. Its signature check is updated.
- gif_log gained a `neon: on | off` setting, and its labels say "+ xt3d neon shader" when it's on.
- Issue 0051 (menu contrast) notes: the bench's ... menu follows the trigger rule. A menu's dropdown is always the
  system's own white list, so black text is always right.
- Issue 0054: two traps found while building. In xTalk, `empty = 0` is true, which skipped the stand-in's first
  step. And shader files on a WSL path may not load in raylib on Windows.

**Tests**
- New `t84_neon_reveal` (OXT-Beyond tests): the reveal's calls, the wipes, the stand-in's steps and `Neon.Glow`.
  17 checks, passing on both headless engines.
- New `t88_glow_panel` (LIB_SCREENS): the menu line, the panel, each row's steps, DEFAULTS, CLOSE, saving, the
  Game Player's rows, and the player's Off beating a reveal. 25 checks, passing on both headless engines. It never
  touches the user's own settings.
- These all still pass: the loading screen and reveal tests (114 of 114), the pause, options and volume tests, the
  Python engine's checks (6003 of 6003) and the xRay example checks (383 of 383).

**Not done yet**
- A glow setting per game, and recording the galleries again with the glow on (next on the list).
- Installed copies need `LIB_SHADERS/shaders` packed beside the bench, or the glow is quietly off there.
- In one game (Lantern Ladders) the bench couldn't place the player on screen, so the wipe starts from the middle.
  Not looked into yet.
