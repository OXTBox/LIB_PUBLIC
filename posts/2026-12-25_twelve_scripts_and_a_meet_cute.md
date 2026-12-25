# Twelve scripts of Christmas, and a meet cute (25 Dec 2026)

PROMPT and GLAZE usually throw lightning at each other. Today they got presents.

![Twelve small scenes: a gift, confetti, a hug, healing light, a heart of lights, snow, a star, a carol and more](https://raw.githubusercontent.com/OXTBox/LIB_EMITTERS/main/christmas/twelve_scripts.png)

**The twelve scripts of Christmas** were made in the Energy Editor 0.9.1, the same Windows program anyone can download at **[xaction.itch.io/energy-editor-2d](https://xaction.itch.io/energy-editor-2d)**. An AI (Claude) was connected to it through Help > AI port and made 22 new powers with the editor's own numbers: a gift box is a "ball" with a cube inside, healing light is a "strike" that hurts nobody. Every one of them costs 0. The scripts are plain text in [LIB_EMITTERS/christmas](https://github.com/OXTBox/LIB_EMITTERS/tree/main/christmas), with a README that says how to play them.

![Meet cute: two people on their phones bump, swap phones, fall for each other, and find out they are enemies](https://raw.githubusercontent.com/OXTBox/LIB_EMITTERS/main/scenes/meet_cute.png)

**Then came a story**, and the story needed a new part of the editor: a **SCENE** tab. Two people walk along looking at their phones, bump, drop them, pick up each other's, look up... and find out that they are mortal enemies. ROUND ONE.

A scene is a sheet of plain lines, so you can write one yourself:

```
when | who    | does | settings                  | what
0    | PROMPT | place| x=16; face=right          | from the left
+0.5 | PROMPT | walk | to=300; dur=4; arms=phone | looking at the phone
+0   | PROMPT | say  | text=oof!; dur=0.8        | bump
```

**When can I try it?** The SCENE tab is not in the 0.9.1 download. It follows in the next updated build on the same itch.io page. If you have an xTalk IDE such as OXT-Beyond, you can open it from GitHub today.

**Under the hood** (all in LIB_EMITTERS)
- **SCENE tab, beside POWERS:** a list of scenes, a cue sheet to edit, play, loop, one frame, and a slider to drag through time. Scenes and poses are saved in Documents, beside your powers.
- **Poses:** 17 of them, ten angles each, in a text file. Click one, move its sliders, and the figure shows it.
- **`livecode/lib_scene.livecodescript`:** figures walk, slide, turn, pose, leap, bounce and speak; things are held, dropped and taken; titles and any power of the editor can join in. Where everybody is comes from the time alone, so stopping and dragging work.
- **Guide:** [scenes/README.md](https://github.com/OXTBox/LIB_EMITTERS/blob/main/scenes/README.md). The console (F4) and the AI port know 14 new calls.
- **Tests:** 23 more. The new tab gave the same result in OXT-Beyond's engine and in our Python runtime at each of 122 steps.

- **LIB_SYSTEM:** the summary of the last full test run.

What scene would you write? Tell us here.
