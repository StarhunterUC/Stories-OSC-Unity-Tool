#!/usr/bin/env python3
"""Static checks for QoL preview navigation and action selection. Not Unity compilation."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
name = "StoriesOfYggdrasilOSCContactSystem.cs"
source = (root / name).read_bytes()
assert source == (root / "Assets/Stories Of Yggdrasil/Editor" / name).read_bytes()
s = source.decode("utf-8-sig")
for marker in (
    'private const int OscProtocolVersion = 21;',
    'private const string BuildNumber = "TB19.3";',
    'QoL / VCC Preview 3',
    '"Resource FX", "Action Automation", "Evasion Animations", "FX Layers & Movement"',
    'selectedPresentationIds = { -1, -1, -1 }',
    'visible.FindIndex(x => id(x) == selectedPresentationIds[slot])',
    'DrawPresentationSelection(ActionAnimationKind.Spell, visible',
    'DrawPresentationSelection(kind, visible',
    'DrawOpenActionPresentation(ActionAnimationKind.Spell, selected.Id)',
    'DrawOpenActionPresentation(ActionAnimationKind.Technick, selected.Id)',
    'DrawOpenActionPresentation(ActionAnimationKind.Item, selected.Id)',
    'new EditorGUI.DisabledScope(stagedPreview != null)',
    'Show all matching actions',
    'SoY_ExternalHitWeak',
    'SoY_ExternalHitAverage',
    'CanUseStandaloneUpdater()',
):
    assert marker in s, marker
assert s.count('DrawPresentationFields(binding.id, binding.name, source, resolved,') == 2
assert 'GUILayout.Toolbar((int)outgoingKind' not in s
# Exact-ID selection behavior model: a hidden ID is not silently replaced.
def selection(ids, selected):
    return ids.index(selected) + 1 if selected in ids else 0
assert selection([1, 2, 10], 2) == 2
assert selection([1, 10], 2) == 0
assert selection([10, 2, 1], 2) == 2
assert selection([], 2) == 0
assert selection([1, 2], -1) == 0
print("QoL.3 source checks and exact-ID selection model passed; Unity/VCC runtime untested.")

# New-state preference still funnels through a single creation point.
assert s.count(".AddState(") == 1
assert 'state.writeDefaultValues = EditorPrefs.GetBool("StoriesOSC.PR171.GeneratedWriteDefaults", false);' in s
for marker in ('new[] { "OFF", "ON" }', 'DrawWriteDefaultsPreference();',
               'CollectReachableAnimatorObjects(machine, reachable);',
               'synced.Add(source);', '!protectedStates.Contains(state)',
               'AssetDatabase.IsSubAsset(state)', 'CreateAnimatorIntegrityBackup("write_defaults_"',
               'AssetDatabase.LoadAssetAtPath<AnimatorController>(backup)',
               'Undo.FlushUndoRecordObjects();', 'Undo.RevertAllDownToGroup(group);',
               'if (!qolAdvancedMode || !IsSafeFxCopy(fxController)',
               'DrawActionBuildControls(ActionAnimationKind.Spell',
               'DrawActionBuildControls(kind, installed.Length',
               'StoriesOSC.QoL.AdvancedMode'):
    assert marker in s, marker
assert 'BUILD / REPAIR AUTOMATED SPELL LAYERS' not in s
assert 'AUTOMATE / REPAIR INSTALLED SPELLS' not in s
# Model scope and idempotence, not Unity behavior.
def targets(managed, protected, local, values, mode):
    return {x for x in managed - protected if x in local and values[x] != mode}
values = {"root": False, "nested": False, "shared": False, "external": False, "foreign": True}
managed = {"root", "nested", "shared", "external"}
protected = {"shared", "foreign"}
local = {"root", "nested", "shared", "foreign"}
assert targets(managed, protected, local, values, True) == {"root", "nested"}
for x in targets(managed, protected, local, values, True):
    values[x] = True
assert targets(managed, protected, local, values, True) == set()
assert targets(managed, protected, local, values, False) == {"root", "nested"}
assert values["foreign"] and not values["shared"] and not values["external"]
print("Write Defaults scope and idempotence model passed. Unity runtime not tested.")
