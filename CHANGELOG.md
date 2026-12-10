# Changelog

## [1.2.0] - 2026-12-10

### Added
- Stable Java 26.4 support in `Flesh2Leather-1.20.2-26.4.zip`.
- Extend the modern pack and its furnace and smoker recipe overlay through data pack format 129.0.

Verified on a vanilla Java 26.4 server that the pack loads and both the furnace
and smoker turn one rotten flesh into one leather.

## [1.1.0] - 2026-10-13

### Added
- Separate preview ZIP for Java 26.4 Snapshots 1–4, capped at data pack format 124.0.
- Explicit snapshot format checks, including Snapshot 2's minor format 122.1.
- Snapshot recipes compared with the furnace and smoker recipes in all four vanilla client archives.

Stable Java compatibility remains 1.13–26.3, and the eleven stable ZIPs are unchanged.
This is a compatibility-only update with unchanged recipes. Snapshot schemas and
metadata were verified; snapshot gameplay has not been manually tested.

## [1.0.0] - 2026-09-21

### Added
- Rotten flesh to leather furnace recipe, with smoker support from Java 1.14.
- Ten legacy packs for Java 1.13 through 1.20.1 and a ranged pack for 1.20.2 through 26.3.
- Reproducible builds, recipe and archive validation, SHA-256 checksums, and an all-versions bundle.
- Continuous integration and tagged GitHub releases.
- Shared Flesh2Leather project icon, included as `pack.png` in every datapack ZIP.

### Fixed
- Use the unnamespaced `smelting` recipe type required by Minecraft 1.13.
- Validate the 1.13 serializer separately from 1.14, which shares pack format 4.
