"""Compile and exercise the actual menu retrofit against small Unity API stubs.
Not a Unity/SDK integration test. No avatar assets or remote systems used."""
import subprocess, tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
if not (root / 'StoriesOfYggdrasilOSCContactSystem.cs').exists():
    root = Path(__file__).resolve().parent
s = (root / 'StoriesOfYggdrasilOSCContactSystem.cs').read_text(encoding='utf-8')
production = s[s.index('        private enum NpcCombatMenuStatus'):s.index('        private void ReportNpcCombatMenuUpgrade')]
collect = s[s.index('        private static void CollectInstalledMenuPages('):s.index('        private void SelectManualMenuTarget(')]
installer = s[s.index('        private void InstallSystemMenuAtCurrentDestination()'):s.index('        private VRCExpressionsMenu FindManagedSystemPage(')]
migrate = s[s.index('        private void MigrateNpcModeContacts()'):s.index('        private void CreateAttackSenders()')]
assert installer.index('InspectNpcCombatMenu(parent)') < installer.index('var definitions')
assert 'ReportNpcCombatMenuUpgrade(parent, true);' in installer
assert 'ReportNpcCombatMenuUpgrade(expressionsMenu, false);' in migrate
assert migrate.index('Undo.CollapseUndoOperations(group)') < migrate.index('ReportNpcCombatMenuUpgrade(expressionsMenu, false);')
assert 'Add / Repair NPC Mode in existing Combat menus' in s
assert 'if (NpcModeMenuReady())' in s

