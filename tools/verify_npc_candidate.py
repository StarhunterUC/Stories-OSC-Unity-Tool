"""Static candidate contract checks (not a Unity compiler or Play Mode test)."""
from pathlib import Path
import re, itertools
s=(Path(__file__).resolve().parents[1] / 'StoriesOfYggdrasilOSCContactSystem.cs').read_text()
def chunk(start,end):
    return s[s.index(start):s.index(end,s.index(start)+len(start))]
assert 'BuildNumber = "TB19.4"' in s
assert 'DistributionVersion = "0.5.12-qol.11"' in s
assert 'NpcModeParameter = "SoY_IsNPC"' in s
assert 'return "SoY NPC Hit " + tier' in s and 'return "SoY_NpcHit" + tier' in s
for tier in ('Weak','Average','Strong','Critical'):
    assert f'new ParameterSpec(NpcHitParameter(AttackTier.{tier}), AnimatorControllerParameterType.Bool, VRCExpressionParameters.ValueType.Bool, 0f, false, false)' in s
assert 'new ParameterSpec(NpcModeParameter, AnimatorControllerParameterType.Bool, VRCExpressionParameters.ValueType.Bool, 0f, false, true)' in s
tags=chunk('private static string[] NpcAttackTags','private bool NpcModeParametersReady')
assert 'new[] { NpcHitTag(tier), TagBlockable }' in tags and 'new[] { NpcHitTag(tier) }' in tags
assert not any(x in tags for x in ('CasterEnemyTag','CasterAllyTag','TagWeak','TagAverage','TagStrong','TagCritical'))
m=chunk('private void EnsureNpcAttackBranch','private static string[] NpcAttackTags')
assert 'foreach (var sender in new[] { a, e })' in m and 'Tb19AddAttempt(sender,receiverType,parameter)' in m
assert 'foreach (var old in parentAttempts) Undo.DestroyObjectImmediate(old)' in m
assert 'npcRows[0].GetComponents(receiverType).Length != 0' in m
assert 'BackupTB19Assets("npc_mode")' in s and 'Undo.RevertAllDownToGroup(group)' in s
assert 'if (NpcModeMenuReady())' in s and 'config.Param == NpcModeParameter && !NpcModeMenuReady()' in s
ifr=chunk('private void RebuildIFrameLayer()','private void RebuildSpellAlignmentLayer()')
assert 'Stories Incoming NPC Damage Contacts' not in ifr
assert s.count('"Stories Incoming NPC Damage Contacts"') >= 2
align=chunk('private void RebuildSpellAlignmentLayer()','private AnimationClip CreateOrReplaceWorldDropClip(')
conds={'ko':(True,None,None,None),'ally':(False,False,False,None),'enemy':(False,False,True,None),'npc':(False,True,None,True),'npcOff':(False,True,None,False)}
for state,condition in conds.items():
    lit=', '.join('null' if x is None else str(x).lower() for x in condition)
    dest = "koLocked" if state == "ko" else state
    assert f"AddNpcAlignmentTransition(from, {dest}, {lit});" in align
for bits in itertools.product((False,True),repeat=4):
    match=[name for name,condition in conds.items() if all(a is None or a==b for a,b in zip(condition,bits))]
    assert len(match)==1
    ko,npc,enemy,on=bits
    assert match[0]==('ko' if ko else ('npc' if on else 'npcOff') if npc else ('enemy' if enemy else 'ally'))
assert 'allHosts, npcHosts' in align and 'allHosts, Array.Empty<GameObject>()' in align
print('PASS static four-tier parameter contract, isolated tags, migration guards, menu readiness, I-frame isolation and 16 mode combinations.')
