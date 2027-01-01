# Fixed: the gem on the ship

1 January 2027

The sample game in the **[Game Player kit](https://github.com/OXTBox/LIB_DEV/tree/main/Game_Player_Kit)** scatters its gems at random. Now and then one landed right on the ship, so the level began with a gem already taken and 10 points nobody earned.

**What changed in [LIB_DEV](https://github.com/OXTBox/LIB_DEV)**
- A gem that lands too close to the ship is given another place. The game tries at most 50 places for each gem, so it can't freeze there, even in a copy with very different numbers.
- The kit's test now starts 300 levels and checks that none begins with a gem already taken. The old game failed that check; the new one passes.

**If you made a game from the kit before today,** copy the new lines in `MyGame.StartLevel` into it; they don't get there by themselves.

**In [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM):** [ticket 0123](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0123_game_player_kit_gem_on_the_ship.md) is closed, and the new full test run is in: 304 of 306 parts passed. The other two have tickets from before (0074 and 0075).