stub = r'''
using System;
using System.Collections.Generic;
using System.Linq;
class VRCExpressionsMenu {
    public string name;
    public List<Control> controls = new List<Control>();
    static int serial;
    private int id = ++serial;
    public VRCExpressionsMenu(string n) { name=n; }
    public int GetInstanceID() => id;
    public class Control {
        public enum ControlType { Toggle, Button, SubMenu, RadialPuppet }
        public class Parameter { public string name; }
        public string name; public ControlType type; public Parameter parameter;
        public Parameter[] subParameters; public float value; public VRCExpressionsMenu subMenu;
    }
}
static class Mathf { public static bool Approximately(float a,float b) => Math.Abs(a-b)<0.00001; }
static class EditorApplication { public static bool isPlayingOrWillChangePlaymode; }
static class EditorUtility {
    public static bool approve=true;
    public static bool DisplayDialog(string a,string b,string c,string d) => approve;
    public static void SetDirty(VRCExpressionsMenu p) {}
}
static class AssetDatabase {
    public static Dictionary<VRCExpressionsMenu,string> Paths = new Dictionary<VRCExpressionsMenu,string>();
    public static HashSet<string> ReadOnly = new HashSet<string>();
    public static int BackupCount, FailAt, SaveFailures;
    public static string GetAssetPath(VRCExpressionsMenu m) => Paths.TryGetValue(m,out var p)?p:"";
    public static T LoadAssetAtPath<T>(string path) where T:class => Paths.FirstOrDefault(kv=>kv.Value==path).Key as T;
    public static bool IsOpenForEdit(string path) => !ReadOnly.Contains(path);
    public static string GenerateUniqueAssetPath(string path) => path;
    public static string AssetPathToGUID(string path) => path.GetHashCode().ToString();
    public static bool CopyAsset(string a,string b) { BackupCount++; return FailAt!=BackupCount; }
    public static void SaveAssets() { if(SaveFailures>0){SaveFailures--;throw new Exception("save failed");} }
}
static class Undo {
    static Dictionary<VRCExpressionsMenu,List<VRCExpressionsMenu.Control>> before = new Dictionary<VRCExpressionsMenu,List<VRCExpressionsMenu.Control>>();
    public static void IncrementCurrentGroup(){ before.Clear(); }
    public static int GetCurrentGroup()=>1;
    public static void SetCurrentGroupName(string s){}
    public static void RecordObject(VRCExpressionsMenu p,string x){before[p]=p.controls.ToList();}
    public static void CollapseUndoOperations(int i){before.Clear();}
    public static void RevertAllDownToGroup(int i){foreach(var p in before)p.Key.controls=p.Value;before.Clear();}
}
class Descriptor { public VRCExpressionsMenu expressionsMenu; }
class Program {
    const string NpcModeParameter="SoY_IsNPC";
    const int ManualMenuCapacity=8;
    VRCExpressionsMenu expressionsMenu;
    Descriptor avatarDescriptor; object stagedPreview=null;
    bool ready=true, assigned=true;
    string lastManualMenuBackupPath;
    void ValidateTB19AssignedAssets(){if(!assigned) throw new InvalidOperationException("context mismatch");}
    bool NpcModeMenuReady()=>ready;
    string CurrentAvatarGeneratedFolder(string s)=>"Assets/"+s;
    static string MakeSafeAssetName(string s)=>s.Replace("/","_");
    void EnsureAssetFolder(string s){}
    void LoadManualMenuDraft(){}
    void Repaint(){}
'''
cases=r'''
    static VRCExpressionsMenu.Control Ctrl(string param, VRCExpressionsMenu.Control.ControlType kind=VRCExpressionsMenu.Control.ControlType.Toggle, float value=1f) =>
        new VRCExpressionsMenu.Control { name="custom "+param,type=kind,parameter=new VRCExpressionsMenu.Control.Parameter{name=param},value=value };
    static VRCExpressionsMenu Menu(string n,bool combat=true) {
        var p=new VRCExpressionsMenu(n);
        AssetDatabase.Paths[p]="Assets/"+n+".asset";
        if(combat){p.controls.Add(Ctrl("SoY_CombatEnabled"));p.controls.Add(Ctrl("SoY_IsEnemy"));}
        return p;
    }
    static void Link(VRCExpressionsMenu a,VRCExpressionsMenu b) =>
        a.controls.Add(new VRCExpressionsMenu.Control{name=b.name,type=VRCExpressionsMenu.Control.ControlType.SubMenu,subMenu=b});
    static void Check(bool x,string label){if(!x)throw new Exception(label);Console.WriteLine("PASS "+label);}
    static Program Fixture(VRCExpressionsMenu root)=>new Program{expressionsMenu=root,avatarDescriptor=new Descriptor{expressionsMenu=root}};
    static void Main(){
        var root=Menu("Root",false); var page=Menu("Renamed Combat");
        Link(root,page); var p=Fixture(root);
        var original=page.controls.ToArray();
        var result=p.UpgradeLinkedNpcCombatMenus(root,false);
        Check(page.controls.Count==3 && page.controls[0]==original[0] && page.controls[1]==original[1] &&
             NpcMenuCanonicalToggle(page.controls[2],NpcModeParameter) && result.Contains("Added NPC Mode to 1"),"append existing Combat, preserve order and references");
        int backups=AssetDatabase.BackupCount;
        p.UpgradeLinkedNpcCombatMenus(page,true);
        Check(page.controls.Count==3 && backups==AssetDatabase.BackupCount,"repeat is idempotent, no backup or duplicate");
        var full=Menu("Full");while(full.controls.Count<8)full.controls.Add(Ctrl("other"+full.controls.Count));
        Link(root,full);
        Check(p.UpgradeLinkedNpcCombatMenus(full,false).Contains("full (8 slots)") && full.controls.Count==8,"full page skipped");
        var wrong=Menu("Wrong");wrong.controls.Add(Ctrl(NpcModeParameter,VRCExpressionsMenu.Control.ControlType.Button));Link(root,wrong);
        Check(p.UpgradeLinkedNpcCombatMenus(wrong,false).Contains("conflicting") && wrong.controls.Count==3,"wrong control type refused");
        var dup=Menu("Dup");dup.controls.Add(Ctrl(NpcModeParameter));dup.controls.Add(Ctrl(NpcModeParameter));Link(root,dup);
        Check(p.UpgradeLinkedNpcCombatMenus(dup,false).Contains("conflicting")&&dup.controls.Count==4,"duplicate existing NPC refused");
        var sub=Menu("Puppet");var pup=Ctrl("Other",VRCExpressionsMenu.Control.ControlType.RadialPuppet);
        pup.subParameters=new[]{new VRCExpressionsMenu.Control.Parameter{name=NpcModeParameter}};sub.controls.Add(pup);Link(root,sub);
        Check(p.UpgradeLinkedNpcCombatMenus(sub,false).Contains("conflicting"),"sub-parameter conflict refused");
        var foreign=Menu("Foreign");
        Check(p.UpgradeLinkedNpcCombatMenus(foreign,false).Contains("current avatar")&&foreign.controls.Count==2,"unlinked menu untouched");
        var ro=Menu("ReadOnly");Link(root,ro);AssetDatabase.ReadOnly.Add(AssetDatabase.Paths[ro]);
        Check(p.UpgradeLinkedNpcCombatMenus(ro,false).Contains("not an editable")&&ro.controls.Count==2,"read-only skipped");
        var loading=Menu("Loading");Link(root,loading);p.ready=false;
        Check(p.UpgradeLinkedNpcCombatMenus(loading,false).Contains("not ready")&&loading.controls.Count==2,"unmigrated Contacts blocked");
        p.ready=true;EditorUtility.approve=false;
        Check(p.UpgradeLinkedNpcCombatMenus(loading,true).Contains("Cancelled")&&loading.controls.Count==2,"cancel untouched");EditorUtility.approve=true;
        var cycleRoot=Menu("CycleRoot",false);var c=Menu("CycleCombat");Link(cycleRoot,c);Link(c,cycleRoot);var cycle=Fixture(cycleRoot);
        cycle.UpgradeLinkedNpcCombatMenus(cycleRoot,false);
        Check(c.controls.Count==4&&NpcMenuCanonicalToggle(c.controls[3],NpcModeParameter),"linked graph cycle visits once");
        var batch=Menu("Batch",false);var a=Menu("A");var b=Menu("B");Link(batch,a);Link(batch,b);var q=Fixture(batch);
        AssetDatabase.FailAt=AssetDatabase.BackupCount+2;
        Check(q.UpgradeLinkedNpcCombatMenus(batch,false).Contains("backup failed")&&a.controls.Count==2&&b.controls.Count==2,"all backups precede first write");
        AssetDatabase.FailAt=0;AssetDatabase.SaveFailures=1;
        Check(q.UpgradeLinkedNpcCombatMenus(batch,false).Contains("rolled back")&&a.controls.Count==2&&b.controls.Count==2,"save failure undoes complete menu batch");
        q.UpgradeLinkedNpcCombatMenus(batch,false);
        Check(a.controls.Count==3&&b.controls.Count==3,"multiple linked pages");
        var unrelated=Menu("Combat",false);Link(batch,unrelated);
        Check(q.UpgradeLinkedNpcCombatMenus(unrelated,false).Contains("No missing eligible")&&unrelated.controls.Count==0,"name alone never changes foreign page");
    }
}
'''
with tempfile.TemporaryDirectory() as td:
    project=Path(td)
    (project/'MenuTests.csproj').write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework><Nullable>disable</Nullable></PropertyGroup></Project>')
    (project/'Program.cs').write_text(stub+production+collect+cases,encoding='utf-8')
    subprocess.run(['dotnet','run','--project',str(project/'MenuTests.csproj'),'--configuration','Release'],check=True)
