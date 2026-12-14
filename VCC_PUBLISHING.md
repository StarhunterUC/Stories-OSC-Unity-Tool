# VCC preview publishing
The intended public site is https://starhunteruc.github.io/Stories-OSC-Unity-Tool/
Listing: https://starhunteruc.github.io/Stories-OSC-Unity-Tool/index.json
This is a candidate endpoint until a successful deployment; GitHub Pages was disabled at implementation time.

## Build and test without publication
The QoL preview workflow runs on pushes to feature/tb19-qol-vcc-preview. Download its soy-qol-vcc-preview-5 artifact for local installation or soy-vcc-deployable-site for a complete static site. The default action is build-only. Local VCC and Unity compilation remain required before public distribution.

## Explicit first publication (repository owner)
1. Verify the public package author contact (currently the same GitHub noreply address used for the prior previews), and confirm your intended distribution terms. No new license is assigned by this patch.
2. Run the actual Unity/VCC acceptance checks on a duplicate project. Do not mark this preview stable.
3. In repository Settings > Pages select GitHub Actions as the build/deployment source. If the github-pages environment restricts branches, explicitly permit feature/tb19-qol-vcc-preview only after reviewing its workflow.
4. In Settings > Secrets and variables > Actions > Variables set SOY_VCC_PUBLISH_PREVIEW=true. For the first deployment only, set SOY_VCC_BOOTSTRAP=true. Trigger a new push to the preview branch (or manually run the workflow if available). The bootstrap switch permits a 404 only for the first listing; all other download failures abort. Remove SOY_VCC_BOOTSTRAP after the first successful deployment. Set SOY_VCC_PUBLISH_PREVIEW=false to prevent further deployment.
5. Verify that index.json and each ZIP are accessible anonymously over HTTPS and the actual SHA-256 matches the listing. Open the landing page and test Add to VCC, manual repository URL, package discovery, install and remove. Do not announce the URL until verified.

## Future versions
Increment VERSION and the UI preview label, update the CI artifact name and checksum comparison, and rerun checks. Never republish a version with different bytes. Existing published listing and packages are downloaded, verified and retained on each approved deployment; a conflicting version aborts. Stable manual v0.5.11 remains unchanged. Stable VPM promotion requires a separate reviewed release path and verified runtime compatibility. Do not invoke the existing legacy GitHub release workflow on this branch.

## Website integration
Link to the Pages landing page after publication. The deployable site is static and can be reviewed offline; its index and links are deliberately bound to the canonical Pages host. Hosting at a different domain requires updating BASE and package URLs consistently before first publication. No production website files or VPS configuration are modified.
