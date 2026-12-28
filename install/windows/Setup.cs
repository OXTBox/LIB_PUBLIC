// Vibecode3D Setup and Uninstall for Windows (LIB_PUBLIC/install/windows, 27 Dec 2026, Claude Opus; tube tg-13).
// One source, two programs. With the games inside (resource "payload.zip") it is the installer; without, the uninstaller,
// which the installer puts into the Vibecode3D folder. Built by ../make_setup.py with the C# compiler every Windows 10 and 11
// has (.NET Framework 4), so that compiler's C# 5 is the limit: no $"..." and no ?. here.
//
// What it writes: the chosen folder; a Start Menu folder; a Desktop shortcut if wanted; one Uninstall entry in the registry.
// Nothing else, no network. Games keep saves and settings in Documents and AppData themselves: the uninstaller leaves those.
//
//   Vibecode3D-Setup.exe [/quiet] [/folder "C:\Games\Vibecode3D"] [/nodesktop] [/test "folder"]
//   Uninstall.exe        [/quiet] [/test "folder"]
// /quiet: no window, exit code 0 = done. /test: shortcuts go to that folder and the registry entry under
// HKCU\Software\Vibecode3D_Setup_Test, so a try leaves the PC's own Start Menu, Desktop and program list alone.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Security.Principal;
using System.Text;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;

[assembly: AssemblyTitle("Vibecode3D Setup")]
[assembly: AssemblyProduct("Vibecode3D")]
[assembly: AssemblyCompany("xAction")]
[assembly: AssemblyVersion("@VERSION@.0")]
[assembly: AssemblyFileVersion("@VERSION@.0")]

class Stop : Exception { public Stop(string why) : base(why) { } }      // a plain message for the person

static class Program
{
    public const string Name = "Vibecode3D", Version = "@VERSION@", LogName = "uninstall.log", MarkName = "install.txt";
    public static bool Quiet, NoDesktop;
    public static string Folder = "", Test = "", From = "";

    [STAThread]
    static int Main(string[] args)
    {
        for (int i = 0; i < args.Length; i++)
        {
            string a = args[i].ToLowerInvariant(), next = i + 1 < args.Length ? args[i + 1] : "";
            if (a == "/quiet") Quiet = true;
            else if (a == "/nodesktop") NoDesktop = true;
            else if (a == "/folder") { Folder = next; i++; }
            else if (a == "/test") { Test = next; i++; }
            else if (a == "/from") { From = next; i++; }        // the uninstaller's copy in the temporary folder: where to work
            else return Say("Not understood: " + args[i], 2);
        }
        bool setup = Payload() != null;
        try
        {
            if (Folder != "") Folder = CheckFolder(Folder);
            Application.EnableVisualStyles();
            if (setup)
            {
                if (Folder == "") Folder = Work.Before();
                if (Quiet) { Work.Install(null); return 0; }
                Application.Run(new SetupWindow());
                return SetupWindow.Code;
            }
            return Work.Uninstall();
        }
        catch (Exception e) { return Say(Plain(e), 1); }
    }

    public static string Plain(Exception e)
    {
        if (e is Stop) return e.Message;
        if (e is UnauthorizedAccessException) return "Windows did not allow it: " + e.Message;
        return e.Message;
    }

    public static int Say(string text, int code)
    {
        if (Quiet) Console.Error.WriteLine(text);
        else MessageBox.Show(text, Name, MessageBoxButtons.OK, code == 0 ? MessageBoxIcon.Information : MessageBoxIcon.Warning);
        return code;
    }

    public static Stream Payload() { return Assembly.GetExecutingAssembly().GetManifestResourceStream("payload.zip"); }

    public static bool IsAdmin()
    {
        using (WindowsIdentity id = WindowsIdentity.GetCurrent()) return new WindowsPrincipal(id).IsInRole(WindowsBuiltInRole.Administrator);
    }

    // a full path with a drive, never the top of a drive
    public static string CheckFolder(string f)
    {
        f = f.Trim().Trim('"');
        if (f.Length < 4 || f[1] != ':' || (f[2] != '\\' && f[2] != '/')) throw new Stop("Please give a full folder, such as C:\\Games\\Vibecode3D.");
        try { f = Path.GetFullPath(f).TrimEnd('\\'); }
        catch (Exception) { throw new Stop("Windows cannot use this folder name:\n" + f); }
        if (f.Length < 4) throw new Stop("Please choose a folder, not a whole drive.");
        return f;
    }

