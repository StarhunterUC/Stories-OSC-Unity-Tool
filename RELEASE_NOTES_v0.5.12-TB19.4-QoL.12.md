# QoL.12 — NPC Mode existing Combat menu retrofit

Experimental preview, TB19.4 / Protocol 21 unchanged. Desktop prebuild.16 remains compatible. This patch changes Unity menu authoring only.

- Explicit NPC Contact migration now adds the missing NPC Mode toggle to eligible linked Combat menus, recognizing their existing Combat and Enemy Mode parameter controls regardless of page name.
- Existing migrated avatars: open Expressions Menu, navigate to Combat, click **Add / Repair NPC Mode in existing Combat menus**. **Install System Menu Here** on an existing Combat page uses the same retrofit instead of creating nested system pages.
- Preserves other controls/order, creates backups first, supports Undo, avoids duplicate NPC toggles, reports full/conflicting/read-only pages; no changes while browsing.
- NPC Contacts must be ready; physical NPC identity, registration and duplicate-hit testing in VRChat remain pending.
