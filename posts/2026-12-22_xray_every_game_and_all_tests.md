# Every game in xRay, every test at once, and one big table (22 Dec 2026)

The first three steps of the first-beta plan (TOP GOALS tg-01 to tg-03) are done.

## One table of everything (tg-01)
LIB_DEV/PresentationTube/ENGINE_TABLE.md: every game (67), our apps (11) and the 227 raylib examples, run in each engine with no
window: the xTalk engine, the Game Player, xRay's game rules, and the Python runtime. 65 of 67 games run in all four; the 2 others
are two old test cards that stop on Space (they stay as they are). Apps: 11 of 11 in xTalk, 8 of 11 in
Python. Examples: 227 of 227.

## Every test set at once (tg-02)
LIB_SYSTEM/tools/run_all_tests.sh runs all 275 test parts, six at a time, in about six minutes: the xTalk tests, the Python
checks, the menu tests in the Python engine and the dev-server tests. Stale tests were brought up to date (old counts, renamed
files, missing names), never the games. Every failure left has a ticket in LIB_SYSTEM/ISSUES, and the summary says how many
failures have none: that number must be 0 before anything is merged (house rule 7c). Today: 273 of 275, the 2 others ticketed.

## Every game in the real xRay window (tg-03)
All 67 games played one after another in the raylib-xtalk games bench, with the real raylib drawing in a window, driven by a
script (tools/xray_games_window.py): about ten seconds of keys each, a picture, the pause screen, stopped. 64 of 67 play with no
error; the other 3 are the two known test cards and one pause where the window was in use.

It found the menus' look missing in xRay: our pause screen and title card are black words drawn by their green glow, and xRay
never painted the glow, so only the lit line showed. The first fix painted it from raylib's 8-pixel font and hard copies of the
words: blocky and much too strong. Now the menu words use a real bold font, smoothed, and the glow is drawn in its own picture
and blurred with the same blur as the games' neon glow. The first try is kept as an example look, "hardglowglitchpixel"
(raylib-xtalk docs/looks/hardglowglitchpixel, with before and after pictures). Greyed menu lines are plain grey now (LIB_SCREENS).

Also: the games bench helper never starts a second bench while one runs; xtalk_py accepts `start player` / `stop player`; tickets
0078 to 0083.

Next: tg-04, xRay's open tickets and a true STATUS page for raylib-xtalk.
