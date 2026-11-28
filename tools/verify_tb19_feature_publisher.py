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

for marker in ('FX count=', 'Expression count=', 'ValidateTB19AssignedAssets();', 'No canonical incoming Spell bus found', 'No canonical incoming Technick bus found', 'AuditTB19DirectContacts(ActionAnimationKind.Spell);', 'AuditTB19DirectContacts(ActionAnimationKind.Technick);', 'matches[0].networkSynced = false;', 'HasCurrentCompatibilityMarkerLayer(0) || HasCurrentCompatibilityMarkerLayer(1)'):
    assert marker in text, marker
print("TB19.1 parameter repair source checks passed.")

for marker in ('TB19ManagedBooleanParameters()', 'MigrateOrRepairTB19Managed()', 'DrawTB19ManagedMigrationControls();', 'AuthorTB19SpellContacts(true);', 'AuthorTB19TechnickContacts(true);', 'PublishTB19Feature(true);', 'BackupTB19Assets("managed_migration")', 'EditorSceneManager.MarkSceneDirty(avatarRoot.scene)', 'if (TB19WasPrepared()) AuditTB19ManagedInstallation();'):
    assert marker in text, marker
body=text.split('private void MigrateOrRepairTB19Managed()',1)[1].split('private void DrawTB19ManagedMigrationControls()',1)[0]
assert body.index('BackupTB19Assets("managed_migration")') < body.index('foreach (var name in names) EnsureTB19LocalBool(name);') < body.index('AuthorTB19SpellContacts(true);') < body.index('AuthorTB19TechnickContacts(true);') < body.index('PublishTB19Feature(true);') < body.index('AssetDatabase.SaveAssets();')
assert 'Undo.RevertAllDownToGroup(group);' in body
assert text.count('DrawTB19ManagedMigrationControls();') == 2
print("TB19.2 integrated migration static checks passed.")

# Runtime regression: SDK with implicit OnEnter Bool true must not fail the audit.
method=text.split('private static bool TB19OnEnterValueIsValid(',1)[1].split('private void ValidateTB19Receiver(',1)[0]
assert '!= "OnEnter"' in method
assert 'serialized.FindProperty("value") ?? serialized.FindProperty("Value")' in method
assert 'implicit OnEnter true (SDK has no value field)' in method
assert 'if (value is float floatValue) return floatValue == 1f;' in method
assert 'if (value is bool booleanValue) return booleanValue;' in method
assert 'if (value is int intValue) return intValue == 1;' in method
assert '!validPulse ||' in text
assert '!object.Equals(ReadMember(receiver, "value", "Value"), 1f)' not in text
print("TB19.3 SDK receiver audit compatibility static checks passed.")
