#!/usr/bin/env python3
"""Source checks and neutral-gate model, not Unity or authoritative runtime tests."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
s=(root/"StoriesOfYggdrasilOSCContactSystem.cs").read_text()
def section(start,end): return s.split(start,1)[1].split(end,1)[0]
for marker in ("Tb19RepairSelectedAttemptGroup","TB19OnEnterValueIsValid(receiver, out _)","GetFxControllerFromDescriptor(avatarDescriptor) != fxController",
    "Tb19AppendAttemptAudit(report, senderType, receiverType)",'if (name == "Targeting")',"DrawRecoveredRaycastAudit();",
    "ConfigureHelpfulItemBusSender(senderHost, binding.id, !binding.helpfulAllowOthers)",
    "CreateHelpfulFailurePresentation(","OpenWriteDefaultsWorkspace"):
    assert marker in s,marker
contact=section("private void RebuildManagedActionContactGate(","private void RebuildSpellCastAnimationLayer(")
ray=section("private void RebuildRaycastGateLayer(","private void RebuildRaycastTargetingLayer(")
for gate in (contact,ray):
    assert "defaultState = neutral" in gate and "recovery.AddTransition(neutral)" in gate
    assert "Disarmed / Wait Neutral" in gate and "armNeutral.AddCondition" in gate
assert "released.AddCondition(AnimatorConditionMode.Equals, 0f, selector)" in contact
assert "released.AddCondition(integerGate ? AnimatorConditionMode.Equals : AnimatorConditionMode.IfNot" in ray
helpful=section("private void RebuildHelpfulItemInteraction(","private void CreateItemSenders(")
assert 'equip.AddCondition(AnimatorConditionMode.Equals, 0f, HelpfulItemUseResultParameter)' in helpful
assert 'leaveUse.AddCondition(AnimatorConditionMode.Equals, 0f, HelpfulItemUseResultParameter)' in helpful
assert "lateFailure" in helpful and "30f" in helpful
assert "cooldownDone" in helpful and "CreateHelpfulFailurePresentation" in helpful
class Gate:
    def __init__(self): self.state="neutral"
    def tick(self,selector=0,ko=False,finished=False):
        if self.state=="neutral" and not selector and not ko: self.state="ready"
        elif self.state=="ready":
            if ko:self.state="neutral"
            elif selector:self.state="active"
        elif self.state=="active" and (finished or ko):self.state="wait"
        elif self.state=="wait" and not selector:self.state="recovery"
        elif self.state=="recovery" and finished:self.state="neutral"
        return self.state
g=Gate()
assert g.tick(1)=="neutral"
assert g.tick(0,True)=="neutral"
assert g.tick(0)=="ready"
assert g.tick(1)=="active"
assert g.tick(2,finished=True)=="wait"
assert g.tick(2)=="wait"
assert g.tick(0)=="recovery"
assert g.tick(2,finished=True)=="neutral"
assert g.tick(2)=="neutral"
assert g.tick(0)=="ready"
assert g.tick(2)=="active"
assert g.tick(2,ko=True)=="wait"
assert 'private const int OscProtocolVersion = 21;' in s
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
print("Recovery static checks and neutral/recovery gate model passed; runtime untested.")

assert "Add missing targeting controls here" in s
assert 'needed.Remove("Targeting")' in s
assert "Undo.SetCurrentGroupName(\"Add SoY Targeting Controls\")" in s
def planned(free, core_needed, targeting_needed):
    return core_needed + (1 if targeting_needed and free > core_needed else 0)
assert planned(4,4,True)==4
assert planned(5,4,True)==5
assert planned(1,0,True)==1
print("Optional targeting menu capacity and explicit repair checks passed.")
