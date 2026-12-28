# Two small fixes before the installer (28 Dec 2026)

We built the coming installer, Vibecode3D Setup 0.9.3, from a fresh GitHub download and tried it: every one of its 66 titles starts, draws and closes, and the five tools open. Two small faults came out of it, and both are fixed in the source. The installer gets built again with them, and is tried on a second PC before anyone can download it.

- **Comfy Games, "Make a new one"** left Python's cache files in the program's folder, and the uninstaller did not take them away. Now none are written ([LIB_COMFY](https://github.com/OXTBox/LIB_COMFY), [ticket 0114](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0114_make_a_new_one_leaves_python_cache.md)).
- **The AI port** refused an expression sent to `/eval` with a line end after it. Now it takes it ([LIB_MCP](https://github.com/OXTBox/LIB_MCP), [ticket 0115](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0115_ai_port_eval_line_end.md)).

**Also changed**
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): the two tickets.
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): the Priority Tube follows.
