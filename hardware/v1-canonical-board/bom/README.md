# BOM

This directory will hold V1 bill-of-materials working files.

## Expected Files

| File | Purpose |
| --- | --- |
| `critical-parts.md` | Critical part classes, alternates, and review notes |
| Generated BOM files | Future export from schematic / EDA tools |

## BOM Rules

- Critical parts must map back to `component-selection-baseline.md`.
- Alternates must preserve electrical intent and safety behavior.
- Motor driver and power parts must be reviewed against actual load current.
- Do not treat validation modules as final production parts unless explicitly released.