    public static string Quote(string s) { return "\"" + s.TrimEnd('\\') + "\""; }
}

static class Work
{
    static string Key { get { return Program.Test != "" ? @"Software\Vibecode3D_Setup_Test" : @"Software\Microsoft\Windows\CurrentVersion\Uninstall\Vibecode3D"; } }

    static RegistryKey Hive(bool all) { return all ? RegistryKey.OpenBaseKey(RegistryHive.LocalMachine, RegistryView.Registry64) : Registry.CurrentUser; }

    // where it is installed already, else Program Files (x86)
    public static string Before()
    {
        foreach (bool all in new bool[] { false, true })
            using (RegistryKey k = Hive(all).OpenSubKey(Key))
            {
                string f = k == null ? null : k.GetValue("InstallLocation") as string;
                if (!string.IsNullOrEmpty(f) && File.Exists(Path.Combine(f, Program.MarkName))) return Program.CheckFolder(f);
            }
        return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), Program.Name);
    }

    // may this account write there? (made and removed: one empty file)
    public static bool CanWrite(string folder)
    {
        string d = folder;
        while (!Directory.Exists(d)) { d = Path.GetDirectoryName(d); if (d == null) throw new Stop("There is no such drive: " + folder); }
        string f = Path.Combine(d, "vibecode3d_" + Guid.NewGuid().ToString("N") + ".tmp");
        try { using (new FileStream(f, FileMode.CreateNew, FileAccess.Write, FileShare.None, 16, FileOptions.DeleteOnClose)) { } return true; }
        catch (UnauthorizedAccessException) { return false; }
    }

    // only an empty folder, or one of ours
    public static void CheckTarget(string folder)
    {
        if (File.Exists(folder)) throw new Stop("This is a file, not a folder:\n" + folder);
        if (!Directory.Exists(folder)) return;
        // ours: installed, or stopped halfway (both files come first); or what an uninstall left of the person's own: only vibeapps
        bool ours = File.Exists(Path.Combine(folder, Program.MarkName)) && File.Exists(Path.Combine(folder, Program.LogName));
        string[] there = Directory.GetFileSystemEntries(folder);
        if (there.Length == 1 && Path.GetFileName(there[0]).Equals("vibeapps", StringComparison.OrdinalIgnoreCase)) ours = true;
        if (!ours && there.Length > 0)
            throw new Stop("This folder has other things in it:\n" + folder + "\n\nPlease choose an empty or a new one.");
    }

    // a file name from the zip or the log -> its place inside folder, or a stop
    static string Inside(string folder, string rel)
    {
        string full = Path.GetFullPath(Path.Combine(folder, rel.Replace('/', '\\')));
        if (!full.StartsWith(folder + "\\", StringComparison.OrdinalIgnoreCase)) throw new Stop("A file name points outside the folder: " + rel);
        return full;
    }

    static bool InUse(string file)
    {
        if (!File.Exists(file)) return false;
        try { using (new FileStream(file, FileMode.Open, FileAccess.ReadWrite, FileShare.None)) { } return false; }
        catch (IOException) { return true; }
    }

    static void CheckClosed(string folder)
    {
        if (InUse(Path.Combine(folder, "Vibecode3D.exe"))) throw new Stop("Vibecode3D is running. Close it and its games, then try again.");
    }

    // the log: a file, a tab, its fingerprint as installed ("" = not known: then it counts as unchanged)
    static Dictionary<string, string> ReadLog(string folder)
    {
        string f = Path.Combine(folder, Program.LogName);
        Dictionary<string, string> d = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        if (File.Exists(f)) foreach (string s in File.ReadAllLines(f, Encoding.UTF8))
            if (s.Trim() != "" && s[0] != '#')             {
                string[] p = s.Split('\t');
                string rel;      // vibeinstall.py's log has full paths: one name for one file, or an update would remove what it just wrote
                try { rel = Inside(folder, p[0].Trim()).Substring(folder.Length + 1); } catch (Exception) { continue; }      // not in this folder: never ours to touch
                d[rel] = p.Length > 1 ? p[1].Trim() : "";
            }
        return d;
    }

    static string Print(string file)
    {
        using (System.Security.Cryptography.SHA256 h = System.Security.Cryptography.SHA256.Create())
        using (FileStream f = File.OpenRead(file)) return BitConverter.ToString(h.ComputeHash(f)).Replace("-", "").Substring(0, 32);
    }

    // did somebody change this file since it was installed?
    static bool Changed(string file, string print) { return print != "" && File.Exists(file) && Print(file) != print; }

    public static void Install(Action<int, string> tell)
    {
        string to = Program.Folder;
        CheckTarget(to);
        CheckClosed(to);
        Directory.CreateDirectory(to);
        Dictionary<string, string> had = ReadLog(to), made = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        // the mark and the log go first: a copy that stops halfway can be installed over, or removed
        using (Stream s = Program.Payload())
        using (ZipArchive z = new ZipArchive(s, ZipArchiveMode.Read))
        {
            List<string> all = new List<string>();
            foreach (ZipArchiveEntry e in z.Entries) if (e.Name != "") { Inside(to, e.FullName); all.Add(e.FullName.Replace('/', '\\')); }
            all.Add(Program.MarkName); all.Add(Program.LogName);
            Dictionary<string, string> both = new Dictionary<string, string>(had, StringComparer.OrdinalIgnoreCase);
            foreach (string a in all) { made[a] = ""; both[a] = ""; }
            // a file somebody changed is kept beside the new one, as <name>.yours
            foreach (string name in new List<string>(both.Keys))
            {
                string f = Inside(to, name);
                if (name == Program.MarkName || name == Program.LogName || !(had.ContainsKey(name) ? Changed(f, had[name]) : File.Exists(f))) continue;
                string keep = f + ".yours"; for (int i = 2; File.Exists(keep); i++) keep = f + ".yours" + i;
                File.Move(f, keep);
            }
            WriteLog(to, both);
            File.WriteAllText(Path.Combine(to, Program.MarkName), "product\t" + Program.Name + "\r\nversion\t" + Program.Version + "\r\ninstalled\t"
                + DateTime.Now.ToString("yyyy-MM-dd HH:mm") + "\r\n", new UTF8Encoding(false));
            int n = 0;
            foreach (ZipArchiveEntry e in z.Entries)
            {
                if (e.Name == "") continue;
                string f = Inside(to, e.FullName);
                Directory.CreateDirectory(Path.GetDirectoryName(f));
                using (Stream a = e.Open()) using (FileStream b = new FileStream(f, FileMode.Create, FileAccess.Write)) a.CopyTo(b);
                made[e.FullName.Replace('/', '\\')] = Print(f);
                n++;
                if (tell != null && n % 8 == 0) tell(n * 100 / z.Entries.Count, e.Name);
            }
            // an update: what the last version had and this one has not
            foreach (string old in had.Keys) if (!made.ContainsKey(old)) Remove(to, Inside(to, old));
            WriteLog(to, made);
        }
        bool admin = Program.IsAdmin() && Program.Test == "";
        string exe = Path.Combine(to, "Vibecode3D.exe"), un = Path.Combine(to, "Uninstall.exe");
        if (!File.Exists(exe)) throw new Stop("Vibecode3D.exe is gone right after it was copied. A virus scanner may have taken it.");
        string menu = MenuFolder(admin);
        Directory.CreateDirectory(menu);
        Shortcut(Path.Combine(menu, "Vibecode3D.lnk"), exe, to);
        Shortcut(Path.Combine(menu, "Uninstall Vibecode3D.lnk"), un, to);
        if (!Program.NoDesktop) Shortcut(Path.Combine(DesktopFolder(admin), "Vibecode3D.lnk"), exe, to);
        using (RegistryKey k = Hive(admin).CreateSubKey(Key))
        {
            k.SetValue("DisplayName", Program.Name); k.SetValue("DisplayVersion", Program.Version); k.SetValue("Publisher", "xAction");
            k.SetValue("DisplayIcon", exe); k.SetValue("InstallLocation", to);
            k.SetValue("UninstallString", Program.Quote(un) + (Program.Test != "" ? " /test " + Program.Quote(Program.Test) : ""));
            k.SetValue("URLInfoAbout", "https://github.com/OXTBox"); k.SetValue("NoModify", 1); k.SetValue("NoRepair", 1);
            k.SetValue("EstimatedSize", (int)(Size(to, made.Keys) / 1024));
        }
        if (tell != null) tell(100, "");
    }

    static long Size(string to, IEnumerable<string> files)
    {
        long n = 0;
        foreach (string f in files) { FileInfo i = new FileInfo(Path.Combine(to, f)); if (i.Exists) n += i.Length; }
        return n;
    }

    static void WriteLog(string to, Dictionary<string, string> files)
    {
        List<string> l = new List<string>(); foreach (KeyValuePair<string, string> f in files) l.Add(f.Key + "\t" + f.Value);
        l.Sort(StringComparer.OrdinalIgnoreCase);
        l.Insert(0, "# The files Vibecode3D Setup put here. Uninstall removes these, unless you changed them, and nothing else.");
        File.WriteAllLines(Path.Combine(to, Program.LogName), l.ToArray(), new UTF8Encoding(false));
    }

    static string MenuFolder(bool all)
    {
        if (Program.Test != "") return Path.Combine(Program.Test, "StartMenu", Program.Name);
        return Path.Combine(Environment.GetFolderPath(all ? Environment.SpecialFolder.CommonPrograms : Environment.SpecialFolder.Programs), Program.Name);
    }

    static string DesktopFolder(bool all)
    {
        string d = Program.Test != "" ? Path.Combine(Program.Test, "Desktop")
            : Environment.GetFolderPath(all ? Environment.SpecialFolder.CommonDesktopDirectory : Environment.SpecialFolder.DesktopDirectory);
        Directory.CreateDirectory(d);
        return d;
    }

    static object Shell() { return Activator.CreateInstance(Type.GetTypeFromProgID("WScript.Shell")); }

    static void Shortcut(string lnk, string target, string dir)
    {
        object sh = Shell();
        object s = sh.GetType().InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, sh, new object[] { lnk });
        Type t = s.GetType();
        t.InvokeMember("TargetPath", BindingFlags.SetProperty, null, s, new object[] { target });
        t.InvokeMember("WorkingDirectory", BindingFlags.SetProperty, null, s, new object[] { dir });
        t.InvokeMember("Save", BindingFlags.InvokeMethod, null, s, null);
    }

    // a shortcut goes only when it still points into this folder
    static void RemoveShortcut(string lnk, string folder)
    {
        if (!File.Exists(lnk)) return;
        object sh = Shell();
        object s = sh.GetType().InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, sh, new object[] { lnk });
        string t = (string)s.GetType().InvokeMember("TargetPath", BindingFlags.GetProperty, null, s, null);
        if (t.StartsWith(folder + "\\", StringComparison.OrdinalIgnoreCase)) File.Delete(lnk);
    }

    // one file, and the folders it leaves empty, up to (not including) top
    static void Remove(string top, string file)
    {
        if (File.Exists(file)) { File.SetAttributes(file, FileAttributes.Normal); File.Delete(file); }
        string d = Path.GetDirectoryName(file);
        while (d.Length > top.Length && Directory.Exists(d) && Directory.GetFileSystemEntries(d).Length == 0) { Directory.Delete(d); d = Path.GetDirectoryName(d); }
    }

    // Uninstall.exe cannot remove itself while it runs: it asks, then a copy in the temporary folder does the work
    public static int Uninstall()
    {
        string me = Assembly.GetExecutingAssembly().Location;
        if (Program.From == "")
        {
            string here = Path.GetDirectoryName(me);
            if (!File.Exists(Path.Combine(here, Program.MarkName)) || !File.Exists(Path.Combine(here, Program.LogName)))
                throw new Stop("There is no Vibecode3D beside this program to remove.");
            if (!Program.Quiet && MessageBox.Show("Remove Vibecode3D from this folder?\n" + here + "\n\nYour saves, settings and anything you added or changed stay.",
                Program.Name, MessageBoxButtons.OKCancel, MessageBoxIcon.Question) != DialogResult.OK) return 0;
            CheckClosed(here);
            string dir = Path.Combine(Path.GetTempPath(), "Vibecode3D_" + Guid.NewGuid().ToString("N"));
            Directory.CreateDirectory(dir);
            string copy = Path.Combine(dir, "Uninstall.exe");
            File.Copy(me, copy);
            ProcessStartInfo p = new ProcessStartInfo(copy, "/from " + Program.Quote(here) + (Program.Quiet ? " /quiet" : "") + (Program.Test != "" ? " /test " + Program.Quote(Program.Test) : ""));
            p.WorkingDirectory = dir; p.UseShellExecute = true;
            if (!CanWrite(here)) p.Verb = "runas";
            Process.Start(p);
            return 0;
        }
        try { return RemoveAll(Program.CheckFolder(Program.From)); }
        finally
        {
            // this copy goes when it has ended
            ProcessStartInfo c = new ProcessStartInfo("cmd.exe", "/c ping -n 3 127.0.0.1 >nul & del /q \"" + me + "\" & rmdir \"" + Path.GetDirectoryName(me) + "\"");
            c.WindowStyle = ProcessWindowStyle.Hidden; c.CreateNoWindow = true; c.UseShellExecute = false; c.WorkingDirectory = Path.GetTempPath();
            Process.Start(c);
        }
    }

    static int RemoveAll(string to)
    {
        if (!File.Exists(Path.Combine(to, Program.MarkName)) || !File.Exists(Path.Combine(to, Program.LogName))) throw new Stop("There is no Vibecode3D in " + to);
        for (int i = 0; i < 50 && InUse(Path.Combine(to, "Uninstall.exe")); i++) Thread.Sleep(100);
        CheckClosed(to);
        Dictionary<string, string> files = ReadLog(to);
        List<string> stuck = new List<string>();
        foreach (string rel in files.Keys)
        {
            if (rel.Equals(Program.LogName, StringComparison.OrdinalIgnoreCase) || rel.Equals(Program.MarkName, StringComparison.OrdinalIgnoreCase)) continue;
            string f = Inside(to, rel);
            try { if (!Changed(f, files[rel])) Remove(to, f); } catch (IOException) { stuck.Add(rel); } catch (UnauthorizedAccessException) { stuck.Add(rel); }
        }
        if (stuck.Count > 0) throw new Stop(stuck.Count + " files are in use and stay, " + stuck[0] + " for one. Close them and uninstall again.");
        foreach (bool all in new bool[] { false, true })
        {
            if (all && (Program.Test != "" || !Program.IsAdmin())) continue;
            string menu = MenuFolder(all);
            RemoveShortcut(Path.Combine(menu, "Vibecode3D.lnk"), to); RemoveShortcut(Path.Combine(menu, "Uninstall Vibecode3D.lnk"), to);
            if (Directory.Exists(menu) && Directory.GetFileSystemEntries(menu).Length == 0) Directory.Delete(menu);
            RemoveShortcut(Path.Combine(DesktopFolder(all), "Vibecode3D.lnk"), to);
            string at = null;
            using (RegistryKey k = Hive(all).OpenSubKey(Key)) if (k != null) at = k.GetValue("InstallLocation") as string;
            if (at != null && at.Equals(to, StringComparison.OrdinalIgnoreCase)) Hive(all).DeleteSubKeyTree(Key, false);
        }
        File.Delete(Path.Combine(to, Program.MarkName)); File.Delete(Path.Combine(to, Program.LogName));
        EmptyFolders(to);
        bool left = Directory.Exists(to);
        if (!Program.Quiet) Program.Say("Vibecode3D is removed." + (left ? "\n\nFiles you added or changed are still in\n" + to : ""), 0);
        return 0;
    }

    static void EmptyFolders(string d)      // empty ones only: Directory.Delete refuses a folder with something in it
    {
        if (!Directory.Exists(d) || (File.GetAttributes(d) & FileAttributes.ReparsePoint) != 0) return;
        foreach (string s in Directory.GetDirectories(d)) EmptyFolders(s);
        if (Directory.GetFileSystemEntries(d).Length == 0) Directory.Delete(d);
    }
}

