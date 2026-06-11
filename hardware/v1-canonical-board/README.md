# V1 Canonical Board

V1 is the STM32H743/H750 functional BalanceBot-X control board.

## Engineering Files

| Path | Purpose |
| --- | --- |
| `board-contract.md` | Board-level frozen scope and reference contracts |
| `schematic/` | Future schematic source, sheet plan, net naming, signal inventory, net draft, and review records |
| `pcb/` | Future PCB source and layout constraints |
| `bom/` | Critical parts and future BOM exports |
| `release/` | Manufacturing release manifest and future release package |

## Required Blocks

- 3S/4S battery input and protected power tree.
- Two brushed DC motor channels.
- Two AB encoder inputs.
- SPI IMU.
- USB-C CDC.
- CAN FD.
- RS485.
- UART debug.
- SWD.
- Emergency stop.
- W25Q64 SPI Flash.
- Factory test points.
