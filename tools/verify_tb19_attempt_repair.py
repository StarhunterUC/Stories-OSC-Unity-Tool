from pathlib import Path
s=(Path(__file__).resolve().parents[1]/"StoriesOfYggdrasilOSCContactSystem.cs").read_text(encoding="utf-8")
a=s[s.index("private Component Tb19AddAttempt("):s.index("private void Tb19RepairSelectedAttemptGroup()")]
b=s[s.index("private void Tb19RepairSelectedAttemptGroup()"):s.index("private string BuildContactProvenanceReport()")]
assert "Undo.AddComponent(sender.gameObject, receiverType)" in a
assert "Tb19GeometryEqual(sender, receiver)" in a and "Tb19AttemptFlagsValid(receiver, parameter)" in a
assert "Tb19AncestorAttempts(sender.transform, receiverType).Any()" in b
assert "Tb19AttemptParameterReady(parameter)" in b
assert "Undo.RevertAllDownToGroup(undoGroup)" in b
assert "EditorUtility.DisplayDialog" in b
assert "Undo.DestroyObjectImmediate" not in a+b
assert "Rebuild" not in a+b and "SaveAssets" not in a+b
assert "Tb19AppendAttemptAudit(report, senderType, receiverType)" in s
assert "private const int OscProtocolVersion = 21;" in s
print("TB19 source checks passed; Unity SDK compilation and live tests not performed.")
