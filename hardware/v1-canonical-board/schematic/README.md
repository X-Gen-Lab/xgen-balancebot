# Schematic

This directory will hold V1 schematic source files and schematic-facing review notes.

## Expected Files

| File | Purpose |
| --- | --- |
| `page-plan.md` | Schematic sheet structure and block ownership |
| `net-naming.md` | Net naming rules used by schematic, PCB, firmware, and test |
| `signal-inventory.md` | First-pass signal list shared by schematic, firmware, and factory test |
| `sheet-net-draft.md` | Per-sheet owned/imported/exported net draft |
| `review-record-template.md` | Review output template for schematic sign-off |
| `*.kicad_sch` or equivalent | Future schematic source files |

## Entry Criteria

- Component baseline is accepted.
- Interface matrix is accepted.
- Safety threshold budget is accepted.
- Pin candidate map is ready for schematic mapping.

## Exit Criteria

- All sheets match the page plan.
- Critical nets follow the naming rules.
- Review checklist has no blocking issue.
- PCB layout can start with traceable constraints.
