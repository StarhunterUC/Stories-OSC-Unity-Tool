# VCC Discovery Diagnostic (isolated test)
This listing is independent of the production repository. No OSC code is included. Do not install packages into production projects; observation only.
 
Add the branch's raw index.json in VCC Settings > Packages > Add Repository. Enable Official, Curated, and this diagnostic repository, then use a disposable Avatar project running Unity 2022.3 and SDK 3.10.3 or higher (below 4.0.0). Enable Show Pre-Release Packages. Record which A-E test rows are visible and which versions are in E's dropdown. Repeat with prereleases disabled, then remove the diagnostic repository when done.
 
A: stable, no SDK dependency. B: prerelease only, no SDK dependency. C: stable, same Avatar SDK range as production OSC. D: prerelease only, same Avatar SDK range. E: both stable and prerelease, same Avatar SDK range. Stable 0.5.12 sorts above 0.5.12-qol.10; inspect E's dropdown.
