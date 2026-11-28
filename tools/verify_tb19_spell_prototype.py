import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
s = (root / "StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
assert s == (root / "Assets/Stories Of Yggdrasil/Editor/StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
text = s.decode("utf-8-sig")
c = json.loads((root / "contracts/TB19_PAIRED_SPELL_PROTOTYPE.json").read_text())
ids = [int(i) for i in re.search(r"TB19PairedSpellIds\s*=\s*\{([^}]+)\}", text).group(1).split(",")]
assert ids == c["ids"]
for i in ids:
    assert re.search(r"new SpellDefinition\(" + str(i) + r",", text)
for fragment in ("SoY_PairedSpellAttempt_", "SoY_PairedSpellReceipt_", "SoY TB19 Spell ",
                 'new ReceiverMapping(PvpRemoteBodyTags, TB19SpellAttempt(pair.Key), 1f, "OnEnter")',
                 'new ReceiverMapping(TB19SpellTag(id), TB19SpellReceipt(id), 1f, "OnEnter")',
                 "CaptureContactGeometry(sender)", "CaptureContactGeometry(source)",
                 "encoded.SetEquals(expected)", "Undo.RevertAllDownToGroup(group)",
                 "defaultValue = 0f, saved = false, networkSynced = false",
                 "AuthorTB19SpellContacts"):
    assert fragment in text, fragment
assert not any(152 <= i <= 181 for i in ids)
print("TB19 direct spell prototype static checks passed; Unity SDK compilation and VRChat tests still required.")
