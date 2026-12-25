"""close_windows.py: each kind of window opened and closed ten times; every exit code must be 0 (ISSUES 0110). Set up as attack_windows.py, with closew.ps1."""
import subprocess,time,shutil
from pathlib import Path
import importlib.util
R=Path('/mnt/v/itch_test')
R_FILES=('evil.livecodescript','wins.ps1','closew.ps1')
(R/'attack_try').mkdir(exist_ok=True)
for f in R_FILES: shutil.copy(Path(__file__).parent/f,R/'attack_try'/f); PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
def pids(name):
    o=subprocess.run(['tasklist.exe','/fo','csv','/nh'],capture_output=True,text=True,errors='replace').stdout
    return {l.split('","')[1] for l in o.splitlines() if l.lower().startswith('"'+name.lower()+'"')}
def one(folder,exe,args,how='close'):
    b=pids(exe); p=subprocess.Popen([str(R/folder/exe),*args],cwd=R/folder,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(5); q=(pids(exe)-b or {''}).pop()
    if not q: return 'ended early %s'%p.wait()
    w=subprocess.run([PS,'-NoProfile','-ExecutionPolicy','Bypass','-File','V:\\itch_test\\attack_try\\closew.ps1',q,how],capture_output=True,text=True,errors='replace').stdout.strip()[:60]
    try: return p.wait(10)
    except subprocess.TimeoutExpired:
        subprocess.run(['taskkill.exe','/F','/PID',q],capture_output=True); p.wait(); return 'STAYED ['+w+']'
V,E,Y,X=[max(x.name for x in R.glob(n+'-*') if x.is_dir()) for n in ('Vibecode3D','Energy_Editor','raylib-xtalk-games','raylib-xtalk-examples')]      # the newest of each
alone=R/'attack_try/alone'; alone.mkdir(exist_ok=True); shutil.copy(R/V/'Vibecode3D.exe',alone/'Vibecode3D.exe')
import concurrent.futures as cf
print('message, Enter:',one(V,'Vibecode3D.exe',['play','../x'],'key'),' alone, Enter:',one('attack_try/alone','Vibecode3D.exe',[],'key'),flush=True)
for f,x,a in ((V,'Vibecode3D.exe',[]),(V,'Vibecode3D.exe',['play','Canyon']),(V,'Vibecode3D.exe',['comfy','ComfyPhoton1']),(V,'Vibecode3D.exe',['tool','LIB_BIT/editor/BitEditor.livecode']),(E,'Energy_Editor.exe',[]),(Y,'raylib-xtalk-games.exe',['bench','Canyon']),(X,'raylib-xtalk-examples.exe',[])):
    print(x,*a,[one(f,x,a) for _ in range(10)],flush=True)
