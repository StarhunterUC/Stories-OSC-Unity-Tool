# QoL.7 — unified experimental distribution

All five QoL patches and the VCC integration are included. The standalone updater now distinguishes release revisions, selects the newest recognized complete release rather than relying on API ordering, requires the canonical C# and matching SHA-256 asset, and invalidates stale update authorization when switching channels. VCC-managed installations must update via Creator Companion; the standalone updater is disabled for them.

VCC version: 0.5.12-qol.7. GitHub release: v0.5.12-TB19.3-QoL.7. Avatar compatibility remains v0.5.12 TB19.3, Protocol 21, minimum Desktop 0.8.22-prebuild.15. Stable v0.5.11 is unchanged. This preview is not the separate combat TB19.4 recovery or a merge of the outstanding development branches.

Use a duplicate avatar project. Actual Unity compilation and multiplayer regression tests are pending. If moving from standalone to VCC, close Unity, back up the project, and move only the old editor script and its meta outside the project. Preserve generated assets. Do not install two script copies.