class SetupWindow : Form
{
    public static int Code = 1;      // 1: closed without installing
    TextBox where; CheckBox desk; Button go, pick; ProgressBar bar; Label say; bool done, busy;

    public SetupWindow()
    {
        Text = "Vibecode3D " + Program.Version + " Setup"; FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false;
        AutoScaleMode = AutoScaleMode.None;      // scaled by hand at the end
        ClientSize = new Size(520, 262); StartPosition = FormStartPosition.CenterScreen; Font = new Font("Segoe UI", 9.75f);
        BackColor = Color.FromArgb(18, 20, 28); ForeColor = Color.FromArgb(225, 230, 235);
        try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch (Exception) { }
        Label t = new Label(); t.Text = "Vibecode3D"; t.Font = new Font("Segoe UI", 20f); t.ForeColor = Color.FromArgb(80, 235, 150); t.SetBounds(20, 12, 480, 42);
        Label i = new Label(); i.Text = "Vector games you can open up, read and change."; i.SetBounds(22, 58, 480, 24);
        Label l = new Label(); l.Text = "Install in"; l.SetBounds(22, 92, 300, 20);
        where = new TextBox(); where.Text = Program.Folder; where.SetBounds(24, 114, 380, 26);
        pick = Make("Browse...", 412, 112, 86); pick.Click += delegate
        {
            using (FolderBrowserDialog d = new FolderBrowserDialog())
            {
                d.Description = "A Vibecode3D folder is made inside the one you choose.";
                if (d.ShowDialog(this) == DialogResult.OK) where.Text = Path.GetFileName(d.SelectedPath) == Program.Name ? d.SelectedPath : Path.Combine(d.SelectedPath, Program.Name);
            }
        };
        desk = new CheckBox(); desk.Text = "Put a shortcut on the Desktop"; desk.Checked = !Program.NoDesktop; desk.SetBounds(24, 148, 400, 26);
        bar = new ProgressBar(); bar.SetBounds(24, 184, 474, 10); bar.Visible = false;
        say = new Label(); say.SetBounds(22, 206, 350, 44);
        go = Make("Install", 398, 212, 100); go.BackColor = Color.FromArgb(40, 140, 90); go.Click += Go; AcceptButton = go;
        Controls.AddRange(new Control[] { t, i, l, where, pick, desk, bar, say, go });
        using (Graphics g = CreateGraphics()) { float f = g.DpiX / 96f; if (f != 1f) Scale(new SizeF(f, f)); }      // the text grows with Windows' scale: the window too
        FormClosing += delegate(object o, FormClosingEventArgs e) { if (busy) e.Cancel = true; };
    }

