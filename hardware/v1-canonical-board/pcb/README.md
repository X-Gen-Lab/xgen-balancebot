# PCB

This directory will hold V1 PCB layout source files and PCB-facing constraints.

## Expected Files

| File | Purpose |
| --- | --- |
| `layout-constraints.md` | Board-level placement, routing, DFM, and DFT constraints |
| `*.kicad_pcb` or equivalent | Future PCB layout source files |

## Entry Criteria

- Schematic review is passed or all PCB-blocking issues are closed.
- Board outline, mounting holes, connector zones, and keepouts are defined.
- Test point access class is known.

## Exit Criteria

- PCB layout review passes.
- Gerber and drill output can be generated.
- Release package manifest can be filled.
