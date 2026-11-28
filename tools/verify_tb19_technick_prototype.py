import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
s = (root / "StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
assert s == (root / "Assets/Stories Of Yggdrasil/Editor/StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
text = s.decode("utf-8-sig")
c = json.loads((root / "contracts/TB19_PAIRED_TECHNICK_PROTOTYPE.json").read_text())
ids = [int(i) for i in re.search(r"TB19PairedTechnickIds\s*=\s*\{([^}]+)\}", text).group(1).split(",")]
assert ids == c["ids"]
for i in ids:
    assert re.search(r"new ActionDefinition\(" + str(i) + r",", text)
for fragment in ("SoY_PairedTechnickAttempt_", "SoY_PairedTechnickReceipt_", "SoY TB19 Technick ",
                 'new ReceiverMapping(PvpRemoteBodyTags, TB19TechnickAttempt(pair.Key), 1f, "OnEnter")',
                 'new ReceiverMapping(TB19TechnickTag(id), TB19TechnickReceipt(id), 1f, "OnEnter")',
                 "CaptureContactGeometry(sender)", "CaptureContactGeometry(source)",
                 "encoded.SetEquals(expected)", "Undo.RevertAllDownToGroup(group)",
                 "defaultValue = 0f, saved = false, networkSynced = false",
                 "AuthorTB19TechnickContacts"):
    assert fragment in text, fragment
assert ids == [1, 42]
assert not set(ids).intersection(c["local_guard_ids_excluded"])
assert not any(100 <= i <= 107 for i in ids)
assert "RecordTB19ExistingReceiver(sender.gameObject, receiverType, TB19TechnickAttempt(pair.Key))" in text
print("TB19 direct Technick prototype static checks passed; Unity SDK compilation and VRChat tests still required.")
