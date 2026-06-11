# V1 PCB Layout Constraints

This file keeps board-local layout constraints close to future PCB source files. The full rationale is in `docs/zh-CN/hardware/pcb-stackup-and-layout.md`.

## Placement Zones

| Zone | Contents | Constraint |
| --- | --- | --- |
| Power input | Fuse, reverse protection, TVS, E-stop path | Close to battery connector |
| Power conversion | Buck regulators, filtering, rail test points | Away from IMU and ADC sense inputs |
| MCU core | MCU, clock, reset, SWD, debug UART | Central enough for short critical routes |
| IMU | IMU and local decoupling | Away from motor current loops and DCDC switch nodes |
| Motor left/right | Driver, output connector, current path | High current loops short and local |
| Communication | USB-C, CAN, RS485, ESD | Protection close to connector |
| Factory test | P0/P1 test points | Accessible after assembly |

## Routing Priorities

1. Power and safety shutdown paths.
2. IMU SPI and INT.
3. Encoder A/B inputs.
4. ADC sense routes.
5. USB / CAN / RS485 physical layer routes.
6. Motor PWM / DIR / EN / FAULT.
7. HMI and expansion signals.

## Keepout Rules

- Do not route IMU signals across motor current return paths.
- Do not place DCDC switch nodes near IMU, ADC dividers, or crystal circuits.
- Do not hide SWD, debug UART, reset, or boot access under mechanical parts.
- Do not place P0 safety test points where a fixture cannot reach them.

## Review Gate

PCB layout cannot enter release if:

- Motor current paths cross control or IMU zones without a justified return path.
- Safety shutdown nets are not traceable.
- P0/P1 test points are inaccessible.
- External connectors lack protection strategy.
- Mounting holes or harness exits conflict with connectors or test access.
