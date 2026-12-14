# QoL / VCC Preview 1 — development only

Base: v0.5.12 TB19.3, Protocol 21. The runtime version and compatibility markers are intentionally unchanged. This is not the unreleased combat TB19.4 gate work. No stable or existing test tag is modified.

## UI
Six workspaces: Avatar Setup, Combat Contacts, Avatar FX, Expressions Menu, Maintenance, Help. Combat and FX use section dropdowns; Maintenance uses a dropdown for diagnostics, repair, preferences/updates, and backups. Diagnostics groups health/parameters, runtime tests/helpful items, and scripts/logs. Existing destination enums and action methods are preserved. No combat, Animator, Contact or registry generation logic is deliberately changed.

## VCC local installation (duplicate project only)
Build outside the Unity project:
`python tools/build_vpm_preview.py --output ../soy-vpm-preview --author-email YOUR_APPROVED_PUBLIC_EMAIL`
The output contains a VPM package folder and a separate zip. In VCC Settings > Packages > User Packages, add the package folder; enable Show Pre-Release Packages if necessary. Manage the duplicate avatar project and install Stories of Yggdrasil OSC Tool, version 0.5.12-qol.1.

For an existing legacy project, first close Unity and back up the entire project. Move only the old StoriesOfYggdrasilOSCContactSystem.cs and its .meta out of Assets into a backup outside the project, including any numbered duplicate scripts. Do not move or delete avatar FX, menus, animations, profiles, manifests, or backup folders. Do not leave a second tool script under Assets when installing VCC. Verify one active script and no Console errors. To roll back, remove the VCC package before restoring the old script and meta.

The package contains an editor-only assembly definition. SDK assembly resolution and real VCC installation must be validated in Unity 2022.3.22f1 / Avatars SDK 3.10.5 before release. Package-managed and unresolved install paths disable the self-updater; ordinary Assets installs retain the legacy GitHub updater. Generated assets stay under Assets, never Packages. No automatic asset migration.

## Public listing (not hosted)
The default zip URL is a proposed future release path, not an active download. To build a candidate index, supply --download-url and --listing-url with the approved final HTTPS endpoints. The candidate index is NOT published. Confirm exact archive checksum and public accessibility before making it available. Retain previous package versions and use SemVer prereleases. Do not run the existing release workflow against this branch.

## Acceptance checks
- Open and switch every workspace and dropdown, including legacy deep links.
- Confirm no avatar/Animator/parameter changes occur from navigation alone.
- Confirm accessibility, backups, repair warnings, paired contacts, and ordinary setup are reachable.
- Test clean VCC install, backed-up legacy migration, reinstall, removal and rollback.
- Check no duplicate EditorWindow class and no SDK compilation errors.
- Confirm package-owned self-updater cannot check, prompt, download or install; legacy install still works.
- Verify generated assets stay in Assets and survive package removal.
- Build & Test and validate the existing Protocol 21 flows separately.
