# OXTBox: all 227 raylib examples, in xTalk (2 Dec 2026)

The last note today about **raylib-xtalk**, our raylib bridge for xTalk (the HyperCard family of languages),
at **github.com/OXTBox/raylib-xtalk**. This evening it was 224 of raylib's 227 examples. Now it's **all 227**:
every example in raylib's examples folder has an xTalk version you can open and run. The last three
needed 21 new bridge calls and one rebuild. All three were played on Windows and everything worked.

**The last three**, as category / name:
- **others / raylib_opengl_interop**: raylib and plain OpenGL in the same frame. 1000 red particles sit in
  one vertex buffer and are drawn by a single OpenGL call, using raylib's camera matrix. Each one swings
  and pulses in its own shader.
- **shaders / shaders_rlgl_compute**: Conway's Game of Life computed on the graphics card by compute
  shaders. You draw living cells with the mouse and the card grows them, on a 768 x 768 grid the script
  never has to read.
- **others / rlgl_standalone**: a cube and a grid drawn with rlgl alone, raylib's small OpenGL layer, with
  no raylib drawing calls, no camera and no BeginDrawing. The matrices are worked out in xTalk.

**What the bridge learned**
- Compute shaders and shader storage buffers. raylib 6.2, as we ship it, is built for OpenGL 3.3, and
  there its compute calls do nothing. But graphics drivers usually hand out a newer OpenGL than asked
  for, so the bridge asks the driver for those functions itself and makes the same calls raylib's
  OpenGL 4.3 build would. A card without compute gets a plain message, never a crash.
- Three plain OpenGL calls (glEnable, glDisable, glDrawArrays), and a call that says which OpenGL and
  which graphics card the window got.
- Six more of rlgl's calls.

**Honest differences**
- The standalone example still lets raylib open the window. raylib has only one rlgl setup, and a second
  one would break raylib's own drawing. Everything after the window is rlgl only.
- In the interop example, most of the C's direct OpenGL calls go through rlgl's thin versions of the same
  calls. The point-size switch and the draw call are plain OpenGL.
- Game of Life runs at about 60 generations a second (the script's timer), not as fast as the card can go.

**One thing learned on the way**
Our first test ran on a laptop's Intel graphics, which gave exactly OpenGL 3.3, and the compute check said
no. The same Intel driver has the compute extensions all the same, so the bridge now accepts those too, and
the Game of Life ran on it.

**Python too**
The same calls exist in our Python engine (xtalk_py), with the same answers on the CPU and on the graphics
card, and the three examples run there with no errors. Next: a long look at the Python side of every example,
starting with a gallery of short recordings of all of them.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples; for these three, also Stephan
  Soller (OpenGL interop) and Teddy Astie (rlgl compute).
- To Seth Morrow for OXT-Beyond.
