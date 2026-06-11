# V1 Schematic Page Plan

This plan defines the first schematic sheet structure for the V1 canonical board. It should be kept stable enough that review comments can reference sheet names without ambiguity.

## Sheet List

| Sheet | Scope | Review Focus |
| --- | --- | --- |
| `00_title_revision` | Title block, version, release notes | Version traceability |
| `01_power_input_protection` | Battery input, fuse, reverse protection, TVS, E-stop power path | Safety and surge handling |
| `02_power_rails` | VMOT, 5V, 3V3 regulators and rail monitoring | Load split, noise, test points |
| `03_mcu_core` | STM32H743/H750, clock, reset, boot, SWD, debug UART | Bring-up and rescue paths |
| `04_motor_left` | Left motor driver, EN/PWM/DIR/FAULT, output connector | Safety gate and current path |
| `05_motor_right` | Right motor driver, EN/PWM/DIR/FAULT, output connector | Symmetry and fault behavior |
| `06_encoder_inputs` | Left/right AB encoder inputs and supply | Direction, protection, filtering |
| `07_imu_sensors` | SPI IMU, INT, optional low-speed sensor buses | Noise isolation and orientation |
| `08_communication` | USB-C, CAN FD, RS485, UART expansion | ESD, termination, direction control |
| `09_storage_hmi` | SPI Flash, OLED, LEDs, buttons, buzzer | Non-safety resource usage |
| `10_factory_test` | Test points, loopback hooks, fault injection hooks | DFT and factory mode |
| `11_mechanical_notes` | Connector notes, mounting, keepouts, harness notes | PCB and assembly constraints |

## Cross-Sheet Rules

- Safety nets must be visible on the sheet where they enter and on the sheet where they act.
- Motor enable nets must be traceable from MCU / safety gate to driver shutdown.
- Power sense nets must be traceable from source, through filtering, to MCU ADC.
- External connector sheets must show protection and test access.
- Test points should reference the same net names used in `net-naming.md`.
- Sheet-level owned/imported/exported nets are drafted in `sheet-net-draft.md`.
- The canonical first-pass net list is tracked in `signal-inventory.md`.

## Review Output

Each sheet review should record:

- Pass / action / blocked status.
- Open risks.
- Changed nets.
- Affected firmware configuration.
- Affected factory test step.
