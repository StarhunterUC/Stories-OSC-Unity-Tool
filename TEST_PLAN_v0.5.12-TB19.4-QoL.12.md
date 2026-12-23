# QoL.12 test plan — experimental preview

Do not promote to stable until Unity compilation and VRChat physical acceptance pass. Back up or duplicate the project; shared menu assets may affect multiple avatars.

1. Open the exact existing player Combat page with Combat and Enemy Mode toggles. Install / Repair NPC Mode Contacts on a safe FX copy. Expect the third NPC Mode toggle, no existing control changes.
2. For an already migrated avatar, click Add / Repair NPC Mode in existing Combat menus or Install System Menu Here on that page. Repeat; expect one toggle only and no nested menus. Verify renamed pages, full pages, conflicting controls and undo/redo.
3. Confirm menu toggle uses SoY_IsNPC (Bool, default off), Contacts use isolated four tiers, normal Enemy/Combat remains intact, and the compatibility marker is TB19.4 / Protocol 21.
4. Follow the previous physical test plan: private instance, existing authorized paired receiver, registered weak staff NPC, gate closed first; independently resolved NPC identity is required, exact receipt and HP delta, held overlap/replay no further damage, fresh second hit, unregistered/ambiguous zero damage, normal player combat regression. Stop if identity is unresolved or outcome uncertain. 
5. Keep the DM gate closed afterward. No changes to Sam, Desktop, combat formula or network protocol are in this menu-only revision.
