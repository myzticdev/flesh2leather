# Maintenance policy

These requirements apply to every project change and release:

- Public developer identity: `myzticdev`; project: `Flesh2Leather`; namespace: `flesh2leather`.
- Keep source, documentation, commits, release notes, workflows, metadata, and artifacts focused on functionality and ordinary project maintenance.
- Do not add tool attribution, authorship provenance, signatures, watermarks, hidden metadata, or references to machine authorship or development assistants.
- Review all repository text, hidden files, and archive members for that policy before completing a change.
- Maintain only the rotten-flesh-to-leather furnace and smoker recipes. Add no unrelated gameplay content.
- Edit `src/` and rebuild; never edit `dist/` by hand or commit release archives, caches, or machine-specific files.
- Check version-specific metadata and schemas, run the build, and record in-game checks honestly before expanding compatibility claims.
- Aim to support the latest published Java release and snapshot. Check Mojang's current version manifest and vanilla recipe data for each update; never claim future versions in advance.
- Compatibility-only updates with unchanged recipe behavior may ship after schema, metadata, archive, and regression checks pass. Manual gameplay testing is recommended but is not a release prerequisite for these updates; state when it has not been performed.
- Keep snapshot downloads separate from stable downloads and track user-reported compatibility issues.
