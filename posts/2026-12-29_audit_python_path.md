# Audit also says where Python is (29 Dec 2026)

Audit is the tool in the Vibecode3D Library that collects facts about a computer in one text file, for a test PC where something goes wrong.

**Python Path** is its tenth property. It lists every `python`, `python3` and `py` that Windows finds by name, each with its place and version, then what the `py` launcher knows and which Python it would pick, and `PYTHONPATH` if it is set. It starts no Python: on some computers that opens the Store or begins an install.

**New properties show up by themselves.** Audit remembers your two lists. With lists saved by an older Audit, a property that came later would never have been seen. Now it joins the Property List. A line you took out stays out.

**Tried** in the installed program on one PC with Windows 10, and Audit's own tests pass on both engines. The full run of all our tests was not repeated for this change. There is still no installer to download.

**Changed**
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV): `Audit/`, `tests/t_audit.txt`.
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): its test expects ten scripts.
