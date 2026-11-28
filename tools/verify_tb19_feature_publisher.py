from pathlib import Path
root = Path(__file__).resolve().parents[1]
s = (root / "StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
assert s == (root / "Assets/Stories Of Yggdrasil/Editor/StoriesOfYggdrasilOSCContactSystem.cs").read_bytes()
text = s.decode("utf-8-sig")
for marker in ('"SoY_TB19PairedBeacon"', 'DriveValueOnStateEnter(a, TB19FeatureBeacon, 191f)',
               'DriveValueOnStateEnter(b, TB19FeatureBeacon, 192f)',
               'AuditTB19DirectContacts(ActionAnimationKind.Spell)',
               'AuditTB19DirectContacts(ActionAnimationKind.Technick)',
               'BackupTB19Assets("feature_publish")', 'BackupTB19Assets("spell_author")',
               'BackupTB19Assets("technick_author")', 'SyncedExpressionCost(expressionParameters.parameters) > 256',
               'ValidateTB19Parameter(TB19FeatureBeacon, true)', 'InspectAnimatorControllerIntegrity(fxController).IsValid',
               'InvalidateTB19FeatureLayer();', 'TB19 receiver geometry differs from source',
               'if (!ManagedSchemaCoreIsValid() || (!HasCurrentCompatibilityMarkerLayer() && !previousMarker))'):
    assert marker in text, marker
print("TB19 explicit feature publisher static checks passed. Unity SDK and multiplayer validation still required.")

for marker in ('FX count=', 'Expression count=', 'ValidateTB19AssignedAssets();', 'No canonical incoming Spell bus found', 'No canonical incoming Technick bus found', 'AuditTB19DirectContacts(ActionAnimationKind.Spell);', 'AuditTB19DirectContacts(ActionAnimationKind.Technick);', 'matches[0].networkSynced = false;', 'HasCurrentCompatibilityMarkerLayer(true)'):
    assert marker in text, marker
print("TB19.1 parameter repair source checks passed.")
