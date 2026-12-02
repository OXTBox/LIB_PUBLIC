# OXTBox: the raylib bridge makes its own sound (2 Dec 2026)

Round 11 of our raylib bridge for xTalk (the HyperCard family of languages): **raylib-xtalk**, at
**github.com/OXTBox/raylib-xtalk**. Yesterday 202 of raylib's 227 examples ran as xTalk scripts; today it's
**209**. The extension was rebuilt on Windows and every example was played by hand, with the sound on.

**Audio streams**
An audio stream is sound the program makes itself, sample by sample, instead of loading a sound file. raylib
plays it through its own sound device, the same way it opens its own window.

**The catch, and the way round it**
Three of raylib's examples hand raylib a "callback": a small function that raylib's sound worker calls about a
hundred times a second to ask for more samples. That worker runs beside the script, not inside it, so it can't
call xTalk. So those sound makers live in the bridge, written in C, and the xTalk script turns the knobs:

- `xt3d_AudioStreamGenerator stream, "sine", 440`: a sine, square, triangle or sawtooth wave at any pitch.
- `xt3d_MusicStreamEffect music, "lowpass", true`: a lowpass filter or an echo (delay) on playing music.
- `xt3d_AudioMixedProcessor true, 2.0`: bends everything the device plays (distortion), with the last 400
  volume readings handed back to the script to draw.

Each of those examples says in its header that its sound is made in C.

**Sound made in xTalk**
The other four fill the stream from the script, about 4 ms of xTalk for 4096 samples:

- **audio / audio_raw_stream**: a sine wave, pitch and pan on the arrow keys.
- **audio / audio_amp_envelope**: hold Space for a note, with attack, decay, sustain and release sliders and
  the envelope drawn as a graph.
- **audio / audio_spectrum_visualizer**: the script feeds music to the stream and draws its spectrum
  through a shader. The frequency maths (an FFT) is one C helper; the smoothing and the picture are xTalk.
- **others / embedded_files_loading**: a sound and the raylib logo read from raylib's own C header files,
  decoded in xTalk.

Small helpers came with them: lists of numbers to sound bytes and back (8, 16 and 32 bit), a wave's bytes
and format, and a wave built from bytes.

**Checked**
- Test-built with Visual Studio first: 685 functions, no warnings.
- OXT-Beyond's toolchain (`lc-compile` and `lc-run`) ran the bridge with the real sound device: the C sound
  maker really runs on raylib's sound worker, and switching sounds, unloading music and closing the device
  don't crash.
- All 209 examples run hidden in our Python engine (xtalk_py) too, which has its own copies of the new
  helpers.
- Then the real build on Windows, and all seven played: every one passed.

**What's left**
18 examples. Eleven can be done with what the bridge has now. Seven need things it doesn't have yet: a VR
viewer, compute shaders, a GIF writer and the like. The examples that need a gamepad, a touch screen or two
monitors we'll check by hand.

**Thanks**
- To Ramon Santamaria (raysan5) and everyone who wrote raylib's examples, and to the miniaudio library that
  raylib's sound is built on.
- To Seth Morrow for OXT-Beyond, whose toolchain ran the sound tests before the IDE ever opened.
