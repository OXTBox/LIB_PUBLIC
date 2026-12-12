# OXTBox: every working session as a small city on one calendar (VectorMap step 2, 11 Dec 2026)

The VectorMap draws our work as a neon city: a building for each piece of work, taller for more work, coloured by
its state (gold merged, green on main, pink waiting for a look, red naming an open issue). Until now it showed one
day. **VectorGrid** shows every working session since 11 Nov at once, laid out as a calendar you can fly over.

**How to look at it**
- Double-click `LIB_VectorMap/VectorGrid.exe`, or run `Game_Player.exe VectorGrid`.
- It opens on the whole calendar: a column per weekday (Monday first), a row per week, a cell per day. A day's
  sessions sit side by side in its cell, in time order.
- Click a session to fly down to it. **N / P** next / previous session, **W** back to the whole calendar, arrows turn
  and tilt, **+ / -** zoom, **V** changes the view, **L** shows the buildings' names. Click a building to read its line
  (repo, branch, commits, lines, files, the last commit's note).

**What a working session is**
- A run of commits, in any of our projects, with no quiet spell of 3 hours or more. From 11 Nov to 11 Dec that makes
  53 sessions: 1 to 5 a day. A night's work stays one session even past midnight. The shortest is 1 commit, the
  longest runs 20 hours.
- Every commit is in exactly one session (2,056 checked against all the projects).

**LIB_VectorMap (the tables)**
- `tools/make_vectormap.py --sessions` lists the sessions. `--all-sessions` saves every finished one as
  `maps/sessions/<start>.vmap` (one line per building), plus `maps/sessions/INDEX.txt`. `--session ID` saves one. A
  session still running is left until it has gone quiet.
- Saved once, a map stays as it was. This matters because a building is named after its branch, and branches are
  deleted after they are merged. Run at the start of each session, it keeps yesterday's names.
- Names of branches that are already gone come back from the merge commits ("Merge game-notes ...", "Merge round 13
  (bridge-calls-13)"). Days that used to show one grey "main" building per project now show their real branches:
  18 Nov went from 29 buildings to 46. A merge that never reached main is no longer painted gold.
- The maps are public, so commit notes in them name engine versions plainly and leave out private folder names.
- `tools/make_grid.py` lays all the sessions out as one calendar (`maps/grid.vgrid`). A new session only fills the
  next place: the calendar's first day, the plot size and everything already placed never move.
- `tools/grid_svg.py` draws the calendar from straight above as `maps/grid_top.svg`, with no engine needed.

**How a city is laid out (from the owner's look)**
- Each building is at least 3 letters of its project's name wide. The gap after it is as wide as the whole name. So
  LIB_PUBLIC stands further from its neighbour than LIB_GIF, and the labels have room to be read.
- Rows end at a fixed width, so buildings don't line up into a grid. No streets are drawn: they are just the
  distances between things.
- Project names are drawn at the size of those letters as seen from the camera, so a name always fits its gap. It
  disappears when it would be too small to read.
- A first version joined each project's buildings from session to session with roads. They looked interesting but
  told nothing, and they cost the frame rate, so they are gone. Neighbourhoods also moved closer together: the whole
  calendar is now about 2.5 times smaller each way.

**LIB_DEV (the card)**
- New card `VectorMap/Vibecode3D_Play_VectorGrid.livecodescript`, for the pure xTalk engine (the Game Player runs it
  in xRay too). The Game Player finds it by name.
- To keep it moving, only the session you're on is drawn in full. Every other building is a single line as tall as
  the building.
- Speed, measured with no window while turning: 35-37 ms a frame on the busiest session, 26-27 ms over the whole
  calendar. The one-day card takes 8 ms the same way. In a real window it is not measured yet.

**LIB_SYSTEM**
- STATUS notes for the step.

**Tests**
- `tests/t_vectorgrid.txt` (15 checks) and `tests/t_vectorgrid_player.txt` (9 checks, opened exactly as the Game Player
  opens it), both on the OXT-Beyond and the older headless engine: all pass.
- `tests/check_grid.py` (8): nothing placed moves when a session is added, every building is at least 3 letters wide,
  every gap is its project's whole name, no city spills out of its plot.
- `tests/check_table.py` (14, was 6): branch names from merge commits, the sessions, every commit in one session.
- `tests/play_grid_hidden.py`: the card played hidden in our Python engine with real clicks and keys, with pictures.
- The one-day card's tests still pass unchanged.
