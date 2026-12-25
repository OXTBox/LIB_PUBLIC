#!/usr/bin/env python3
"""make_itch.py: build the itch.io downloads (plan: ../ITCH_DOWNLOADS_PLAN.md).

    python3 -I make_itch.py vibecode3d|raylib|energy [--out FOLDER] [--ref BRANCH]

Every file comes out of git (git archive), never from the working folders: main (master for the bridge), or --ref (one or more
branches, a comma between) where a project has one of them. Files named in KEEP / DROP; the owner's own folder address is swapped for one of the same length
that does not exist (same length: it also stands inside stack files). Stops when a file still names the owner's PC.
The program is our own Itch_Program.exe (program/README.md) under each download's name: it opens our one script and no file
it is given. raylib's extension comes from the published raylib-xtalk zip.
"""
import argparse, io, os, re, shutil, subprocess, sys, tarfile, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = HERE.parent.parent
BRIDGE = "xt3D_Raylib_Livecode_Bridge"
PROGRAM = HERE / "program/build/Itch_Program.exe"      # not in git: program/README.md says how to build it
RAYLIB_ZIP = P / BRIDGE / "dist/raylib-xtalk-0.2.1-win64.zip"
EDITIONS = {
    "vibecode3d": dict(name="Vibecode3D", zip="Vibecode3D-0.9", bench="false"),
    "raylib": dict(name="raylib-xtalk-games", zip="raylib-xtalk-games-0.2.1", bench="true"),
    "energy": dict(name="Energy_Editor", zip="Energy_Editor-0.9", bench="false", launcher="launcher_energy.livecodescript", credits="CREDITS_energy.txt",
                   keep={"LIB_EMITTERS": [""], "LIB_POWERBAR": [""], "LIB_DATA": ["livecode/", "LICENSE", "README.md"],
                         "LIB_ig3d": ["livecode/lib_console.", "livecode/lib_suggest.", "LICENSE"], "LIB_MCP": ["livecode/", "python/", "LICENSE", "README.md"]}, drop=r"(^|/)(PLAN|NEXT)\.md$"),
}
# project: the parts that go in ("" = all of it)
KEEP = {
    "LIB_GAMES": [""], "LIB_SCREENS": [""], "LIB_AUDIO": [""], "LIB_BIT": [""], "LIB_CONFIG": [""], "LIB_DATA": [""],
    "LIB_EMITTERS": [""], "LIB_FACE": [""], "LIB_FONT": [""], "LIB_INPUT": [""], "LIB_LOADING_SCREEN": [""], "LIB_MAP": [""],
    "LIB_MENU": [""], "LIB_POWERBAR": [""], "LIB_RAYCAST": [""], "LIB_THEME": [""], "LIB_UNICODE": [""], "LIB_GENERICA": [""],
    "LIB_HELP": [""],
    "LIB_SFX": ["kit/", "livecode/", "LICENSE", "README.md"], "LIB_USERS": ["livecode/", "LICENSE"], "LIB_ig3d": ["livecode/", "ENGINE_CONTRACT.md", "LICENSE"],
    "LIB_COMFY": [""], "LIB_EDITOR": ["examples/", "maps/", "entity_editor/", "livecode/", "LICENSE", "README.md"],
    "LIB_GIF": ["tags/", "LICENSE"],
    "LIB_MOCAP": ["livecode/", "library/", "LICENSE", "README.md"],
    "LIB_MCP": ["livecode/", "assets/", "python/", "LICENSE", "README.md"],
    "LIB_DEV": ["livecode/game_", "livecode/GAME_Browser.livecode", "livecode/browser_tools.txt", "livecode/FOR_AI.md", "VectorMap/", "LICENSE"],
    "Vibecode3D": ["livecode/VIBECODE3D_LIB_MCP_11_11_2026_647PM.livecodescript",
                   "LiveCode_Claude_Kit/", "LIB_MCP_attach.livecodescript", "LICENSE", "README.md"],
    BRIDGE: ["testbench/vibe_engine_xt3d.livecodescript", "LICENSE"],
}
BENCH_KEEP = {BRIDGE: ["testbench/", "LICENSE", "README.md"], "LIB_SHADERS": [""]}
DROP = re.compile(r"(^|/)(tests?|__pycache__|\.git[a-z]*|screens|\.claude|input|Archive|Previous_Handoffs)(/|$)|\.(exe|gif|mp4|lnk|bat)$|"
                  r"iGame3D_XT|igame3D_2008|HANDOFF|(^|/)CLAUDE\.md$|Simple_Test|_Launcher\.livecode$|uDead_CullTest|Vibecode3D_Play_demo|:Zone", re.I)
# the motion clips our games use, and no others (the owner, 16 Nov)
CLIPS = {"Animazoo_Jumping_-_Hopping", "Animazoo_Running_-_Jog", "Animazoo_gangster_walk", "Animazoo_hands_on_hips", "Animazoo_talking_gesturing",
         "Animazoo_walking_waving", "Harold_Lloyd_Safety_Last_1923", "iGame3D_reachhigh", "iGame3D_throwtoss1", "iGame3D_underHandThrow", "proc_walk"}
