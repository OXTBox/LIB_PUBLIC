# OXTBox: F11 / F12 recording now works in raylib example windows too (8 Dec 2026)

On 3 Dec the Sequential Runner learned to record a game: F11 starts a GIF, F12 ends it. That only worked for
our own xTalk engine's windows. The raylib examples draw in their own window and read their own keys, so the keys
never reached the runner. Today they do. All 227 raylib examples in xTalk can now be recorded the same way.

![core_3d_camera_free, recorded with F11 / F12 in the Sequential Runner, shrunk to half size](../screens/raylib_core_3d_camera_free_12082026.gif)

*`core / core_3d_camera_free`, driven by hand in its raylib window and recorded with F11 / F12. The picture is
shrunk to half size, 100 frames.*

**How it works**
- **The bridge makes the GIF.** Our raylib bridge (raylib-xtalk) has had its own GIF maker since round 12:
  `xt3d_GifBegin`, `xt3d_GifFrame`, `xt3d_GifEnd`. The runner now uses those. No new bridge build was needed.
- **One hook for all 227.** Every example draws through a handler called `xtExDraw`. While a run is on, the
  runner sits in front of it. After the example draws each frame, the runner asks raylib whether F11 or F12 was
  pressed. While a recording is on, it hands the bridge one picture about every tenth of a second.
- **Same keys as the games.** F11 starts, pauses and carries on. F12 ends the recording and the example keeps
  going, so one example can give several short GIFs. Escape goes to the next item, as before. The keys come from
  the same user keybinds file as the games, Shift / Ctrl / Alt included.
- **A REC mark.** A small red "REC 01" (or "PAUSED 01") shows in the top right corner of the raylib window.
  It's drawn after the picture is taken, so it never shows in the GIF.
- **Where the GIFs go.** Each run gets its own folder, `RUNNER_LOGS/<date>_<time>/`. Each recording becomes
  `NN_example_NN.gif` there, with a text log beside it.

**Also in this push**
- **Hidden tools show in the runner.** Some of our tool stacks (the BitEditor, the AUDIO window, script-only
  tools) open with no window on purpose. In the runner that looked like nothing had happened. The runner now
  shows them and brings them to the front. A close box that only hides the tool counts as closed, so the run
  goes on. (Issue 0053, closed.)
- The runner's game recordings were proven in a real run: three BitEditor GIFs, made by the runner itself with
  the ffmpeg fix of 3 Dec.

**Tests**
- A new test drives a real example through a stand-in bridge. It checks the bridge refusing, F11 on, pause and
  carry on, F12, Shift+F11, Escape during a recording, and the logs: 30 of 30 pass.
- The runner's older tests pass 80 of 80. Both pass on both of our engines.
- A real run in OXT-Beyond recorded two examples by hand: `audio_spectrum_visualizer` (2 GIFs) and
  `core_3d_camera_free` (100 frames, the one above).

**Not done yet**
- Keys typed in a raylib window still aren't written to the runner's input logs.
- Example GIFs are made at full window size (800 x 450). `gif_log.py shrink` makes the small copies.
- These GIFs stay local: only hand-picked ones go online, like this one.
