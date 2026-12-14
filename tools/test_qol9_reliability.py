#!/usr/bin/env python3
"""Static and modeled validation. Unity reload behavior must be confirmed locally."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
s=(root/"StoriesOfYggdrasilOSCContactSystem.cs").read_text()
for marker in ("RefreshInstallationAudit();","ReadInstalledManifestVersion(","ReadInstalledSourceVersion(",
    "installedPackageVersion != DistributionVersion","installedSourceVersion != DistributionVersion",
    "DrawInstallationMismatchWarning();","DrawInstallationDiagnostics();","RequestScriptCompilation(",
    "RequestScriptCompilationOptions.CleanBuildCache","ConfirmCleanScriptCompilation();",
    "OpenWriteDefaultsWorkspace","AnimationPage.WriteDefaults","Write Defaults · ",
    "private void BeginCard(string title)","GUI.backgroundColor = old;"):
    assert marker in s,marker
audit=s.split("private void RefreshInstallationAudit(",1)[1].split("private static string AuditValue",1)[0]
assert "File.Write" not in audit and "RequestScriptCompilation" not in audit and "Directory.Delete" not in audit
compile=s.split("private static void RequestCleanScriptCompilation()",1)[1].split("private void DrawUpdaterCard()",1)[0]
assert "Directory.Delete" not in compile and "File.Delete" not in compile
assert "EditorApplication.isPlayingOrWillChangePlaymode" in compile
def mismatch(running,source,package,managed):
    return bool((source and source!=running) or (managed and package and package!=running))
assert not mismatch("9","9","9",True)
assert mismatch("8","9","9",True)
assert mismatch("9","8","9",True)
assert mismatch("9","9","8",True)
assert not mismatch("9","9","",False)
assert not mismatch("9","","",True) # unresolved, never certified as a match
spec=json.loads((root/"unified-release.json").read_text())
assert spec["package_version"]=="0.5.12-qol.10"
print("QoL.9 installation audit, safe rebuild, Write Defaults routing and styling source checks passed.")
