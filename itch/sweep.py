#!/usr/bin/env python3
"""sweep.py: start every game (or tool) of an unzipped download as its real .exe, a few at a time; ask each over the AI port
how it is, take a picture of its own window, quit it.

    python3 -I sweep.py FOLDER play|bench|tool [--jobs 6] [--only A,B]     (FOLDER on a Windows drive, /mnt/v/...)

One line each in FOLDER/../sweep_<mode>/results.tsv. Set the owner's Documents game folders aside first: the games write there. The program opens the
port only where the user has the AI port on: Documents/My Games/Vibecode3D/Config/ai_port.txt must say on<tab>true for the sweep."""
import argparse, concurrent.futures as cf, itertools, os, re, subprocess, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("folder"); ap.add_argument("mode"); ap.add_argument("--jobs", type=int, default=6); ap.add_argument("--only", default="")
a = ap.parse_args()
F = Path(a.folder); exe = next(F.glob("*.exe"))
out = F.parent / ("sweep_%s_%s" % (exe.stem, a.mode)); out.mkdir(exist_ok=True)
win = lambda p: re.sub(r"^/mnt/(\w)/", lambda m: m.group(1).upper() + ":/", str(p))
if a.mode == "tool":
    names = [l.split("\t")[1] for l in (F / "projects/LIB_DEV/livecode/browser_tools.txt").read_text().splitlines() if l and l[0] != "#" and (F / "projects" / l.split("\t")[1]).exists()]
else:
    names = sorted(p.name[16:-15] for p in (F / "projects/LIB_GAMES/Vibecode3D_Games").glob("Vibecode3D_Play_*.livecodescript"))
if a.only:
    names = [n for n in names if any(o in n for o in a.only.split(","))]
ports = itertools.count(8810)
jobs = [(n, next(ports)) for n in names]


def ask(port, route, body=None):
    try:
        tok = Path("/mnt/c/LIB_MCP/devtoken_%d.txt" % port).read_text().split()[0]
    except (OSError, IndexError):
        return ""
    cmd = ["/mnt/c/Windows/System32/curl.exe", "-s", "-m", "15", "-H", "X-Token: " + tok, "http://127.0.0.1:%d%s" % (port, route)]
    if body:
        cmd += ["--data-binary", body]
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace").stdout.strip().replace("\r", "")


def owner(port):
    """the Windows process listening on a port of ours"""
    for l in subprocess.run(["netstat.exe", "-ano", "-p", "tcp"], capture_output=True, text=True, errors="replace").stdout.splitlines():
        w = l.split()
        if len(w) == 5 and w[3] == "LISTENING" and w[1].endswith(":%d" % port):
            return w[4]
    return ""


def one(job):
    name, port = job
    t0 = time.time()
    p = subprocess.Popen([str(exe), a.mode, name, str(port)], cwd=F, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(2)
        while time.time() - t0 < 30 and not ask(port, "/ping").startswith("OK"):
            time.sleep(0.4)
        if time.time() - t0 >= 30:
            return name, "NO ANSWER in 30 s (a dialog?)", ""
        ask(port, "/run?in=server", "global gNoMouse\nput true into gNoMouse\nset the lockCursor to false")
        time.sleep(3)
        shot = "%s/%s.png" % (win(out), re.sub(r"\W", "_", name))
        said = ask(port, "/snap?file=" + shot)
        seen = ask(port, "/eval?in=server", 'the openStacks & "|" & (field "info" of stack "xt3dTestBenchLibMCP")' if a.mode == "bench" else "the openStacks")
        return name, "ok" if said.startswith("OK") else "SNAP: " + said, " ".join(seen.split())[:200]
    finally:
        t1 = time.time()
        said = ask(port, "/run?in=server", 'send "quit" to me in 50 milliseconds')
        try:
            p.wait(6)
        except subprocess.TimeoutExpired:
            # killing p here would only end WSL's side of it and leave the Windows program running
            pid = owner(port)
            print("   %s: still there %.0f s after quit (answer [%s]); ending process %s" % (name, time.time() - t1, said, pid), flush=True)
            if pid:
                subprocess.run(["taskkill.exe", "/F", "/PID", pid], capture_output=True)
        Path("/mnt/c/LIB_MCP/devtoken_%d.txt" % port).unlink(missing_ok=True)


err = Path("/mnt/c/LIB_MCP/livecode_errors.txt"); size = err.stat().st_size if err.exists() else 0
t = time.time()
with cf.ThreadPoolExecutor(a.jobs) as ex:
    res = list(ex.map(one, jobs))
(out / "results.tsv").write_text("".join("\t".join(r) + "\n" for r in res))
new = err.read_bytes()[size:].decode("utf-8", "replace") if err.exists() else ""
blocks = [b for b in new.split("==== ") if b.strip() and "dev server started" not in b.split("\n")[0]]
(out / "errors.txt").write_text("==== ".join(blocks))
print("%d of %d ok, %.0f s, %d script errors" % (sum(r[1] == "ok" for r in res), len(res), time.time() - t, len(blocks)))
for r in res:
    if r[1] != "ok" or "not" in r[2] or "NOT" in r[2]:
        print("  ", *r)
