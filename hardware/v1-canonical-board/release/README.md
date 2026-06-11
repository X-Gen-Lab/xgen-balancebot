# Release

This directory will hold manufacturing release artifacts for V1.

## Expected Files

| File | Purpose |
| --- | --- |
| `release-manifest.md` | Release package manifest and sign-off fields |
| `notes/` | Future release notes |
| Generated output | Future Gerber, drill, BOM, assembly and test exports |

## Release Rule

The release directory is not a dumping ground. Every file placed here must be:

- Versioned.
- Traceable to a commit.
- Identified as source, generated, or external.
- Referenced by the release manifest.
