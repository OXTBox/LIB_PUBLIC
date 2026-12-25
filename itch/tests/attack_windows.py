"""attack_windows.py: the real programs on Windows, given things they must refuse. A planted script writes RAN.txt if it ever runs.
    python3 -I attack_windows.py      (the three unzipped downloads in V:/itch_test; copy evil.livecodescript and wins.ps1 into V:/itch_test/attack_try)
25 Dec 2026: the old Script_Launcher programs ran it (renamed, and by file); the new ones never. RAN must be False, and a window (the message) seen."""
import subprocess,time,shutil,re,sys
from pathlib import Path
T=Path('/mnt/v/itch_test/attack_try'); RAN=T/'RAN.txt'
R=Path('/mnt/v/itch_test')
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
def pids(name):
    o=subprocess.run(['tasklist.exe','/fo','csv','/nh'],capture_output=True,text=True,errors='replace').stdout
    return {l.split('","')[1] for l in o.splitlines() if l.lower().startswith('"'+name.lower()+'"')}
def run(folder,exe,args,wait=5):
    RAN.unlink(missing_ok=True)
    before=pids(exe)
    p=subprocess.Popen([str(R/folder/exe),*args],cwd=R/folder,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(wait)
    new=pids(exe)-before; w='(ended)'
    for q in new:
        w=subprocess.run([PS,'-NoProfile','-ExecutionPolicy','Bypass','-File','V:\\itch_test\\attack_try\\wins.ps1',q],capture_output=True,text=True,errors='replace').stdout.strip().replace('\r','').replace('\n',' ; ')
        subprocess.run(['taskkill.exe','/F','/PID',q],capture_output=True)
    p.wait()
    print('%-22s %-46s RAN=%s windows: %s'%(exe,' '.join(args)[:46],RAN.exists(),w),flush=True)
V='Vibecode3D-0.9'; E='Energy_Editor-0.9'; Y='raylib-xtalk-games-0.2.1'
evil='V:\\itch_test\\attack_try\\evil.livecodescript'
run(V,'Vibecode3D.exe',[]); run(E,'Energy_Editor.exe',[]); run(Y,'raylib-xtalk-games.exe',[])
shutil.copy(T/'evil.livecodescript',R/V/'Evil.livecodescript'); shutil.copy(R/V/'Vibecode3D.exe',R/V/'Evil.exe')
run(V,'Evil.exe',[])
(R/V/'Evil.exe').unlink(); 
for a in ([evil],[evil,'play','Canyon'],['Evil'],['Evil.livecodescript'],['play','../x'],['play','..\\..\\..\\attack_try\\evil'],['tool','../../x'],['tool','../../attack_try/evil.livecodescript'],['tool',evil],['tool','LIB_DEV/livecode/GAME_Browser.livecode'],['comfy','C:/x'],['comfy',evil],['comfy','NoSuch'],['play','NoSuch'],['bench','Canyon'],['format','x'],['-ui',evil],['play','Canyon','80'],['tool']):
    run(V,'Vibecode3D.exe',a)
(R/V/'Evil.livecodescript').unlink()
run(E,'Energy_Editor.exe',[evil]); run(E,'Energy_Editor.exe',['play','Canyon']); run(Y,'raylib-xtalk-games.exe',[evil]); run(Y,'raylib-xtalk-games.exe',['bench','../x'])
