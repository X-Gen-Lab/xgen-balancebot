# Hardware

This directory tracks BalanceBot-X hardware planning and future design files.

## Versions

| Directory | Purpose |
| --- | --- |
| `v0-validation-board` | Development board and module-based validation |
| `v1-canonical-board` | STM32H743/H750 functional robot control board |
| `interfaces` | Connector and signal interface notes |
| `production-test` | Test points, factory mode, calibration, and logs |

## Read First

- [Hardware realization path](../docs/zh-CN/hardware/implementation-path.md)
- [Schematic pre-review package](../docs/zh-CN/hardware/schematic-pre-review-package.md)
- [V1 component selection baseline](../docs/zh-CN/hardware/component-selection-baseline.md)
- [Schematic review checklist](../docs/zh-CN/hardware/schematic-review-checklist.md)
- [V1 pin candidate map](../docs/zh-CN/hardware/v1-pin-candidate-map.md)
- [V1 interface matrix](../docs/zh-CN/hardware/interface-matrix.md)
- [Safety threshold and timing budget](../docs/zh-CN/hardware/safety-threshold-budget.md)
- [Test point layout sketch](../docs/zh-CN/hardware/test-point-layout-sketch.md)
- [V1 physical realization](../docs/zh-CN/hardware/v1-physical-realization.md)
- [V1 final acceptance](../docs/zh-CN/hardware/v1-final-acceptance.md)
- [V1 engineering files](../docs/zh-CN/hardware/v1-engineering-files.md)
- [PCB stackup and layout](../docs/zh-CN/hardware/pcb-stackup-and-layout.md)
- [Assembly, harness and fixture](../docs/zh-CN/hardware/assembly-harness-and-fixture.md)
- [PCB release package](../docs/zh-CN/hardware/pcb-release-package.md)
- [PCB release checklist](../docs/zh-CN/hardware/pcb-release-checklist.md)
- [V1 interface matrix](../docs/zh-CN/hardware/interface-matrix.md)

## V1 Hardware Scope

- Two brushed DC motor channels.
- Two AB encoder inputs.
- SPI IMU.
- Power input, protection, sensing, and rails.
- USB-C, CAN FD, RS485, UART debug, SWD.
- Factory test points and fault export path.

V1 hardware documentation lives in `docs/zh-CN/hardware`.
