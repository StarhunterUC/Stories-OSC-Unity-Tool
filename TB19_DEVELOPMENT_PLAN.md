# TB19 foundation — Protocol 21 revision 11 integration

Development only, not a Unity release. C# authoring source and avatar marker unchanged in phase 1. The live server on 2026-11-28 advertises API 0.8.19 / protocol 21 / handshake revision 11. Registry metadata is reconciled against VPS IDs. New Sanguifex entries are design-only, not executable; retired 98/99 stay excluded. Existing C# already lists 152–181. Technick 100–107 are not added to executable authoring until authorization semantics are verified.

## Required next design

- Separate cast intent, server approval, physical caster-side touch and target-side receipt. Do not make physical touch depend on an approval that only arrives after that touch.
- Existing inbound spell and technick 8-bit buses identify ability, not source player. Add local unsynced, rising-edge caster physical evidence for supported action IDs; reject self, stale selectors and ambiguous contacts. Determine how raycasts and spawned volumes preserve provenance.
- Negotiate TB19 capability separately from protocol 21 marker; keep TB18.2 legacy behavior. Do not infer TB19 from 121/122 beacon.
- Runtime ID is server-issued Desktop state, never an avatar parameter.
- Server pairs spell:<id> and technick:<id> through existing /pvp/attempt and /pvp/receipt. Scope and server allowlist are mandatory; no client-side effects or MP debit.
- Preserve existing animator backups, safe repair, local parameter budget, Write Defaults, helpful items, resource FX, custom visuals, FaceEmo and raycasts.
- Actual Unity SDK compilation and two-client VRChat test required before release.

## Phase IV prototype (development branch only)
Explicit Spell-tab button adds exact per-ID caster attempt and receiver receipt Bools, all local/unsynced/unsaved. Direct managed spell sender's own geometry and existing incoming spell-bus geometry are copied. Exact dedicated contact tags avoid merging simultaneous binary spell IDs. Old binary tags and gate/presentation layers are retained; no automatic migration or server submissions. Only the 14 server candidate spell IDs are authored; the server's live session allowlist must still decide actual eligibility. Existing raycasts and ground placement are excluded. Ordinary bus repair may remove experimental sender tags; rerun prototype after repair. Stable release metadata/checksum deliberately untouched; branch is not packageable as stable and must not be merged until release metadata and migration are updated.
