# The web games against the Python engine: 66 of 66 the same (29 Dec 2026)

Our games run from the same xTalk scripts in two places besides LiveCode and OXT-Beyond: in [a web page](https://xaction.itch.io/vibecode3d-arcade), and in our Python engine, xtalk_py. A checker plays each game in both, with the same clock, dice and keys, and compares every number they draw.

**That checker had gone blind.** When the neon glow came in, the recorder on the Python side did not know the glow's drawing calls, so it recorded empty pictures. It knows them now.

Two more changes keep it honest:
- A recording with an empty picture is refused, and the script's own errors are printed.
- Both sides play with an empty home folder. A player's saved options change the picture, and sounds use up random numbers, so the two would part ways.

**The full test:** 66 of 66 games draw the same numbers over 200 steps. 757 of 757 answers recorded from LiveCode 9.6.3 match, and 88 of 88 scripts are read the same way. In the set of all our other tests, everything that failed already has a ticket.

**Two new tickets**
- 0120: the run of all tests stops at its start when LIB_MCP's standalone is slow to answer. `--no-mcp` gets round it.
- 0121: the web games' sound check finds no sound when it is given a relative path. That is the check, not the games: with the full path, all 66 have their music and all 473 sounds.

Neither is mended yet. The games themselves did not change.

**Changed**
- LIB_WEB (not public yet): the checker and its README.
- [LIB_ARRAY](https://github.com/OXTBox/LIB_ARRAY): the recorder, `web_spike/web_backend.py`.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): the two tickets, the last run of all tests.
