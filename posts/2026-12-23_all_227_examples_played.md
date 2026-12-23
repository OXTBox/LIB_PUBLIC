# All 227 raylib examples played by hand in the Python window (23 Dec 2026)

Step 8 of the first-beta plan (TOP GOALS tg-08). Every one of raylib's 227 official examples, written in xTalk and run by xtalk_py, our Python
engine for xTalk, has now been opened, tried and judged by a person.

## How it was done
- First a hidden check of all 227: script errors, warnings, speed, whether the picture moves, and how near it is to raylib's own picture.
  The check of the play mode itself now stays hidden too (ticket 0087).
- Then twelve play sessions, mostly of about 20. `play_python_examples.bat` (LIB_BAT) says what you should see and which keys to try, opens the example
  and writes down your word: Enter for good, or a remark.
- They run by Windows' own Python, from a folder that `tools/windows_copy.py` makes, with raylib and numpy inside it.
- An example that was fixed or explained comes up again, first in line.

## What the playing found
- **The camera swung away at the start** in the 18 examples that hold the mouse (ticket 0089). Fixed: only real movement counts. The same
  fault was in the published raylib-xtalk, and 0.2.1 fixed it there (ticket 0091).
- **The pointer did not hide** in a Linux window under Windows (0090). That is the window system's fault, so the sessions moved to Windows' own Python.
- **A recorded GIF was saved deeper down than the screen said** (0092). Fixed: files land where the script says.
- **shaders_depth_rendering promises "Z to zoom to (0, 0, 0)"**, but raylib's own C never reads the key. Ours now does. This is newer than
  raylib-xtalk 0.2.1.
- Four remarks turned out to be raylib's own behaviour: word wrap OFF breaks lines inside words, the sprite stack spins faster only slowly,
  the blurry sheet belongs to the sharp SDF font, and the Mandelbrot arrows hardly show until you zoom in.

## Slow, and known (ticket 0088, open)
Loops that hand many numbers to raylib: the waving cubes (17 frames a second), the screen buffer (9 to 22), 3D text (26). Bunnymark
averaged 14 on the way to about 6000 bunnies.

## Not really tried yet
The gamepad, multitouch and second-monitor examples opened without errors, but nobody here has the hardware. If you do, tell us how they go.

## Checked
The whole test run: 283 of 285 parts pass, and the other two have tickets (0074, 0075).

Next: tg-09, our own apps in the Python window.
