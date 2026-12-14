# QoL.9 — reliability and Season II polish

- Dedicated Avatar FX > Write Defaults section and always-visible sidebar shortcut showing the current ON/OFF generation preference. Existing conversion still requires Advanced mode, safe FX copy, backup and explicit confirmation.
- Installation Diagnostics under Maintenance > Preferences & Updates shows the running distribution, installed source and VCC manifest version, Unity, Avatars SDK, assembly and source path. It polls read-only while the window is open, warns on mismatches and distinguishes unresolved metadata. Copy report is available.
- Explicit clean script compilation uses Unity's CompilationPipeline API; it does not manually remove any project files and is disabled while compiling, updating, playing, downloading or staging a contact preview. Save work first.
- VPM assembly definition now carries a unique per-version compiler symbol for the supported Avatars SDK. This changes the compilation inputs while preserving the assembly name, GUID and references. It is a mitigation for stale assemblies, not proof that Unity/VCC will import every update automatically. An older already-stale assembly cannot run the new diagnostic until compiled.
- Standard theme uses crimson/gold card titles, separators, warmer sidebar and subtle dropdown highlights. Other color modes remain available.
- QoL.8 compiled and displayed correctly after a local ScriptAssemblies/Bee cache reset on Unity with SDK 3.10.6. QoL.9 static tests are not a Unity compile test.

VCC: 0.5.12-qol.9. GitHub: v0.5.12-TB19.3-QoL.9. No change to avatar compatibility TB19.3, Protocol 21, Animator conversion/generation, Contacts, or production services. Stable v0.5.11 unchanged. Use the existing repository, test on duplicate project and retain QoL.8 for rollback.

Acceptance: close Unity, update through VCC from .8 to .9, reopen normally without cache reset, confirm header and Installation Diagnostics versions agree; if stale, record before attempting recovery. Verify both theme skins, all accessibility modes, Write Defaults shortcut, ON/OFF generation and explicit conversion separately. Clean recompilation does not replace actual runtime testing.
