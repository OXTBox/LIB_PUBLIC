param([int]$p,[string]$how)
$env:LIB=""
Add-Type @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class W { public delegate bool CB(IntPtr h, IntPtr l);
[DllImport("user32.dll")] public static extern bool EnumWindows(CB c, IntPtr l);
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
[DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
[DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
[StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; }
[DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
[DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
public static List<string> Go(uint pid){ var o=new List<string>(); EnumWindows((h,l)=>{ uint q; GetWindowThreadProcessId(h,out q); if(q==pid&&IsWindowVisible(h)){ var s=new StringBuilder(300); GetWindowText(h,s,300); R r; GetWindowRect(h,out r); o.Add(h+"|"+(r.r-r.l)+"x"+(r.b-r.t)+"|"+s);} return true;},IntPtr.Zero); return o; } }
"@
foreach($x in [W]::Go($p)){ $h=[IntPtr][int64]($x.Split("|")[0]); if($how -eq "key"){ [void][W]::PostMessage($h,0x100,[IntPtr]13,[IntPtr]0x1C0001); [void][W]::PostMessage($h,0x101,[IntPtr]13,[IntPtr]0xC01C0001) } else { [void][W]::PostMessage($h,0x10,[IntPtr]0,[IntPtr]0) }; $x }
