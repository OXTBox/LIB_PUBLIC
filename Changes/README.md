# Changes: what went out, and what changed in it

| File | What it is |
|---|---|
| `<Product>_changes.txt` | The change log of one download, newest version on top, one file for all its versions. A copy goes into the zip's `projects` folder |
| `OUTBOUND.tsv` | The registry: a line for every zip, with date, version, size, fingerprint (sha256), and when and where it was posted |
| `built_from/<zip>.txt` | The exact commit of every project in that zip (also inside it, as `BUILT_FROM.txt`) |

raylib-xtalk (the extension) keeps its change log in its own [release notes](https://github.com/OXTBox/raylib-xtalk/releases); its zips are in the registry.

**A new version**
1. Write a new `Version x.y.z   date` block at the top of the product's changes file. That number names the zip and START_HERE; it is written nowhere else.
2. `python3 -I itch/make_itch.py raylib` (or `energy`, `examples`) builds it from the main branches and adds its line here.
   Vibecode3D is the exception: `LIB_INSTALLER/make_setup.py` makes its installer and its zip together and adds both lines, so
   `Vibecode3D_changes.txt` and `Vibecode3D-Setup_changes.txt` get the same number.
3. After the upload: `python3 -I itch/make_itch.py posted <file.zip> <page address>`. From then on that number is closed: the builder refuses to use it again.

A build made with `--ref` (from branches) is for trying only and gets no line.
