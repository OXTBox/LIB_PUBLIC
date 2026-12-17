# OXTBox: Screen, Sound and Controls pages on the pause screen (16 Dec 2026)

The pause screen of every game in the Game Player now reads RESUME, SCREEN, SOUND, CONTROLS, EXIT. Each of the middle three
opens a page of its own over the menu, made from a plain text file (LIB_SCREENS s1-17 and s1-26), plus fixes from a first look.

**LIB_SCREENS: option pages (s1-17)**
- A menu item `do: screen options` / `do: sound options` / `do: controls` opens a page file from `Data/GUI/Screen_Options/`,
  `Sound_Options/`, `Keybind_Editor/`. The game's own (`<Game>_..._page.txt`) wins over ours (`default_...`), and the player's
  own copy in `Documents/Data/GUI/...` wins over both. A game may also bring a group page of its own (`_group.livecodescript`).
- A page wears the look of the menu that opened it, except the look lines it has itself. BACK, or Escape, goes back to the menu,
  lit where it was. A box behind each line grows to the widest line.
- A line `set: <setting>` shows its value: `Full screen   < OFF >`. Left / Right step it (stopping at the ends); Return steps it
  on and goes round past the top. A click on the `<` side (or the name) steps it down, on the `>` side up.
- Every step counts at once and is kept for the next run (LIB_CONFIG).
- Screen page: Full screen, Window size, Glow, Glow amount, Glow size, This game only, Hiding (the engine's cull mode), Antialias
  (the view's lines smoothed) and Effects (particles); the last two can be turned off for speed. Sound page: Music, Effects
  volumes in steps of 10. In the xRay bench Full screen and Window size are grey (they would resize the tool window).
- Lines a host answers itself: "Screens.Setting" pKey, pStep. The Menu Screen Maker shows the settings but changes nothing real.

**LIB_SCREENS + LIB_INPUT: the Controls page (s1-26)**
- A line for each key of the game, read from its LIB_INPUT actions file (`<script>.input.txt`); a two-way control has two lines:
  `Jump:   Space`.
- Return or a click on a line: "press a key (Escape: keep)"; the next key is that line's, saved at once. It takes the place of
  that line's keyboard and mouse inputs (LIB_INPUT's rule); the controller's stay.
- A key on two lines says so on both: `Jump:   G  (also Fire)`. "Reset to the game's keys" asks "Are you sure?" first.
- Menu files: `item control * each: control bind: controls`; the host answers "Screens.Bind" "controls:<name>", rawKey.
- LIB_INPUT: `Input.Lines()` (the lines a face shows), `Input.KeyRaw(code)`; a new key is listed before the controller's.

**Fixes**
- Hunter: Escape in the Game Player is the pause screen again (Hunter's own Escape check, older than the pause screen, stopped the
  game and the player read that as GAME OVER).
- The AI note box (` or F2) keeps its keys while the pause screen shows: Return saves the note instead of picking a menu line
  (Game Player and xRay bench).

**Installer (LIB_PUBLIC vibeinstall)**
- Vibecode3D Common now holds LIB_INPUT (its key names, presets and keys window, with LIB_GUI, LIB_THEME and LIB_DATA) and the
  three page files; each game's keys file is copied beside its script, so CONTROLS works in installed copies.

**Next on the tube**
- xRay (xt3d): near object / face removal (today a line is only cut at the near plane).
- A Vibecode3D Effects panel: LiveCode graphic effects per object and per class of object.

Tests: every LIB_SCREENS test passes in both engines, among them t110 (pages, clicks on `<` / `>`), t111 (the Screen page in
the real Game Player) and t112 (the Controls page in the real Game Player with LIB_INPUT).
Repos: LIB_SCREENS, LIB_INPUT, LIB_DEV, LIB_GAMES, LIB_PUBLIC, LIB_SYSTEM, raylib-xtalk bridge (master).
