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
    'QoL / VCC Preview 2',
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
print("QoL.2 source checks and exact-ID selection model passed; Unity/VCC runtime untested.")
