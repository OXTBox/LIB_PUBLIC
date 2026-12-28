# Known fault in the zip: "Make a new one" in Comfy Games (28 Dec 2026)

In our [zip on itch.io](https://xaction.itch.io/vibecode3dgames), Vibecode3D 0.9.1, the button **Make a new one** in Comfy Games fails. Earlier today we wrote that it probably would; now we have seen it.

- **What still works:** the 35 Comfy games in the zip are not touched by this fault. **Open in ComfyUI** had the same line in its script, so it probably fails too; we have not tried that one.
- **The fix** is in the source already ([LIB_COMFY](https://github.com/OXTBox/LIB_COMFY)). The zip needs a new version, 0.9.2, which is now on our list. There is no date yet.
- **What was wrong**, for anyone who calls `shell()` from xTalk on Windows: [ticket 0113](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0113_shell_quotes_differ_in_oxt.md).

**Also changed**
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the change list of the coming installer, 0.9.3, is complete and dated. It gets built from GitHub next, and tried before anyone can download it.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): the new zip has its place on the Priority Tube.
