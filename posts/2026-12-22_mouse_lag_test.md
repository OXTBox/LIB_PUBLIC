# A mouse lag test in the Menu Screen Maker (22 Dec 2026)

Some people feel a laggy mouse-over more than others, and a busy menu (much snow, many sparkles) could make one. The Menu Screen
Maker can now measure it: **Effects > Mouse lag test...** (tube s1-33).

## How it goes
- Every roll over the menu (its top line lit, then its bottom line) adds 50 flakes and 25 sparkles, past the usual most of 200
  (for the test only).
- Click the picture once at the first lag you feel and once more when it is too awful: that ends it. Escape, or Effects > Stop
  the mouse lag test, ends it with what there is. The menu's own snow and sparkles come back afterwards.
- A line a level goes to `Documents/My Games/Vibecode3D/LagTest/lag_<date>_<time>.txt`: the flakes and sparkles, how they are
  drawn, the game's points, frames a second and ms a frame (when a game plays under the menu), how late a message came (a probe
  every 20 ms: a mouse move waits as long), and the clicks.

## The first runs
The owner felt no lag at all. His clicks in those runs were made by accident or to finish the test, not as marks, so the
"first lag" and "too awful" levels in the files mean nothing. What the files do show: with no game under the menu a message
waited under half a millisecond on average up to about 700 flakes and 350 sparkles, and a few milliseconds past 900 and 450.
A real menu has far fewer, so the snow and sparkles stay as they are.

(Corrected 22 Dec: the first version of this post read his clicks as the levels where he felt lag.)

## Changed
LIB_SCREENS: the Maker's Effects menu, `Screens.EffectMostSet` (the most a line may ask for, for a while), test t124 (both xTalk
engines). Open: ISSUES 0073, one run's file holds its lines twice.
