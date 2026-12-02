# OXTBox: 19 more raylib examples, and the bridge learns skeletons (1 Dec 2026)

A Tuesday of five rounds on our raylib bridge for xTalk (the HyperCard family of languages):
**raylib-xtalk**, at **github.com/OXTBox/raylib-xtalk**. In the morning, 183 of raylib's 227 examples ran
as xTalk scripts; by night it was **202**. Each round was built, rebuilt on Windows and run by hand in the
raylib window before it was merged.

**Round 6, mesh arrays**
An xTalk script can now read a mesh's points, normals and texture coordinates as lists, and build a new
mesh from lists. 6 examples: mesh generation, point clouds (capped at 100,000 points, where it gets slow),
top-down lights, painting on a model's texture, and decals stuck onto a model. raylib's decal maths is
written out in xTalk.

**Round 7, dropped files**
Drop a file on the raylib window and the script gets its path. 2 new examples (dropped files, loading
models). Three built examples now take a drop too: a font, a 3D text font, a skybox picture.

**Round 8, a bundle of small things**
Splines and point strips as number lists, hashes of bytes (MD5, SHA-1, SHA-256, CRC32), music that loops,
one call drawing thousands of copies of a mesh, and material values. 7 examples: sine and cosine, spline
drawing, a digital clock, computing hashes, a tracker module player, mesh instancing, and physically based
rendering.

**Round 9, skeletons**
Bone names, bind poses and animation poses of a model, its materials, and bone matrices set by hand. 3
examples: a man with a hat, a sword and a shield held on "socket" bones; a model loaded from an .m3d file
with its skeleton drawn; and two animations blended by hand. The matrix and quaternion maths raylib does in
C (raymath) is now a shared xTalk part, so blending runs in the script: about 2.5 ms a frame.

**Round 10, automation events**
raylib can record your keys and mouse and play them back. A small platformer: press S, play, press S again,
and A replays what you did. The bridge keeps the recording lists where raylib can find them, and refuses
the two things that crash raylib: recording with no list, and a hand-edited file with an impossible key.

**Checked three ways**
- Every round was test-built with Visual Studio before the real build.
- OXT-Beyond's toolchain (`lc-compile` and `lc-run`) ran the bridge's xTalk side against that test build.
- All 202 examples also run hidden in our Python engine (xtalk_py). 308 test lines give the same answer
  there as in the real bridge.

**What's left**
25 examples. Seven need audio streams: sound the script makes itself, sample by sample. That's next.
After that: a VR viewer, compute shaders, a GIF writer, and the examples that need a gamepad, a touch screen
or two monitors, which we'll do by hand.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples.
- To Seth Morrow for OXT-Beyond, whose toolchain checked every round before the IDE opened.
