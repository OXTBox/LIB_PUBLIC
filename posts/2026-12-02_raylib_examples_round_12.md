# OXTBox: four more raylib examples, and a GIF recorder (2 Dec 2026)

The third note today about **raylib-xtalk**, our raylib bridge for xTalk (the HyperCard family of languages),
at **github.com/OXTBox/raylib-xtalk**. This afternoon 220 of raylib's 227 examples ran as xTalk scripts; now
it's **224**. Unlike the hardware round, this one needed a rebuilt bridge: 12 new calls. All four examples
were played on Windows and worked.

**The four**, as category / name:
- **core / core_custom_logging**: raylib writes a log line for everything it does (window, graphics card,
  textures). The script now gets those lines and shows them, in the raylib window and in the Message Box.
- **core / core_screen_recording**: Ctrl+R starts recording the window, Ctrl+R again saves an animated
  GIF in Documents.
- **core / core_vr_simulator**: the scene drawn twice, once for each eye, through a lens shader, the way a
  VR headset shows it. The mouse looks around, W A S D walk.
- **others / gl_scissor_shapes**: drawing clipped to any shape, not just a rectangle: a moving circle
  and a hexagon act as windows onto a coloured scene.

**What the bridge learned**
- raylib's log lines, handed to the script, kept in a ring of the last 200 so nothing piles up.
- A GIF writer, built into the bridge: msf_gif, a small free one (MIT or public domain). Its licence ships in
  the release zip.
- raylib's VR settings: the numbers for the lenses and the two views.
- Clipping to a shape, through the graphics card's stencil.

**One thing learned on the way**
raylib's own example grabs each GIF frame after the frame is shown. Tested, that grab picks up an older
picture, so ours grabs at the end of drawing, just before it is shown. That is also what raylib's own
built-in recorder does.

**Python too**
The same 12 calls exist in our Python engine (xtalk_py), with the same answers, and the four examples run
there hidden with no errors. Playing every example in the Python window is still on our list.

**What's next**
Three examples are left: compute shaders, raylib mixed with plain OpenGL, and raylib's drawing layer used on
its own, without raylib's window.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples; for these four, also Pablo Marcos
  Oltra (custom logging) and David Buzatto (scissor shapes).
- To Miles Fogle for msf_gif.
- To Seth Morrow for OXT-Beyond.
