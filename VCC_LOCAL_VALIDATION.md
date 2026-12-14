# QoL.5 consolidated local validation

No public listing is required. Use a duplicate Unity project; do not edit the production avatar. Package version 0.5.12-qol.5; Unity 2022.3.22f1 and Avatars SDK 3.10.5; protocol 21. This is the same package from QoL.5, not a new Unity build.

## Windows
Extract the **soy-qol-vcc-preview-5** artifact outside the Unity project. It contains the package folder, ZIP, checksum and candidate index. Extract the **soy-qol-local-validation** artifact separately.

Run PowerShell from the validation folder:

```powershell
$Project = 'C:\Path\To\DuplicateAvatarProject'
$Preview = 'C:\Path\To\soy-qol-vcc-preview-5'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Test-SoY-QoL.ps1 -ProjectPath $Project -PreviewPath $Preview -Phase PreInstall
```

If the probe finds a legacy script, close Unity, make a full project backup, and move only the old SoY editor script(s) and corresponding .meta file(s) outside the project. Do not remove any generated avatar asset folders. Rerun PreInstall until CHECK_PASSED=YES. Use a clean duplicate project if uncertain. The probe never moves or writes project files.

In Creator Companion: Settings > Packages > User Packages > Add. Select the package folder inside $Preview (the one containing package.json). Enable prereleases if needed. Manage the duplicate project and add Stories of Yggdrasil OSC Tool. Do NOT use Add Repository for the unpublished URL.

Rerun the command with -Phase PostInstall. This confirms the expected embedded package, VPM manifest, SDK version, source and duplicate-script state. If VCC installed an external package instead, the script reports that it cannot verify it; do not treat that as a compile result.

Open Unity. Check Console for red errors, then Tools > Stories Of Yggdrasil > OSC Contact System. Record the exact compiler errors if any. Do not proceed with avatar mutation if compilation fails.

## Acceptance matrix (record pass/fail/not tested)
1. Clean local VCC install, one compiled EditorWindow, package-managed updater disabled.
2. Six workspaces, dropdowns, feature finder, collapsed avatar context, persisted project navigation. No writes from navigation.
3. Setup checklist, missing parameters, mismatched assets, optional raycast, safe FX copy and parameter budget.
4. ON and OFF separately on duplicate avatars: generated states, mixed audit, explicit conversion, backup, Undo/Redo, reset clips, foreign states unchanged.
5. Magick/Technick/Item selection, exact registry ID, Contact/Raycast selection, manual menu editor and backup.
6. Protocol 21 heartbeat, resource FX, helpful items, evasion, movement lock, KO, I-Frames, paired direct contacts, legacy external tags, two-client regression.
7. Remove VCC package from duplicate project, confirm generated FX/menus/profiles remain, restore old script and meta if testing rollback, then run -Phase Rollback. Verify no duplicate scripts and no red Console errors.

No multiplayer test may be marked passed on the basis of static CI. Public distribution is separately gated. GitHub Pages must be enabled and deployment verified before using the public URL.
