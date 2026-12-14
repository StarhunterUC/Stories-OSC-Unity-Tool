# Direct VCC distribution (experimental)
Use this repository URL after the raw-publication workflow succeeds:

https://raw.githubusercontent.com/StarhunterUC/Stories-OSC-Unity-Tool/vcc-packages/index.json

VCC Settings > Packages > Add Repository, paste the URL and confirm. Enable prereleases, open Manage Project, and select Stories of Yggdrasil OSC Tool 0.5.12-qol.6.

This is a packaging-only version of the QoL.5 Unity source; its in-editor banner and Protocol 21/TB19.3 compatibility markers are intentionally unchanged. GitHub Pages is not required. The public vcc-packages branch contains only the repository JSON, versioned archives, checksums and README. The stable release is untouched. Public downloads are checked anonymously after publication. Use a duplicate project; close Unity and back up the project, remove only the old editor script and its matching .meta outside the project before installing. Preserve generated avatar assets. Actual Unity compilation and gameplay still need validation.

The dedicated raw-publish workflow runs only on the preview branch when its workflow or publishing script changes, or via a manual dispatch if available. The original Pages workflow remains separately gated. Do not enable it for the raw listing.
