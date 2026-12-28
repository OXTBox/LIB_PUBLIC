#!/usr/bin/env python3
"""make_setup.py: make Vibecode3D-Setup-<version>.exe, the installer for plain Windows: no WSL, no Python, no Git on that PC.

    python3 -I make_setup.py --projects FOLDER --program FOLDER --xtsfx FOLDER --out FOLDER [--trial]

--projects  the OXTBox projects as get_everything.bat gives them. Never our own working folders: what is only on our PC would hide.
--program   the folder with "Vibecode3D Library.exe" (../launcher/README.md: Build)
--xtsfx     the sound maker's extension folder (LIB_SFX/build.bat with XTSFX_WORK on a new folder)
--trial     no line in ../Changes/OUTBOUND.tsv

vibeinstall.py lays out the install in a new folder under --out; this cleans it (our PC's folder names, motion clips no game uses: the
rules of ../itch/make_itch.py), stops when anything still names our PC, packs it, and compiles windows/Setup.cs around it with the
C# compiler that is part of Windows. The version is the first "Version" line of ../Changes/Vibecode3D-Setup_changes.txt.
"""
import argparse, datetime, hashlib, os, shutil, subprocess, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT = "Vibecode3D-Setup"
SKIP = {"_simulated_registry.reg", "uninstall.log", "install.txt", "data_root.txt", "Vibecode3D Library.exe"}
BINARY = (".exe", ".dll", ".wav", ".ogg", ".mp3", ".png", ".jpg", ".gif", ".lcm")
CSC = "/mnt/c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe"


def win(p):
    return subprocess.run(["wslpath", "-w", str(p)], capture_output=True, text=True, check=True).stdout.strip()


