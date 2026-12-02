# OXTBox: raylib examples that need real hardware (2 Dec 2026)

Later the same day as the sound round: **raylib-xtalk**, our raylib bridge for xTalk (the HyperCard family of
languages), at **github.com/OXTBox/raylib-xtalk**. This morning 209 of raylib's 227 examples ran as xTalk
scripts; now it's **220**: every example the bridge can do today. The bridge itself didn't change at all: no
rebuild, the installed extension runs the new ones as it is.

**Why these eleven waited**
They need things a hidden test run can't give: a gamepad, a touch screen, two monitors, display scaling, the
clipboard, real key presses. So they were written, compiled and run hidden first, then played on Windows by
hand. Everything that could be tested there worked.

**The eleven**, as category / name:
- **core / core_input_gamepad**: Xbox, PlayStation and generic layouts, the sticks and triggers, vibration.
- **core / core_input_multitouch**: a ball per touch point. raylib's Windows build doesn't count touch
  points, so ours adds one marked extra: the mouse, held down, plays touch point 0.
- **core / core_input_gestures** and **core / core_input_gestures_testbed**: tap, double tap, hold, drag
  and swipe, with a log of the gestures seen.
- **core / core_highdpi_testbed** and **core / core_highdpi_demo**: display scaling, borderless and full
  screen.
- **core / core_monitor_detector**: every monitor drawn to scale; Enter moves the window to the next one.
- **core / core_keyboard_testbed**: a keyboard on screen that lights up the keys you press.
- **core / core_window_flags**: every window setting raylib has, switched on and off with keys.
- **textures / textures_clipboard_image**: paste a picture from the clipboard into the window.
- **core / core_custom_frame_control**: the script times each frame itself and waits the rest.

**Two things learned on the way**
- A raylib window that is minimized waits inside its drawing call until it comes back, and in a window
  hosted by xTalk that would freeze the whole program. The window-settings example switches raylib's
  "always run" on for the moment it minimizes.
- In xTalk, a handler written above a script's `local` line doesn't share that variable. One older example,
  **core / core_delta_time**, was caught by it: its frame-rate wheel did nothing. Our example maker now puts
  such handlers below the variables, and that example is fixed.

**What's next**
- Seven examples need things the bridge doesn't have yet: a VR viewer, compute shaders, a GIF writer and
  the like.
- Every example also runs in our Python engine (xtalk_py), hidden, with no errors. But hidden runs aren't
  play. A top-to-bottom review of the Python side, every example played in the Python window, is now on our
  list.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples, and to GLFW, which raylib uses for
  windows, keys, gamepads and monitors.
- To Seth Morrow for OXT-Beyond.