    Button Make(string text, int x, int y, int w)
    {
        Button b = new Button(); b.Text = text; b.SetBounds(x, y, w, 30); b.FlatStyle = FlatStyle.Flat; b.BackColor = Color.FromArgb(50, 55, 70); b.ForeColor = Color.White;
        b.FlatAppearance.BorderSize = 0; return b;
    }

    void Go(object o, EventArgs e)
    {
        if (done)
        {
            // through Explorer: after a Setup with administrator rights the games still run with the person's own
            Process.Start("explorer.exe", Program.Quote(Path.Combine(Program.Folder, "Vibecode3D.exe")));
            Close(); return;
        }
        try
        {
            Program.Folder = Program.CheckFolder(where.Text); Program.NoDesktop = !desk.Checked;
            Work.CheckTarget(Program.Folder);
            if (!Work.CanWrite(Program.Folder))
            {
                if (Program.IsAdmin()) throw new Stop("Windows does not allow writing to\n" + Program.Folder);
                // Program Files: start again with administrator rights, with the same choices; Windows asks
                ProcessStartInfo p = new ProcessStartInfo(Application.ExecutablePath, "/quiet /folder " + Program.Quote(Program.Folder)
                    + (Program.NoDesktop ? " /nodesktop" : "") + (Program.Test != "" ? " /test " + Program.Quote(Program.Test) : ""));
                p.Verb = "runas"; p.UseShellExecute = true;
                Busy(true); bar.Style = ProgressBarStyle.Marquee; say.Text = "Windows asks for permission...";
                Run(delegate
                {
                    using (Process x = Process.Start(p)) { x.WaitForExit(); if (x.ExitCode != 0) throw new Stop("It did not finish. Is Vibecode3D running? Is the disk full?"); }
                });
                return;
            }
        }
        catch (Exception x) { Program.Say(Program.Plain(x), 1); return; }
        Busy(true);
        Run(delegate { Work.Install(delegate(int n, string f) { BeginInvoke((Action)delegate { bar.Value = Math.Min(100, n); say.Text = f; }); }); });
    }

    void Run(Action work)
    {
        Thread th = new Thread(delegate()
        {
            Exception bad = null;
            try { work(); } catch (Exception x) { bad = x; }
            BeginInvoke((Action)delegate { Finish(bad); });
        });
        th.SetApartmentState(ApartmentState.STA); th.IsBackground = true; th.Start();
    }

    void Busy(bool on) { busy = on; go.Enabled = where.Enabled = pick.Enabled = desk.Enabled = !on; bar.Visible = on; }

    void Finish(Exception bad)
    {
        Busy(false); bar.Style = ProgressBarStyle.Blocks;
        if (bad != null)
        {
            System.ComponentModel.Win32Exception w = bad as System.ComponentModel.Win32Exception;
            say.Text = "Nothing is finished yet.";
            Program.Say(w != null && w.NativeErrorCode == 1223 ? "You said no to Windows' question. Choose a folder of your own instead, such as C:\\Games\\Vibecode3D, and it needs no permission." : Program.Plain(bad), 1);
            return;
        }
        done = true; Code = 0; where.Enabled = pick.Enabled = desk.Enabled = false; go.Text = "Play"; say.Text = "Installed. Press Escape in a game to pause.";
    }
}
