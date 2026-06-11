# V1 Critical Parts

This file tracks part classes that require explicit review before manufacturing release.

| Class | Baseline | Alternate Rule | Must Review |
| --- | --- | --- | --- |
| MCU | STM32H743 / STM32H750 | Same required peripherals and Zephyr support | Package, power, boot, debug, availability |
| IMU | ICM-42688-P | BMI088 or equivalent SPI IMU | Noise, INT, driver support, orientation |
| Motor driver | DRV8871 direction | Current-rated equivalent | Stall current, thermal, fault output |
| Current monitor | INA226 direction | Equivalent monitor or ADC path | Shunt rating, bandwidth, calibration |
| CAN transceiver | TCAN1042 direction | CAN FD capable equivalent | ESD, standby, termination |
| RS485 transceiver | MAX3485 direction | 3V3 equivalent | DE/RE behavior, ESD, termination |
| SPI Flash | W25Q64 direction | Equivalent SPI NOR | Capacity, voltage, erase/write behavior |
| Regulators | Synchronous buck direction | Equivalent with margin | Load, ripple, thermal, availability |
| Protection | Fuse, reverse protection, TVS | Equivalent protection class | Ratings, trip behavior, package |

## Release Rule

No critical part can be marked production-ready without:

- Datasheet reviewed.
- Footprint checked.
- Sourcing checked.
- Test or inspection method defined.
- Firmware or calibration impact recorded.