OWN = re.compile(rb"(//|\\\\)(wsl\$|wsl\.localhost)([/\\])Ubuntu([/\\])home([/\\])igame3d", re.I)
HOME = re.compile(rb"/home/igame3d", re.I)
LEAK = re.compile(rb"igame3d(?!_?(xt|XT|2008|_|\.| |3d))[/\\]projects|home[/\\]igame3d|igame3d[a-z]{4}\b|@gmail|FOR (OWNER|BILL)", re.I)


def same_length(m, start=b"C:/none"):
    t = m.group(0)
    sep = b"\\" if t.startswith(b"\\") else b"/"
    return (b"C:" + sep + b"no_such_folder_" + b"_" * 99)[:len(t)]


def clean(data, is_stack):
    data = OWN.sub(same_length, data)
    data = HOME.sub(lambda m: b"/no_such_dir_"[:len(m.group(0))].ljust(len(m.group(0)), b"_"), data)
    if is_stack:      # the same length, or the stack file breaks
        data = data.replace(b"FOR OWNER | ", b"Vibecode3D: ").replace(b"FOR BILL ", b"FOR YOU: ")
    else:
        data = re.sub(rb'"FOR (OWNER|BILL) ?\|" *&& *', b"", data)
        data = re.sub(rb"FOR (OWNER|BILL) ?\| ?", b"", data)
        data = re.sub(rb"FOR (OWNER|BILL)\b", b"FOR YOU", data)
    return data


def files_of(repo, ref):
    git = ["git", "-C", str(P / repo)]
    names = subprocess.run(git + ["branch", "--format=%(refname:short)"], capture_output=True, text=True, check=True).stdout.split()
    use = next((r for r in ref.split(",") if r in names), "master" if repo == BRIDGE else "main")
    raw = subprocess.run(git + ["archive", use], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        for m in tar:
            if m.isfile():
                yield m.name, tar.extractfile(m).read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edition", choices=EDITIONS)
    ap.add_argument("--out", default=str(HERE / "dist"))
    ap.add_argument("--ref", default="")
    a = ap.parse_args()
    if not PROGRAM.exists():
        sys.exit("STOP: no %s (see program/README.md)" % PROGRAM)
    ed = EDITIONS[a.edition]
    exe = ed["name"] + ".exe"
    root = Path(a.out) / ed["zip"]
    if root.exists():
        for f in root.iterdir():      # the folder itself may be open in Explorer; a file in use stops the build
            shutil.rmtree(f) if f.is_dir() else f.unlink()
    keep = ed.get("keep") or {**KEEP, **(BENCH_KEEP if a.edition == "raylib" else {})}
    leaks, count = [], 0

    def put(rel, data):
        nonlocal count
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        count += 1
        if not rel.endswith((".exe", ".dll")):
            for m in LEAK.finditer(data):
                leaks.append("%s: %s" % (rel, data[max(0, m.start() - 30):m.end() + 30]))

    for repo, parts in keep.items():
        for name, data in files_of(repo, a.ref):
            if DROP.search(name) or not any(name.startswith(x) for x in parts):
                continue
            if ed.get("drop") and re.search(ed["drop"], name):
                continue
            if repo == "LIB_MOCAP" and name.startswith("library/") and name.count("/") > 1 and name.split("/")[1] not in CLIPS:
                continue
            put("projects/%s/%s" % (repo, name), clean(data, name.endswith((".livecode", ".oxtstack", ".rev"))))
    if a.edition == "raylib":
        z = zipfile.ZipFile(RAYLIB_ZIP)
        for n in z.namelist():
            short = n.split("/", 1)[1]
            if short.startswith("LICENSE_"):
                put("projects/%s/%s" % (BRIDGE, short), z.read(n))
            if short.endswith(".lce"):
                put("projects/%s/extension/%s" % (BRIDGE, short.split("/")[-1]), z.read(n))
                lce = zipfile.ZipFile(io.BytesIO(z.read(n)))
                for i in lce.namelist():
                    if not i.endswith("/"):
                        put("projects/%s/extension/%s" % (BRIDGE, i), lce.read(i))
    shutil.copyfile(PROGRAM, root / exe)

    def text(src):
        t = (HERE / src).read_text(encoding="utf-8")
        return t.replace("@NAME@", ed["name"]).replace("@EXE@", exe).replace("@BENCH@", ed["bench"]).encode()
    put(ed["name"] + ".livecodescript", text(ed.get("launcher", "launcher.livecodescript")))
    for src, dst in (("START_HERE_%s.txt" % a.edition, "START_HERE.txt"), (ed.get("credits", "CREDITS.txt"), "CREDITS.txt")):
        put(dst, text(src).replace(b"\n", b"\r\n"))
    put("projects/ask_dialog.livecodescript", (HERE / "ask_dialog.livecodescript").read_bytes())
    put("LICENSE.txt", (P / "LIB_DEV/LICENSE").read_bytes())
    if leaks:
        print("STOP: these still name the owner's PC:\n" + "\n".join(leaks[:60]), "\n", len(leaks))
        return 1
    out = root.parent / (root.name + ".zip")
    out.unlink(missing_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(root.rglob("*")):
            if f.is_file():
                z.write(f, "%s/%s" % (root.name, f.relative_to(root)))
    print("%s: %d files, %.1f MB, zip %.1f MB" % (out, count, sum(f.stat().st_size for f in root.rglob("*") if f.is_file()) / 1e6, out.stat().st_size / 1e6))


if __name__ == "__main__":
    sys.exit(main())
