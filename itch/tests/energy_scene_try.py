r"""energy_scene_try.py: the SCENE tab in the real Energy_Editor.exe, from a copy (V:\itch_test\try_0.9.2) whose launcher script clicks by itself and
writes result_1.txt / result_2.txt. Needs attack_try/closew.ps1 (close_windows.py puts it there) and no other Energy Editor open.
It saves a scene (zz_try) and poses.txt in Documents/Data/Emitters/Scenes, as a user would, and takes exactly the files it made away again at the end."""
import shutil,subprocess,time,sys,hashlib,glob
from pathlib import Path
R=Path('/mnt/v/itch_test'); T=R/'try_0.9.2'; SRC=R/'Energy_Editor-0.9.2'
U=Path(glob.glob('/mnt/c/Users/*/Documents/Data/Emitters')[0])
snap=lambda:{str(f.relative_to(U)):hashlib.md5(f.read_bytes()).hexdigest() for f in U.rglob('*') if f.is_file()}
HARNESS=r'''
local sN, sOut, sClock
command TT.Log pT
   put pT & cr after sOut
   put sOut into URL ("binfile:" & TT.Root() & "/result_@RUN@.txt")
end TT.Log
function TT.Root
   local t
   put the effective filename of me into t
   set the itemDelimiter to "/"
   delete the last item of t
   return t
end TT.Root
on errorDialog pE
   TT.Log "SCRIPT ERROR" && line 1 to 6 of pE
end errorDialog
command TT.Click pC
   local tC, i
   repeat with i = 1 to the number of controls of card "Editor" of stack kEditor
      if the short name of control i of card "Editor" of stack kEditor is pC then put the long id of control i of card "Editor" of stack kEditor into tC
   end repeat
   send "mouseUp" to tC
end TT.Click
command TT.Pic pName
   local tF
   put TT.Root() & "/" & pName & ".png" into tF
   export snapshot from card "Editor" of stack kEditor to file tF as PNG
end TT.Pic
function TT.Txt pF
   return the text of field pF of card "Editor" of stack kEditor
end TT.Txt
command TT.Answer pText
   local i, tInfo
   TT.Log "stacks:" && replaceText(the openStacks, cr, " / ") && "mode" && the mode of stack "Ask Dialog" && "cards" && the number of cards of stack "Ask Dialog"
   repeat with i = 1 to the number of controls of card 1 of stack "Ask Dialog"
      put the name of control i of card 1 of stack "Ask Dialog" && the rect of control i of card 1 of stack "Ask Dialog" & "; " after tInfo
   end repeat
   TT.Log "ask window:" && tInfo
   if pText is not empty then set the text of field id 1119 of card 1 of stack "Ask Dialog" to pText
   TT.Log "question:" && the text of field id 1006 of card 1 of stack "Ask Dialog" && "answer:" && the text of field id 1119 of card 1 of stack "Ask Dialog"
   send "mouseUp" to button "OK" of card 1 of stack "Ask Dialog"
end TT.Answer
command TT.Go
   local tE
   try
      TT.Step
   catch tE
      TT.Log "STEP" && sN && "ERROR" && line 1 to 5 of tE
   end try
end TT.Go
command TT.Next pMS
   send "TT.Go" to me in pMS milliseconds
end TT.Next
command TT.Step
   add 1 to sN
   switch sN
      case 1
         TT.Log "version" && the version && the environment && the effective filename of stack kEditor
         TT.Click "Mode_SCENE"
         TT.Next 700
         break
@STEPS@
   end switch
end TT.Step
'''
STEPS1=r'''
      case 2
         TT.Log "scenes [" & TT.Txt("Sc_List") & "] poses" && the number of lines of TT.Txt("Sc_Poses")
         TT.Click "Sc_Play"
         put the milliseconds into sClock
         TT.Next 9000
         break
      case 3
         TT.Log "after 9 s of playing, clock" && TT.Txt("Sc_Clock") && "real ms" && the milliseconds - sClock && "budget" && TT.Txt("Budget")
         TT.Pic "play_9s"
         TT.Next 10800
         break
      case 4
         TT.Log "clock" && TT.Txt("Sc_Clock") && "real ms" && the milliseconds - sClock
         TT.Pic "play_20s"
         TT.Next 7000
         break
      case 5
         TT.Log "at the end, clock" && TT.Txt("Sc_Clock") && "status" && TT.Txt("Status")
         send "TT.Answer" && quote & "zz try" & quote to me in 1200 milliseconds
         TT.Next 2600
         TT.Click "Sc_New"
         break
      case 6
         TT.Log "scenes now [" & TT.Txt("Sc_List") & "]"
         get TT.Txt("Sc_Cues")
         replace "hello!" with "changed by me" in it
         set the text of field "Sc_Cues" of card "Editor" of stack kEditor to it
         TT.Click "Sc_Save"
         TT.Log "save:" && TT.Txt("Status")
         TT.Click "Sc_Play"
         TT.Next 4500
         break
      case 7
         TT.Log "my scene plays, clock" && TT.Txt("Sc_Clock")
         TT.Pic "mine"
         send "TT.Answer" && quote & "zz_pose" & quote to me in 1200 milliseconds
         TT.Next 2600
         TT.Click "Sc_PoseNew"
         break
      case 8
         TT.Click "Sc_PoseSave"
         TT.Log "poses" && the number of lines of TT.Txt("Sc_Poses") && "save:" && TT.Txt("Status")
         TT.Click "Mode_POWERS"
         TT.Next 600
         break
      case 9
         TT.Log "back at POWERS, list" && the number of lines of TT.Txt("PowerList") && "first" && line 1 to 3 of TT.Txt("PowerList")
         TT.Pic "powers"
         TT.Log "DONE"
         break
'''
STEPS2=r'''
      case 2
         TT.Log "scenes [" & TT.Txt("Sc_List") & "] zz_pose there:" && (lineOffset("zz_pose", TT.Txt("Sc_Poses")) > 0)
         TT.Log "DONE"
         break
'''
def fix(s): return s.replace('""e&"','" & quote & "').replace('""e','" & quote')
exe=T/'Energy_Editor.exe'
before=snap(); folders0={str(p) for p in U.rglob('*') if p.is_dir()}
if T.exists(): shutil.rmtree(T)
shutil.copytree(SRC,T)
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'; TL='/mnt/c/Windows/System32/tasklist.exe'
import re
def pids():
    o=subprocess.run([TL,'/fo','csv','/nh'],capture_output=True,text=True,errors='replace').stdout
    return {l.split('","')[1] for l in o.splitlines() if l.lower().startswith('"energy_editor')}
