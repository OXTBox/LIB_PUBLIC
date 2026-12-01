# OXTBox: 51 more raylib examples in one day (30 Nov 2026)

One Sunday, about 85 commits in 7 repositories. The day's work went into our raylib bridge for xTalk (the
HyperCard family of languages): **raylib-xtalk**, at **github.com/OXTBox/raylib-xtalk**. In the morning, 132 of
raylib's 227 examples ran as xTalk scripts; by night it was **183**.

**How: five rounds of new bridge calls**
Each round added what a group of examples was waiting for, one rebuild of the bridge each.
- **Round 1, shaders and fonts:** uniform arrays, setting a shader's locations, font sizes. 14 examples:
  lighting, fog, bloom, cel shading, normal maps, palette switching, voxel models, animation blending.
- **Round 2, rlgl immediate mode:** raylib's low-level drawing (`rlBegin`, `rlVertex3f`, `rlPushMatrix`...),
  wrapped straight from raylib's own header. 11 examples, including the rlgl solar system.
- **Round 3, the rest of rlgl:** framebuffers, depth textures, vertex buffers. 8 examples: shadow maps,
  deferred and hybrid rendering, lightmaps, skyboxes.
- **Round 4, fonts with chosen characters:** Unicode ranges, emojis, signed distance field fonts, and text
  drawn in 3D. 10 examples.
- **Round 5, pixels in and out:** an xTalk script can now read a picture's pixels as bytes and send bytes
  back to a texture, plus animated GIFs and filter kernels. 8 examples: a GIF player, image processing,
  a pixel fire, Wolfram's cellular automata, a first-person maze, and **Conway's game of life on the
  graphics card** (a 2048 x 2048 world, the glider gun shooting gliders).

**Speed, in plain xTalk**
Where raylib's C touches every pixel, the xTalk versions do less work for the same picture. The cellular
automata keeps its cells in the script and sends only the new lines; the fire only moves the pixels that are
warm. Both run at full speed. A string of 3D text is one bridge call, not hundreds.

**Checked twice**
Every example runs in two engines: in the raylib window from xTalk, and hidden in our Python engine
(xtalk_py), where each picture is compared to raylib's own screenshot. All 183 pass both.
New this round: OXT-Beyond's own compiler and runner (`lc-compile` and `lc-run`) let us run the bridge's
xTalk side against a fresh build of the bridge before anyone opens the IDE.

**Also today**
- **Script_Launcher**: one launcher for any stack that isn't a game. Copy it, rename it after your stack,
  double-click.
- The game launcher reads its own name now, so a renamed copy plays the game it's named after.
- Sonnet Arcade moved in with the other games.

**What's left**
44 examples. Some need a gamepad, a touch screen or two monitors (we'll do those by hand). The rest wait
for the next rounds: mesh vertex arrays, dropped files, skeletons and audio streams.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples.
- To Seth Morrow for OXT-Beyond, whose toolchain did a lot of the checking today.
