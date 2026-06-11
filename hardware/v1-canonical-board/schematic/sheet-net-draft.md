# V1 Sheet Net Draft

This draft maps each schematic sheet to the nets it owns, imports, and exports. It is intended to make schematic capture deterministic before final pinout is frozen.

## `01_power_input_protection`

| Type | Nets |
| --- | --- |
| Owns | `PWR_BAT`, `PWR_BAT_PROT`, `SAFE_ESTOP_IN` |
| Exports | `PWR_BAT_PROT`, `SAFE_ESTOP_IN` |
| Imports | `GND`, optional `CHASSIS_GND` |
| Test | `TP_PWR_BAT`, `TP_SAFE_ESTOP` |

Review focus:

- Fuse, reverse protection, TVS, and E-stop path are visible.
- E-stop can be observed without host or ROS2.

## `02_power_rails`

| Type | Nets |
| --- | --- |
| Owns | `PWR_VMOT`, `PWR_5V`, `PWR_3V3`, `SNS_VBAT_ADC`, `SNS_IBUS`, `SNS_NTC_PWR` |
| Exports | `PWR_VMOT`, `PWR_5V`, `PWR_3V3`, safety samples |
| Imports | `PWR_BAT_PROT`, `SAFE_ESTOP_IN`, `GND` |
| Test | `TP_PWR_VMOT`, `TP_PWR_5V`, `TP_PWR_3V3` |

Review focus:

- Power rails are separated by load class.
- Safety sampling has filter and protection.

## `03_mcu_core`

| Type | Nets |
| --- | --- |
| Owns | `DBG_SWDIO`, `DBG_SWCLK`, `DBG_NRST_N`, `DBG_BOOT0`, `SAFE_MOTOR_KILL` |
| Exports | motor control, IMU SPI, Flash SPI, UART/CAN/RS485 MCU-side nets |
| Imports | `PWR_3V3`, safety samples, fault inputs, encoder inputs, IMU INT |
| Test | SWD, reset, boot, debug UART, selected safety observe points |

Review focus:

- Boot, reset, SWD, UART rescue, watchdog defaults.
- Motor outputs default disabled after reset.

## `04_motor_left`

| Type | Nets |
| --- | --- |
| Owns | `MOT_L_OUT_P`, `MOT_L_OUT_N`, `SAFE_DRIVER_FAULT_L`, optional `SNS_NTC_DRV_L` |
| Exports | left driver fault, optional temperature |
| Imports | `PWR_VMOT`, `PWR_3V3`, `MOT_L_PWM`, `MOT_L_DIR`, `MOT_L_EN`, `SAFE_MOTOR_KILL` |
| Test | `TP_MOT_L_PWM`, left EN, left FAULT, motor output pads |

Review focus:

- Safety gate can disable driver.
- Fault and current behavior can be observed.

## `05_motor_right`

| Type | Nets |
| --- | --- |
| Owns | `MOT_R_OUT_P`, `MOT_R_OUT_N`, `SAFE_DRIVER_FAULT_R`, optional `SNS_NTC_DRV_R` |
| Exports | right driver fault, optional temperature |
| Imports | `PWR_VMOT`, `PWR_3V3`, `MOT_R_PWM`, `MOT_R_DIR`, `MOT_R_EN`, `SAFE_MOTOR_KILL` |
| Test | `TP_MOT_R_PWM`, right EN, right FAULT, motor output pads |

Review focus:

- Mirrors left motor behavior.
- Does not silently use different polarity or protection.

## `06_encoder_inputs`

| Type | Nets |
| --- | --- |
| Owns | `ENC_L_A`, `ENC_L_B`, `ENC_R_A`, `ENC_R_B`, `PWR_VENC` |
| Exports | encoder A/B signals to MCU |
| Imports | `PWR_3V3` or `PWR_5V`, `GND` |
| Test | encoder A/B probe pads |

Review focus:

- Input protection and filtering do not break encoder timing.
- Direction can be verified in bring-up.

## `07_imu_sensors`

| Type | Nets |
| --- | --- |
| Owns | IMU device-side SPI and `IMU_INT` |
| Exports | `IMU_SPI_MISO`, `IMU_INT` |
| Imports | `PWR_3V3`, `IMU_SPI_SCK`, `IMU_SPI_MOSI`, `IMU_CS_N` |
| Test | `TP_IMU_INT`, optional SPI test pads |

Review focus:

- IMU is on the highest-priority sensor path.
- INT and power quality are reviewable.

## `08_communication`

| Type | Nets |
| --- | --- |
| Owns | `COM_USB_DP`, `COM_USB_DM`, `COM_CANH`, `COM_CANL`, `COM_RS485_A`, `COM_RS485_B` |
| Exports | connector-side protected bus nets |
| Imports | MCU-side USB, CAN, RS485, UART nets; `PWR_3V3`, `PWR_5V` if required |
| Test | USB D+/D-, CANH/CANL, RS485 A/B/DE, debug UART |

Review focus:

- ESD and termination are near connectors.
- Host and ROS2 cannot access raw motor control.

## `09_storage_hmi`

| Type | Nets |
| --- | --- |
| Owns | `FLASH_CS_N`, HMI I2C device-side nets, LED/button/buzzer nets |
| Exports | Flash MISO and HMI inputs |
| Imports | `PWR_3V3`, optional `PWR_5V`, Flash SPI, I2C |
| Test | Flash SPI pads where practical |

Review focus:

- Flash does not share the critical IMU SPI path.
- HMI does not consume safety-critical resources.

## `10_factory_test`

| Type | Nets |
| --- | --- |
| Owns | `TP_*` aliases and fixture contact definitions |
| Exports | test point list to PCB and release package |
| Imports | all P0/P1 safety, power, comms, motor, and sensor nets |
| Test | all P0/P1 points |

Review focus:

- Factory test can run without normal balance control.
- Safety and power points are reachable after assembly.

## `11_mechanical_notes`

| Type | Nets |
| --- | --- |
| Owns | connector labels, keepout notes, harness orientation notes |
| Exports | PCB and assembly constraints |
| Imports | connector groups from power, motor, encoder, comms, debug |
| Test | mechanical access notes for fixtures |

Review focus:

- Connectors are keyable or clearly marked.
- Debug, test, and maintenance paths remain accessible.