base=(SRC/'Energy_Editor.livecodescript').read_text()
assert not pids(),'an Energy Editor is running'
for run,steps in (('1',STEPS1),('2',STEPS2)):
    s=base.replace('end Kit.Go','   send "TT.Go" to me in 2500 milliseconds\nend Kit.Go',1)+fix(HARNESS.replace('@STEPS@',steps).replace('@RUN@',run))
    (T/'Energy_Editor.livecodescript').write_text(s)
    p=subprocess.Popen([str(exe)],cwd=T,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    f=T/f'result_{run}.txt'; t0=time.time(); 
    while time.time()-t0<75 and not(f.exists() and 'DONE' in f.read_text(errors='replace')): time.sleep(1)
    print('--- run',run,round(time.time()-t0),'s'); print(f.read_text(errors='replace') if f.exists() else 'NO RESULT')
    for q in pids():
        w=subprocess.run([PS,'-NoProfile','-ExecutionPolicy','Bypass','-File','V:\\itch_test\\attack_try\\closew.ps1',q,'close'],capture_output=True,text=True,errors='replace').stdout; print('closing',w.strip())
    try: print('exit code',p.wait(12))
    except subprocess.TimeoutExpired:
        for q in pids(): print('STAYED, stopping mine',subprocess.run(['/mnt/c/Windows/System32/taskkill.exe','/F','/PID',q],capture_output=True,text=True,errors='replace').stdout)
after=snap()
new=[k for k in after if k not in before]; print('new files',new,'changed',[k for k in before if after.get(k)!=before[k]])
for k in new:      # only what this run made; a file that was there before stays
    (U/k).unlink()
for d in sorted((x for x in U.rglob('*') if x.is_dir() and str(x) not in folders0),reverse=True):
    if not any(d.iterdir()): d.rmdir()
if T.exists(): shutil.rmtree(T)
print('taken away again:',new)