def compile_cs(source, out, *resources):
    refs = ["System.dll", "System.Core.dll", "System.Drawing.dll", "System.Windows.Forms.dll", "System.IO.Compression.dll"]
    r = subprocess.run([CSC, "/nologo", "/target:winexe", "/platform:x64", "/optimize+", "/warnaserror+", "/nowarn:1668", "/out:" + win(out),
                        "/win32manifest:" + win(source.parent / "app.manifest"), *["/r:" + x for x in refs],
                        *["/resource:%s,%s" % (win(f), n) for f, n in resources], win(source)], capture_output=True, text=True, cwd="/mnt/c")
    if r.returncode or not out.exists():
        sys.exit("STOP: the C# compiler said:\n" + r.stdout + r.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ("projects", "program", "xtsfx", "out"):
        ap.add_argument("--" + a, required=True, type=Path)
    ap.add_argument("--trial", action="store_true")
    a = ap.parse_args()
    for f in (a.program / "Vibecode3D Library.exe", a.xtsfx / "module.lcm", a.xtsfx / "code/x86_64-win32/xtsfx.dll", a.projects / "LIB_GAMES/.git"):
        if not f.exists():
            sys.exit("STOP: there is no %s" % f)
    os.environ.update(VIBE_PROJECTS=str(a.projects.resolve()), XTSFX_EXT=str(a.xtsfx.resolve()),
                      GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="safe.directory", GIT_CONFIG_VALUE_0="*")
    sys.path[:0] = [str(HERE), str(HERE.parent / "itch")]
    import make_itch as itch
    import vibeinstall as vi
    version = itch.version_of(PRODUCT)
    head, rows = itch.registry()
    if any(r[1] == PRODUCT and r[2] == version and r[6] != "-" for r in rows):
        sys.exit("STOP: %s %s was posted. Write a new Version at the top of Changes/%s_changes.txt." % (PRODUCT, version, PRODUCT))
    a.out.mkdir(parents=True, exist_ok=True)
    work = a.out / ("work_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
    vi.LAUNCHER_DIR = str(a.program.resolve())
    said = []
    vi.print = lambda *x: (said.append(" ".join(map(str, x))), print(*x))      # vibeinstall says what it did not find
    m = vi.Machine(drive=str(work / "drive"))
    vi.install(m)
    missing = [s for s in said if "no " in s.lower() and s.startswith("  ")]
    if missing:
        sys.exit("STOP: not everything was there:\n" + "\n".join(missing))

    files, leaks = {}, []
    top = Path(m.install_dir)
    for f in sorted(top.rglob("*")):
        rel = f.relative_to(top).as_posix()
        if not f.is_file() or rel in SKIP:
            continue
        part = rel.split("LIB_MOCAP/library/")
        if len(part) == 2 and "/" in part[1] and part[1].split("/")[0] not in itch.CLIPS:
            continue
        data = f.read_bytes()
        if not rel.lower().endswith(BINARY):
            data = itch.clean(data, rel.endswith((".livecode", ".oxtstack", ".rev")))
        files[rel] = data
    commits = []
    for d in sorted(a.projects.iterdir()):
        if (d / ".git").exists():
            c = subprocess.run(["git", "-C", str(d), "log", "-1", "--format=%H %cs"], capture_output=True, text=True, check=True).stdout.strip()
            commits.append("%s\t%s" % (d.name, c))
    made_from = "%s %s was made from these projects (https://github.com/OXTBox), each at this commit:\n\n%s\n" % (PRODUCT, version, "\n".join(commits))

    def text(p):
        return p.read_text(encoding="utf-8").replace("@VERSION@", version).replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8")
    files["START_HERE.txt"] = text(HERE / "windows/START_HERE.txt")
    files["CREDITS.txt"] = text(HERE.parent / "itch/CREDITS.txt")
    files["LICENSE.txt"] = (a.projects / "LIB_DEV/LICENSE").read_bytes()
    files["CHANGES.txt"] = text(itch.CHANGES / (PRODUCT + "_changes.txt"))
    files["BUILT_FROM.txt"] = made_from.replace("\n", "\r\n").encode()
    for rel, data in files.items():
        if not rel.lower().endswith((".exe", ".dll")):
            leaks += ["%s: %s" % (rel, data[max(0, x.start() - 30):x.end() + 30]) for x in itch.LEAK.finditer(data)]
    if leaks:
        sys.exit("STOP: these still name our PC:\n" + "\n".join(leaks[:40]) + "\n%d" % len(leaks))

    src = work / "Setup.cs"
    src.write_text((HERE / "windows/Setup.cs").read_text(encoding="utf-8").replace("@VERSION@", version), encoding="utf-8")
    (work / "app.manifest").write_bytes((HERE / "windows/app.manifest").read_bytes())
    compile_cs(src, work / "Uninstall.exe")
    files["Uninstall.exe"] = (work / "Uninstall.exe").read_bytes()
    with zipfile.ZipFile(work / "payload.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in sorted(files):
            z.writestr(rel, files[rel])
    out = a.out / ("%s-%s.exe" % (PRODUCT, version))
    compile_cs(src, out, (work / "payload.zip", "payload.zip"))
    data = out.read_bytes()
    if not a.trial:
        row = [datetime.date.today().isoformat(), PRODUCT, version, out.name, str(len(data)), hashlib.sha256(data).hexdigest(), "-", "-"]
        itch.save(head, [x for x in rows if not (x[1] == PRODUCT and x[2] == version)] + [row])
        (itch.CHANGES / "built_from" / ("%s-%s.txt" % (PRODUCT, version))).write_text(made_from, encoding="utf-8")
    games = sum(1 for r in files if r.startswith("vibeapps/common/") and r.endswith("/game.txt") and r.count("/") == 3) - 1
    shutil.rmtree(work)      # only the .exe stays; a build that stops leaves its work folder to look at
    print("%s: %d titles, %d files, %.1f MB, %.1f MB unpacked" % (out, games, len(files), len(data) / 1e6, sum(map(len, files.values())) / 1e6))


if __name__ == "__main__":
    main()
