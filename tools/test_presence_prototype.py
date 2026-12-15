from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
name="StoriesOfYggdrasilOSCContactSystem.cs"
raw=(root/name).read_bytes()
assert raw==(root/"Assets/Stories Of Yggdrasil/Editor"/name).read_bytes()
s=raw.decode("utf-8-sig")
p=s.split("private void RunPresencePrototype(",1)[1].split("private static Type FindLocomotionControlBehaviour()",1)[0]
for marker in ("var clonePose = root == selected.transform", "var anchor = clonePose ? selected.transform.parent : root", "Disabled presence ancestor", "Nested Animator requires manual review", "Animated presence ancestor or source pose", "Duplicate receiver writer", "Parameter already exists", "if (!install) return;", 'BackupTB19Assets("presence_prototype")', "Undo.RevertAllDownToGroup(group)", "host.transform.localPosition = selected.transform.localPosition", "host.transform.localRotation = selected.transform.localRotation", "host.transform.localScale = selected.transform.localScale", 'SetEnumMember(proxy, "Constant"', "saved = false, networkSynced = false", "ValidateTB19Parameter(parameter, false)", "SetCollisionTags(proxy, new[] {PresencePrototypeTag})"):
    assert marker in p, marker
assert p.index("if (!install) return;") < p.index("Undo.AddComponent")
assert p.index("BackupTB19Assets") < p.index("Undo.AddComponent")
assert "SetCollisionTags(source" not in p and "DestroyObjectImmediate" not in p
assert s.count("DrawPresencePrototype();")==1
# Offline runs must remain unpublished; only the designated release workflow
# may test an explicitly approved experimental publication manifest.
import os
spec = json.loads((root/"unified-release.json").read_text())
if spec["publish"] is True:
    assert os.environ.get("SOY_APPROVED_PUBLICATION") == "1"
    assert os.environ.get("GITHUB_REF") == "refs/heads/feature/tb19-qol-vcc-preview"
    assert spec["channel"] == "experimental"
    assert spec["package_version"] == "0.5.12-qol.10"
    assert spec["release_tag"] == "v0.5.12-TB19.3-QoL.10"
    assert spec["candidate_revision"] == 3
else:
    assert spec["publish"] is False
print("Presence authoring source parity, opt-in, geometry, and rollback checks passed. Unity runtime untested.")
