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
With no game under the menu the owner felt the first lag at 600 flakes and 300 sparkles, "too awful" at 1000 and 500, where
messages began to wait 5 ms and more. A real menu never has that many, so the snow and sparkles stay as they are.

## Changed
LIB_SCREENS: the Maker's Effects menu, `Screens.EffectMostSet` (the most a line may ask for, for a while), test t124 (both xTalk
engines). Open: ISSUES 0073, one run's file holds its lines twice.
