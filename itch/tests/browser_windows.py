"""browser_windows.py: games, tools and the bench started from the browser itself, over the AI port (ai_port.txt must say on<tab>true). Set up as attack_windows.py."""
import subprocess,time
from pathlib import Path
R=Path('/mnt/v/itch_test')
def ask(port,route,body=None):
    try: tok=Path('/mnt/c/LIB_MCP/devtoken_%d.txt'%port).read_text().split()[0]
    except Exception: return ''
    c=['/mnt/c/Windows/System32/curl.exe','-s','-m','15','-H','X-Token: '+tok,'http://127.0.0.1:%d%s'%(port,route)]
    if body: c+=['--data-binary',body]
    return subprocess.run(c,capture_output=True,text=True,errors='replace').stdout.strip().replace('\r','')
def wait(port):
    t=time.time()
    while time.time()-t<25:
        if ask(port,'/ping').startswith('OK'): return True
        time.sleep(.5)
    return False
for folder,exe,jobs in ((max(x.name for x in R.glob('Vibecode3D-*') if x.is_dir()),'Vibecode3D.exe',['GB.PlayVibe "Canyon"','GB.StartKit "tool","LIB_BIT/editor/BitEditor.livecode","x"','GB.StartKit "tool","LIB_COMFY/Player/ComfyGames.livecode","x"']),
                        (max(x.name for x in R.glob('raylib-xtalk-games-*') if x.is_dir()),'raylib-xtalk-games.exe',['GB.PlayXt3d "Canyon"','GB.PlayVibe "RockField"'])):
    p=subprocess.Popen([str(R/folder/exe)],cwd=R/folder,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    print(exe,'browser port:',wait(8771))
    for j in jobs:
        ask(8771,'/run',j); ok=wait(8772)
        print('  ',j,'->',ok,ask(8772,'/eval?in=server','the openStacks').replace('\n',' '),flush=True)
        if 'ComfyGames.livecode' in j:
            print('     its Play:',ask(8772,'/run?in=server','put value("CG.LaunchCopy(CG.FileOf(" & quote & "ComfyPhoton1" & quote & "))", stack "ComfyGames") into tW\nreturn "said:" && tW'))
            time.sleep(6)
            o=subprocess.run(['tasklist.exe','/v','/fo','csv','/nh'],capture_output=True,text=True,errors='replace').stdout
            print('     windows:',[l.split('","')[-1] for l in o.splitlines() if l.startswith('"Vibecode3D')])
        ask(8772,'/run?in=server','send "quit" to me in 50 milliseconds'); time.sleep(2)
        Path('/mnt/c/LIB_MCP/devtoken_8772.txt').unlink(missing_ok=True)
    ask(8771,'/run?in=server','send "quit" to me in 50 milliseconds'); print('  browser exit',p.wait(10))
    Path('/mnt/c/LIB_MCP/devtoken_8771.txt').unlink(missing_ok=True)
