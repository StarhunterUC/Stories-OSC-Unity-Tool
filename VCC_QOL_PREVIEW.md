# QoL / VCC Preview 5 — development only

Base: v0.5.12 TB19.3, Protocol 21. The runtime version and compatibility markers are intentionally unchanged. This is not the unreleased combat TB19.4 gate work. No stable or existing test tag is modified.

## UI
Six workspaces: Avatar Setup, Combat Contacts, Avatar FX, Expressions Menu, Maintenance, Help. Combat and FX use section dropdowns; Maintenance uses a dropdown for diagnostics, repair, preferences/updates, and backups. Diagnostics groups health/parameters, runtime tests/helpful items, and scripts/logs. Existing destination enums and action methods are preserved. No combat, Animator, Contact or registry generation logic is deliberately changed.

## Preview 2 authoring
Action Automation groups Magick, Technick and Item beneath one FX section, with a nested action-type selector. Installed presentation entries use kind-scoped registry IDs, a filter and a single-action dropdown by default; Show all matching actions restores the full editor. Outgoing contact type and delivery use dropdowns. Configure action FX routes directly to the matching kind and registry ID without creating an action; it is disabled during a staged contact preview. Incoming protocol mapping is collapsed by default and describes the actual isolated external parameters. Existing generation functions and spell presets are preserved. Verify selecting, filtering and switching kinds never edits bindings by itself; check same numeric IDs in different kinds stay separate. Confirm legacy routing and authored actions continue to work.

## Preview 3: Write Defaults and repair cleanup
Basic/Advanced is a persisted editor preference. Basic retains ordinary setup, contact authoring, action FX build/repair and the safe managed repair path; advanced mode reveals sync-only, targeted technical repairs, and existing-state Write Defaults conversion. The two identical action rebuild buttons are now one. Choose Write Defaults OFF or ON in Avatar Setup before generation, or under Avatar FX > FX Layers & Movement. Existing global preference key remains compatible, default OFF. All generated Animator states use AddHookState; conversion is explicit, safe-controller only, backs up the full controller, uses grouped Undo, and verifies the flag changes. Known managed layer names/prefixes define scope; shared, external, and synchronized graph states are excluded. This is not proof of equivalent ON/OFF animation behavior. Test each mode separately on duplicate avatars, including custom clips, face/gesture FX, contact resets, raycasts, KO, I-Frames, helpful items, Movement Lock, and resource gauges. Check mixed WD, nested states, foreign/shared states, failed backup, no-op conversion, Undo/Redo and rollback. Never convert third-party layers. Existing generated clips and Animator transition logic are not changed.

## Preview 4: navigation and onboarding
The sidebar feature finder has 22 keyword-searchable destinations, including Write Defaults, raycast authoring, repair, backups and VCC updates. Results navigate only; they do not run a repair, migration or install. Navigation preferences are saved per Unity project: workspace, section, action category, diagnostic section, wizard step and foldouts. No avatar objects, draft assets or gameplay state are serialized by navigation. The compact avatar context keeps the selected avatar, target, lock and FX safety status visible with details collapsed. Setup readiness is a structural checklist, separate from optional Raycast/menu capability and runtime validation. Wizard progress denotes step position, not setup completion. Choose ON/OFF before generation; existing-state conversion remains separate. Verify search with multiple words, invalid preference data, reopening two different projects, missing/mismatched assets, budget warnings, safe FX/marker status, and wizard navigation. Existing authoring operations are unchanged except that the wizard install action requires descriptor-assigned parameters.

## VCC local installation (duplicate project only)
Build outside the Unity project:
`python tools/build_vpm_preview.py --output ../soy-vpm-preview --author-email YOUR_APPROVED_PUBLIC_EMAIL`
The output contains a VPM package folder and a separate zip. In VCC Settings > Packages > User Packages, add the package folder; enable Show Pre-Release Packages if necessary. Manage the duplicate avatar project and install Stories of Yggdrasil OSC Tool, version 0.5.12-qol.5.

For an existing legacy project, first close Unity and back up the entire project. Move only the old StoriesOfYggdrasilOSCContactSystem.cs and its .meta out of Assets into a backup outside the project, including any numbered duplicate scripts. Do not move or delete avatar FX, menus, animations, profiles, manifests, or backup folders. Do not leave a second tool script under Assets when installing VCC. Verify one active script and no Console errors. To roll back, remove the VCC package before restoring the old script and meta.

The package contains an editor-only assembly definition. SDK assembly resolution and real VCC installation must be validated in Unity 2022.3.22f1 / Avatars SDK 3.10.5 before release. Package-managed and unresolved install paths disable the self-updater; ordinary Assets installs retain the legacy GitHub updater. Generated assets stay under Assets, never Packages. No automatic asset migration.

## Preview 5: public distribution infrastructure
The preview ZIP is deterministic. The deployable Pages site contains index.json, the exact package archives, SHA-256 files, and an install landing page with Add to VCC and manual migration instructions. Candidate URLs are not live until deployment. The published version is immutable; future builds retain verified historical versions, fail on a checksum mismatch or unexpected URL, and cannot silently replace a released version. This workflow publishes only experimental SemVer packages. No stable release has been created. See VCC_PUBLISHING.md for the approval gate and hosting steps.

## Acceptance checks
- Open and switch every workspace and dropdown, including legacy deep links.
- Confirm no avatar/Animator/parameter changes occur from navigation alone.
- Confirm accessibility, backups, repair warnings, paired contacts, and ordinary setup are reachable.
- Test clean VCC install, backed-up legacy migration, reinstall, removal and rollback.
- Check no duplicate EditorWindow class and no SDK compilation errors.
- Confirm package-owned self-updater cannot check, prompt, download or install; legacy install still works.
- Verify generated assets stay in Assets and survive package removal.
- Build & Test and validate the existing Protocol 21 flows separately.
