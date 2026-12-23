# xRay's open tickets closed, a crash found, and a status page that says how it knows (22 Dec 2026)

Step 4 of the first-beta plan (TOP GOALS tg-04), in raylib-xtalk and its Python twin.

## Four faults out of the bridge
- **The default font** (ticket 0038): `xt3d_GetFontDefault()` made a new handle at every call, so a script asking once a frame filled
  the table. Now it is one handle, always the same. It survives `xt3d_UnloadFont` and closing and opening the window.
- **Waiting with no window** (0041): `xt3d_WaitTime` before a window was open never came back, and the IDE froze. It returns at once.
- **Text drawn into a picture** (0084, new): this closed the whole IDE when the font's file was missing, when the text was empty, or
  when its size was 0. A font without letters is now raylib's default font; empty text draws nothing.

Each was seen to fail with the old DLL and to pass with the new one. The 0.1.0 download still has the old one: 0.2 is next.

## The 227 examples without raylib's own files
Ticket 0042 was one example that once stopped with "divide by zero". The cause was a picture that had not loaded: its height was 0.
raylib's pictures, models and fonts are not ours to ship, so everybody who downloads the examples starts without them. We ran all
227 that way: four more stopped and one crashed. All 227 now run, with and without those files.

## docs/STATUS.md, written new
The old page was from 11 November. Every line now says how it is known: the owner saw it in a window, a script ran it in the real
window, a test called the real DLL, or only the Python engine ran it. It also lists what is still not known.

## Tools
- raylib-xtalk `tests/lcrun/run.sh`: tests a built xt3d.dll in seconds, with no IDE and no window.
- xtalk_py answers the same way as the new DLL in all of these cases.
- LIB_SYSTEM: tickets 0084 and 0085 (a speed check that fails when too many tests run at once), and the test runner knows the second.

Next: the raylib-xtalk 0.2 download.
