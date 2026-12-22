# Hiding review: buildings are solid now (21 Dec 2026)

Hiding (the Screen page's Hiding line: 1 back faces, 2 whole things behind a solid, 3 hidden lines) did nothing visible in most
games. The reason: it can only hide behind closed shapes made of faces, and the games with buildings drew them as bare lines.
A survey of every game (all 67, started with no window, one frame drawn in each mode) showed it: DeadDays, MeadowMarsh, uDead's
walls, and the city blocks of Block City Hustle and Fare Dash were lines only.

## What changed
- **The building maker** (`LIB_EDITOR/iGame3D_XT/Tools/v3d_buildings`, used by DeadDays, MeadowMarsh and the iGame3D XT editor):
  every building made from a name is a closed solid (walls, ground, a flat lid or the gable's slopes and ends; steeple towers and
  roof plant rooms are closed boxes). The faces run along lines the shell already drew: with Hiding off nothing looks different.
- **Vibecode3D (the pure xTalk engine):** a line drawn on a wall (a window, a floor line) now goes with that wall when it faces
  away (`Mesh.CullLinesOnFaces`), so a house's far windows no longer show through its front. xRay already hid them with its fill.
  The xRay bench's engine file is regenerated from the same source.
- **Block City Hustle, Fare Dash:** blocks, cars and booths are closed boxes.
- **uDead:** while Hiding is 1-3 the walls are solid boxes (as in uDead_CullTest); off, the wire walls as always, also mid-game.

## Measured (no window, points drawn and ms a frame, Hiding off -> 3)
DeadDays 7744 -> 3920 points (41 -> 96 ms); Block City Hustle 3216 -> 2064; Fare Dash 3408 -> 2296 (both 11 -> about 70 ms).
Mode 1 costs nothing; mode 3 is costly in the pure xTalk engine on busy scenes, cheap in xRay.

## Tests
- Every building name is a closed solid; a box behind a house is hidden in modes 2 and 3; a house seen from behind draws 336 ->
  96 points in mode 1 and nothing new (LIB_EDITOR/tests/hiding_buildings_headless.txt).
- xRay makes a fill for every kind of building (bridge tests/hiding_buildings_bench_headless.txt).
- With Hiding off, the five games draw the same segments as before, fixed random seed; the check was shown to catch a broken
  maker (LIB_GAMES/tests/hiding/same_picture.sh). Other games: the same numbers with the old and the new engine.
- uDead's wall swap (LIB_GAMES/tests/hiding/udead_solid_walls_headless.txt); the older culling, culling demo, robot run, editor,
  pick and shape tests pass. New ticket ISSUES 0072: the old test t56 opens a stack that was retired on 22 Nov.

## Stays as it is (decided)
City Editor buildings (8 lines, no footprint, for speed), VectorMap, Hunter's terrain and Canyon's walls (open surfaces).

Write-up and tables: LIB_GAMES/tests/hiding/HIDING_REVIEW.md. Next: s1-33, a mouse-lag test.
