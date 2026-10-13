# Java 26.4 snapshot compatibility

Checked October 13, 2026. Mojang's [launcher manifest](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json)
lists 26.3 as the latest release and 26.4-snapshot-4 as the latest snapshot.
The stable 1.20.2–26.3 pack is unchanged.
Version 1.1.0 ships this separate snapshot preview as a compatibility-only update.
Manual gameplay checks are recommended but are not a release prerequisite when
recipe behavior is unchanged and schema, metadata, archive, and regression checks pass.

| Snapshot | Data pack format | Schema review | In-game furnace/smoker |
| --- | --- | --- | --- |
| 26.4-snapshot-1 | 122.0 | Passed | Not performed |
| 26.4-snapshot-2 | 122.1 | Passed | Not performed |
| 26.4-snapshot-3 | 123.0 | Passed | Not performed |
| 26.4-snapshot-4 | 124.0 | Passed | Not performed |

The client archives were downloaded from the URLs in Mojang's version metadata
and checked against its SHA-1 digests before inspection. Their `version.json`
files confirm the formats above. The following vanilla recipes were inspected
in all four archives:

- `data/minecraft/recipe/cooked_beef.json`
- `data/minecraft/recipe/cooked_beef_from_smoking.json`

All four use namespaced serializer types, a string ingredient, an `id` result
object, and `cookingtime: 200` for both furnace and smoker. Flesh2Leather's preview
uses that structure with rotten flesh, leather, category `misc`, and 0.35 XP.
Recipe data inspection is not an in-game test of fuel behavior or duration.

| Snapshot | Verified client archive SHA-1 |
| --- | --- |
| 1 | `99dea8ec5ae3c5adc7d246061a90960e7d8441c3` |
| 2 | `57390e151851510972714846a752c6b8307f7fae` |
| 3 | `96611d3cbefeae43527552fd008a7031b6f46e71` |
| 4 | `ac783fa45b137dd545c7ffb76bbd595ea85fda0a` |

## Manual verification

For each snapshot, create a fresh test world and install only
`Flesh2Leather-26.4-snapshot-1-4.zip`. Enable/reload the pack and inspect the log
for errors. With normal tick speed and coal fuel, confirm one rotten flesh is
consumed for one leather after 10 seconds in a furnace and 5 seconds in a smoker.
Repeat after reopening the world. Record the actual result before changing the
table to Passed. Prism should select Java 25 for these snapshots.

The preview's metadata is capped at `[124, 0]`, not all minor revisions of 124.
No compatibility claim is made for unreviewed snapshots or the final 26.4 release.

## Technical release notes

- [Snapshot 1](https://www.minecraft.net/en-us/article/minecraft-26-4-snapshot-1)
- [Snapshot 2](https://www.minecraft.net/en-us/article/minecraft-26-4-snapshot-2)
- [Snapshot 3](https://www.minecraft.net/nb-no/article/minecraft-26-4-snapshot-3)
- [Snapshot 4](https://www.minecraft.net/en-us/article/minecraft-26-4-snapshot-4)
