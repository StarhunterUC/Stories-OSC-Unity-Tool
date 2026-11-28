# TB19 controlled Unity test — source only, not a release

Duplicate the entire project before importing. Replace the existing editor source in the duplicate project, do not install a second copy. Do not use the tool self-updater. Version label is 0.5.12 TB19; the separate experimental 191/192 beacon is the feature marker.

- Compile with the installed VRChat Avatar SDK; record all compiler errors before editing any avatar.
- Test a duplicated avatar with independent FX and Expression Parameters assets. Run ordinary schema validation, then author both experimental contact groups and explicitly audit/publish the feature.
- Compare controller layers, custom clips, Write Defaults, FaceEmo, resources, expression budget and geometry before and after.
- Check local unsaved unsynced exact-ID contacts and alternating beacon in Build & Test. Confirm no self receipt and low/high reset. Check two-client direct contact delivery in an approved staff test session.
- Verify overlapping IDs, target KO revival, caster KO rejection, local guard actions, avatar/profile switches, no duplicate legacy effects.
- Existing raycasts and ground placement are not paired-authority delivery routes; test their ordinary behavior separately.
- Ordinary repair or reauthoring may invalidate prototype feature; audit again. Do not publish a player release until actual SDK and multiplayer checks pass.

Static CI is not compilation. No production server changes are required by this source artifact.

TB19.1: rerun both authoring buttons, then publish. Record exact diagnostic if it fails.

TB19.2: use TB19 Migrate / Repair Paired Contacts in Setup or Repair Center; save scene. Repeat migration to verify idempotence.

TB19.3: verify implicit OnEnter Bool receipt audit and migration.
