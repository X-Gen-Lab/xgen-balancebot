# V1 Board Contract

This file is the engineering entry point for the V1 canonical board. It keeps the board-level contract close to future schematic and PCB files, while the full design rationale remains in `docs/zh-CN/hardware`.

## Board Identity

| Item | Value |
| --- | --- |
| Product name | BalanceBot-X |
| Repository board name | v1-canonical-board |
| Primary MCU | STM32H743 / STM32H750 |
| Primary RTOS target | Zephyr |
| First robot target | Two-wheel self-balancing base |
| Release status | Pre-schematic freeze |

## Frozen V1 Scope

- 3S/4S battery input.
- Protected VMOT / 12V, 5V, and 3V3 rails.
- Two brushed DC motor channels.
- Two AB encoder inputs.
- SPI IMU with interrupt.
- USB-C CDC, CAN FD, RS485, debug UART, and SWD.
- E-stop input and safety-gated motor enable.
- W25Q64-class SPI Flash.
- Factory test points and release package structure.

## Not Frozen Yet

- Final STM32 package and pin numbers.
- Connector part numbers and pin order.
- PCB outline and mounting hole coordinates.
- Final motor driver current rating.
- Final production BOM.

## Reference Documents

- `docs/zh-CN/hardware/component-selection-baseline.md`
- `docs/zh-CN/hardware/schematic-review-checklist.md`
- `docs/zh-CN/hardware/v1-pin-candidate-map.md`
- `docs/zh-CN/hardware/interface-matrix.md`
- `docs/zh-CN/hardware/safety-threshold-budget.md`
- `docs/zh-CN/hardware/pcb-release-package.md`

## Engineering Rule

If a schematic, PCB, BOM, or release file conflicts with the docs above, the conflict must be resolved before layout or manufacturing release. Do not silently let generated artifacts drift from the board contract.

## Schematic Readiness

Before drawing the first schematic source file, confirm:

- `schematic/page-plan.md` matches the intended sheet split.
- `schematic/net-naming.md` is used for all safety, power, motor, sensor, communication, and test nets.
- `schematic/signal-inventory.md` contains every first-pass cross-sheet signal.
- `schematic/sheet-net-draft.md` describes which sheet owns, imports, and exports each critical net group.
