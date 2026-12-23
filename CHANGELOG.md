# Changelog

# QoL.12 — NPC Mode existing Combat menu retrofit

Experimental preview, TB19.4 / Protocol 21 unchanged. Desktop prebuild.16 remains compatible. This patch changes Unity menu authoring only.

- Explicit NPC Contact migration now adds the missing NPC Mode toggle to eligible linked Combat menus, recognizing their existing Combat and Enemy Mode parameter controls regardless of page name.
- Existing migrated avatars: open Expressions Menu, navigate to Combat, click **Add / Repair NPC Mode in existing Combat menus**. **Install System Menu Here** on an existing Combat page uses the same retrofit instead of creating nested system pages.
- Preserves other controls/order, creates backups first, supports Undo, avoids duplicate NPC toggles, reports full/conflicting/read-only pages; no changes while browsing.
- NPC Contacts must be ready; physical NPC identity, registration and duplicate-hit testing in VRChat remain pending.


## v0.5.10 TB18.2 — Native/External Contact Provenance

- Canonical SoY hit tiers now listen only to Stories-native attack tags.
- External Sword/Weapon/Hands report on separate local-only `SoY_ExternalHitAverage` / `SoY_ExternalHitWeak` parameters.
- TB18.1 managed receivers can be migrated without losing their original geometry/placement.
- Fix mixed native/external tier precedence; preserve existing raycast and Protocol 21 handling.
- Desktop prebuild.7+ required for external-only Contact support. No server behavior changes.


## v0.5.10 TB18 — Physical Helpful Items / Protocol 21

- Added gesture-latched physical helpful-item prop authoring.
- Added Self/Other Head detectors and the dedicated helpful-item ID receiver bus.
- Added Sam.py result parameters for actor and recipient presentation.
- Added local attacker-side humanoid touch detection to existing Stories Attack volumes.
- Added Weak/Average/Strong/Critical Protocol 21 PvP attempt parameters.
- Changed the compatibility marker to Protocol 21 / 121–122 beacon.
- Retains TB17.5 metadata marker validation and TB17.2 Animator integrity safeguards.
- Requires Desktop 0.8.22-prebuild.1 and OSC API 0.8.19 for new Protocol 21 interactions.


## v0.5.10 TB17.5 — Marker Metadata Contract

- Replaced marker state-name version/schema parsing with Avatar Parameter Driver metadata validation.
- Marker states now use fixed Unity-safe names.
- Valid marker detection checks actual TB revision, Protocol 20, schema-valid flag, and 117/118 beacon values.
- Added explicit state-name sanitization diagnostics.
- Retains TB17.4 bridge-parameter restoration and TB17.2 Animator integrity safeguards.
- Sam.py and OSC Protocol 20 are unchanged.


## v0.5.10 TB17.4 — Marker Convergence Hotfix

- Fixed current INVALID marker states being misclassified as outdated after TB17.3.
- Marker repair now restores missing Stories bridge Animator and Expression parameters before marker publication.
- Added explicit core-schema failure diagnostics when the marker must remain invalid.
- Retains TB17.3 legal Animator state names and TB17.2 controller-integrity safeguards.
- Sam.py and OSC Protocol 20 are unchanged.


## v0.5.10 TB17.3 — Marker State-Name Hotfix

- Fixed Unity rejecting slash-delimited Protocol 20 marker state names.
- Added shared sanitization for all Stories-generated Animator state names.
- Marker states now use Unity-safe separators.
- Compatibility UI now distinguishes missing, outdated, and schema-invalid marker states.
- Managed Repair now reports unresolved repairable findings instead of falsely reporting a clean success.
- Audit logs now print exact remaining repair targets.
- Retains TB17.2 Animator integrity safeguards.
- Sam.py and OSC Protocol 20 are unchanged.


## v0.5.10 TB17.2 — Animator Integrity Hotfix

- Added a dedicated Animator Integrity repair for TB17.1-damaged controllers.
- Creates a full FX controller backup before orphan-transition cleanup.
- Removes only unreachable Animator transition subassets.
- Validates live state-machine defaults and transition destinations before saving.
- Managed marker publication is deferred until the repair transaction passes its core audit.
- Safe layer removal now cleans graph subassets that became unreachable from the removed Stories-managed layer.
- Retains Protocol 20, 117/118 marker beacon, automated action authoring, Raycasts, Evasion, and Resource FX.
- Sam.py is unchanged.


## v0.5.10 TB17.1 — Marker Self-Healing

- Added `SoY_UnityMarkerBeacon`, an encoded local heartbeat alternating between 117/118.
- Desktop v0.8.21-prebuild.4 can recover Tool/Protocol/schema identity even when it starts after the avatar.
- Safe Repair All now audits the Unity compatibility marker and reports missing/outdated marker state as Repairable.
- Migrate / Validate rebuilds the marker before publishing schema validity.
- Marker repair installs required Animator + Expression parameters and the periodic marker layer.
- Retains Protocol 20 canonical/external damage-source separation from TB17.
- Sam.py is unchanged.


## v0.5.10 TB17 — Automated Action Authoring

- Installed Spell/Technick/Item actions are now auto-discovered and synchronized into the animation profile.
- Functional Contact/Raycast authoring is separated from optional avatar presentation animation.
- Missing presentation clips use generated deterministic timer motions instead of empty required-looking placeholders.
- Added shared Spell, Technick, and Item presentation defaults.
- Added Spell school and purpose/category presentation presets plus per-spell overrides.
- Added managed `FX — <Kind> Visuals (Place Here)` holders so generated action gates toggle optional child VFX automatically.
- Empty TB16-generated Raycast Cast placeholders are migrated away; edited non-empty generated clips are preserved as intentional overrides.
- Presentation layers no longer write `SoY_*Approved`; functional Contact/Raycast gate layers own approval pulses.
- `Generic Evade` can automatically supply every unassigned directional evade/roll animation.
- Retains OSC protocol 20 / Desktop v0.8.21-prebuild.2 compatibility.
- Sam.py is unchanged.

## v0.5.10 TB16 — Evasion & Protocol Compatibility

- Added OSC protocol 20 avatar compatibility markers and Unity Tool build reporting.
- Added `MIGRATE / VALIDATE AVATAR FOR PROTOCOL 20` with fail-closed schema validity publication.
- Added Evasion animation authoring with directional evade/roll states and Generic Evade fallback.
- Added `SoY_EvadeType` and local `SoY_Evading` telemetry.
- Retained TB15 Spell/Technick/Item action gates, approved-action outputs, and Raycast recovery.
- Retained TB15.1 per-avatar Avatar Context persistence and restoration.
- Retained normalized HP/MP/Mist/Curse/Arousal Resource FX with Simple1D Blend Trees.
- Updated the Curse of Diablos staged warning point from 90% to 80%.
- Retained TB12 outside Contact aliases (`Sword`, `Weapon`, `Hands`, `Parry_Detect`).
- Matching Desktop runtime: v0.8.21+, OSC protocol 20.
- Sam.py is unchanged.

## v0.5.10 TB12 — External Contact Compatibility

- Added outside sender aliases: `Sword` and `Weapon` → Average, `Hands` → Weak.
- Added `Parry_Detect` as an additional block/parry-compatible sender tag alongside `Blockable` and `Hit Blocked`.
- Grouped compatible aliases into the existing Weak/Average/block receivers instead of creating competing receivers that write the same Bool.
- External damage aliases drive `SoY_DamageSourceEnemy` so unknown outside hits follow normal hostile/unknown alignment handling.

Older build-by-build history remains available through repository tags/releases.
