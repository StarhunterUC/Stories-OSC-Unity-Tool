# Consolidated recovery acceptance matrix

Baseline: 37944e0dfd42a3f86646176b7472a6052bd787c8 (QoL.9; user confirmed normal VCC update). Branches inspected: fef0808534cd27b69f050da1ca5b38ab4702dcc9 (menu/helpful), db3f66297c1da56c3796a01c08ba1d49738c8fcc (raycast), bbb2302a3084d3e466414625a8fdeca6ffc04606 (attempt repair), de5e5829a0b698f4c944ccfb54cac5bf1c72a59c (paired authority baseline).

I. Selective source reconciliation: identified differences recovered; UI and runtime metadata retained.
II. Helpful item recovery: local changes; validate self-only, remote, both, late results, denied retry, 30s cooldown, KO, custom pose conflicts.
III. Raycast: targeting page and missing-layer audit; validate direct, world placement, release/KO and selected-origin repair. Targeting is optional when capacity only permits four original pages; repair existing targeting controls separately with backup and Undo.
IV. Local Animator neutral gate: implemented. Cross-tier and custom weapon authoritative timing: pending Desktop/Sam.py coordination. No foreign graph changes.
V. Continuous overlap: pending coordinated runtime design. Existing I-Frames hide incoming receivers, causing artificial low/high while overlap remains. A disabled receiver cannot prove release. Need continuously observed contact, per-source/session policy, server authorization and replay/duplicate handling. 
VI. WD ON/OFF: existing generation preference and protected conversion retained. Test both in Unity, including custom poses, failure and neutral gates.
VII. Multiplayer: two clients, native/foreign, accepted/rejected, same contact hold and real exit/reentry, cross-tier attacks, KO/revival, world raycast, paired receipts. No runtime passes assumed.
VIII. Build only; no published version or stable promotion. Complete blocking runtime work and validation before one final publication.

Static checks and modeled tests are not actual Unity compilation, VCC import, multiplayer or authoritative server tests.
