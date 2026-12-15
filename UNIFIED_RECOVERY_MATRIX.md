# QoL.10 acceptance candidate revision 3 — build only

## Pinned components
- Unity: revision 3 of feature/tb19-presence-authoring-prototype; source baseline fc8a6fe4a6d3b5fa46000575d47ec6a54d3eda31.
- Desktop: StarhunterUC/Stories-Of-Yggdrasil-OSC @ 1dc7c6b0f410218607a9fa4e2bf472fa833594f0 (Protocol 21, 0.8.22-prebuild.15 development branch; not a public release).
- Server prototype: a9e09984098b4e8a417bfdb59458e7251ebffdfa (included in Desktop revision). Offline only; no production deployment.
- Public VCC: QoL.9 unchanged. Stable 0.5.11 unchanged.

## Evidence
Unity baseline offline deterministic packaging: run 49428550822. Desktop Windows regression: run 49433392001, 222 passed + 8 subtests. Server patch syntax checked in memory against actual current source; isolated extracted commit functions with mocked storage passed cross-tier, cross-target, cross-route, five-second boundary, KO and simulated rollback. Durable server transaction and actual NPC replacement not verified.

## Acceptance procedure (all unchecked until observed)
Use duplicate avatar project, Unity 2022.3.22f1, record actual SDK (3.10.5/3.10.6 test targets). Do not install both standalone and VCC copies. Keep production server unchanged. Test server-only changes in isolated staging.
- [ ] Import, compile, zero red Console errors, confirm one editor source/assembly and candidate revision.
- [ ] Backup/Undo and existing menu migration, Movement Lock, custom clips, neutral gate.
- [ ] Direct/raycast targeting: selected origin, missing-layer repair, world placement, release, KO; verify no foreign graph edits.
- [ ] Helpful item self/other/both: accepted, denied, delayed result, single debit on authority success, 30s reuse, KO.
- [ ] Repeat generated FX tests with WD ON and OFF.
- [ ] Author independent presence sender and receivers explicitly; audit static transform, animation ancestors, parameter budget, sender/receiver activity while damage receivers are disabled. Unsupported hierarchy remains held.
- [ ] Enable Desktop continuity only for validated native avatar; exact sensor list must match generated names. Default OFF for existing/foreign avatars.
- [ ] Two clients: paired attempt/receipt, sustained overlap beyond iframe, true exit/all-clear/reentry, short false glitch, avatar switch, reconnect, combat toggle, KO/revive, mixed native/foreign, multiple attackers, out-of-order signals.
- [ ] Isolated server with real durable transaction implementation: five-second cross-tier/target/route recast, replay, rejection, rollback, NPC replacement and scope/legacy routes.
- [ ] Verify release package content, VCC update from QoL.9, rollback, and explicit publication approval.

## Known restrictions
Aggregate presence is not per-attacker physical proof. Remote sender deactivation can masquerade as separation. Out-of-order hit before presence fails closed. NPC replacement may reset actor-local server timer. No automatic migration, no default enablement, no claim of runtime pass. Canonical encounter eight-second cooldown unchanged. Publication remains false.

## Acceptance report
User marked all 15 acceptance checklist items complete, including publication approval, in the project conversation. This is user-reported acceptance, not independent runtime or durable transaction evidence. Revision 3 offline build run 49434123480 passed. Publication is for the Unity experimental package only; Desktop and server prototypes are not deployed by this workflow.
