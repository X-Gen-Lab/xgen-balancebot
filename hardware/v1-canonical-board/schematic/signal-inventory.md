# V1 Schematic Signal Inventory

This inventory lists the first-pass signals that must appear in the V1 schematic. It is not a final pinout. It is the bridge between the interface matrix, schematic sheets, firmware board target, and factory tests.

## Power and Ground

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `PWR_BAT` | `01_power_input_protection` | input protection only | Raw battery input before protection |
| `PWR_BAT_PROT` | `01_power_input_protection` | `02_power_rails`, sense path | Protected battery node |
| `PWR_VMOT` | `01_power_input_protection` / `02_power_rails` | motor sheets, test sheet | Motor rail, safety-relevant |
| `PWR_5V` | `02_power_rails` | comms, HMI, expansion, test | Peripheral rail |
| `PWR_3V3` | `02_power_rails` | MCU, IMU, Flash, logic, test | Main logic rail |
| `GND` | board-wide | board-wide | Primary reference ground |
| `CHASSIS_GND` | mechanical / input | external connector protection | Optional, if chassis reference is implemented |

## Safety and Sensing

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `SAFE_ESTOP_IN` | `01_power_input_protection` / connector | `03_mcu_core`, `10_factory_test` | E-stop observation input |
| `SAFE_MOTOR_KILL` | `03_mcu_core` / safety gate | `04_motor_left`, `05_motor_right`, test | High-priority motor disable path |
| `SAFE_DRIVER_FAULT_L` | `04_motor_left` | `03_mcu_core`, test | Left driver fault |
| `SAFE_DRIVER_FAULT_R` | `05_motor_right` | `03_mcu_core`, test | Right driver fault |
| `SNS_VBAT_ADC` | `02_power_rails` | `03_mcu_core`, test | Battery voltage sample |
| `SNS_IBUS` | `02_power_rails` / motor current monitor | `03_mcu_core`, test | Bus or motor current sample |
| `SNS_NTC_PWR` | `02_power_rails` | `03_mcu_core`, test | Power area temperature |
| `SNS_NTC_DRV_L` | `04_motor_left` | `03_mcu_core`, test | Optional left driver temperature |
| `SNS_NTC_DRV_R` | `05_motor_right` | `03_mcu_core`, test | Optional right driver temperature |

## MCU Core and Debug

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `DBG_SWDIO` | `03_mcu_core` | debug connector | SWD data |
| `DBG_SWCLK` | `03_mcu_core` | debug connector | SWD clock |
| `DBG_NRST_N` | `03_mcu_core` | debug connector, test | Active-low reset |
| `DBG_BOOT0` | `03_mcu_core` | boot strap / test | Recovery boot |
| `COM_UART_DBG_TX` | `03_mcu_core` | debug connector / comm sheet | Rescue UART TX |
| `COM_UART_DBG_RX` | `03_mcu_core` | debug connector / comm sheet | Rescue UART RX |

## Motor and Encoder

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `MOT_L_PWM` | `03_mcu_core` | `04_motor_left`, test | Left motor PWM |
| `MOT_L_DIR` | `03_mcu_core` | `04_motor_left`, test | Left motor direction |
| `MOT_L_EN` | `03_mcu_core` / safety gate | `04_motor_left`, test | Left motor enable |
| `MOT_L_OUT_P` | `04_motor_left` | motor connector | Left motor output positive |
| `MOT_L_OUT_N` | `04_motor_left` | motor connector | Left motor output negative |
| `MOT_R_PWM` | `03_mcu_core` | `05_motor_right`, test | Right motor PWM |
| `MOT_R_DIR` | `03_mcu_core` | `05_motor_right`, test | Right motor direction |
| `MOT_R_EN` | `03_mcu_core` / safety gate | `05_motor_right`, test | Right motor enable |
| `MOT_R_OUT_P` | `05_motor_right` | motor connector | Right motor output positive |
| `MOT_R_OUT_N` | `05_motor_right` | motor connector | Right motor output negative |
| `ENC_L_A` | encoder connector | `06_encoder_inputs`, `03_mcu_core`, test | Left encoder A |
| `ENC_L_B` | encoder connector | `06_encoder_inputs`, `03_mcu_core`, test | Left encoder B |
| `ENC_R_A` | encoder connector | `06_encoder_inputs`, `03_mcu_core`, test | Right encoder A |
| `ENC_R_B` | encoder connector | `06_encoder_inputs`, `03_mcu_core`, test | Right encoder B |
| `PWR_VENC` | `02_power_rails` | encoder connectors | Encoder supply, 3V3 or 5V by design |

## IMU, Storage, and HMI

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `IMU_SPI_SCK` | `03_mcu_core` | `07_imu_sensors`, test | Primary IMU clock |
| `IMU_SPI_MISO` | IMU | `03_mcu_core`, test | Primary IMU MISO |
| `IMU_SPI_MOSI` | `03_mcu_core` | `07_imu_sensors`, test | Primary IMU MOSI |
| `IMU_CS_N` | `03_mcu_core` | `07_imu_sensors`, test | IMU chip select |
| `IMU_INT` | IMU | `03_mcu_core`, test | IMU interrupt |
| `FLASH_SPI_SCK` | `03_mcu_core` | `09_storage_hmi` | SPI Flash clock |
| `FLASH_SPI_MISO` | Flash | `03_mcu_core` | SPI Flash MISO |
| `FLASH_SPI_MOSI` | `03_mcu_core` | `09_storage_hmi` | SPI Flash MOSI |
| `FLASH_CS_N` | `03_mcu_core` | `09_storage_hmi` | SPI Flash chip select |
| `HMI_I2C_SCL` | `03_mcu_core` | `09_storage_hmi`, expansion | OLED / low-speed bus |
| `HMI_I2C_SDA` | `03_mcu_core` | `09_storage_hmi`, expansion | OLED / low-speed bus |

## Communication

| Net | Source Sheet | Consumer Sheets | Notes |
| --- | --- | --- | --- |
| `COM_USB_DP` | USB-C connector | `03_mcu_core`, protection | USB D+ |
| `COM_USB_DM` | USB-C connector | `03_mcu_core`, protection | USB D- |
| `COM_USB_VBUS_SENSE` | USB-C connector | `03_mcu_core` | VBUS detect |
| `COM_CAN_TX` | `03_mcu_core` | CAN transceiver | MCU CAN TX |
| `COM_CAN_RX` | CAN transceiver | `03_mcu_core` | MCU CAN RX |
| `COM_CANH` | CAN transceiver | CAN connector, test | CAN high |
| `COM_CANL` | CAN transceiver | CAN connector, test | CAN low |
| `COM_RS485_TX` | `03_mcu_core` | RS485 transceiver | UART TX |
| `COM_RS485_RX` | RS485 transceiver | `03_mcu_core` | UART RX |
| `COM_RS485_DE` | `03_mcu_core` | RS485 transceiver, test | Direction enable |
| `COM_RS485_A` | RS485 transceiver | RS485 connector, test | Bus A |
| `COM_RS485_B` | RS485 transceiver | RS485 connector, test | Bus B |

## Test Point Aliases

| Alias | Underlying Net | Access Class |
| --- | --- | --- |
| `TP_PWR_BAT` | `PWR_BAT_PROT` | P0 |
| `TP_PWR_VMOT` | `PWR_VMOT` | P0 |
| `TP_PWR_5V` | `PWR_5V` | P0 |
| `TP_PWR_3V3` | `PWR_3V3` | P0 |
| `TP_SAFE_ESTOP` | `SAFE_ESTOP_IN` | P0 |
| `TP_SAFE_MOTOR_KILL` | `SAFE_MOTOR_KILL` | P0 |
| `TP_IMU_INT` | `IMU_INT` | P1 |
| `TP_MOT_L_PWM` | `MOT_L_PWM` | P1 |
| `TP_MOT_R_PWM` | `MOT_R_PWM` | P1 |
| `TP_CANH` | `COM_CANH` | P1 |
| `TP_CANL` | `COM_CANL` | P1 |
| `TP_RS485_A` | `COM_RS485_A` | P1 |
| `TP_RS485_B` | `COM_RS485_B` | P1 |

## Open Decisions

- Final MCU pin numbers.
- Encoder supply voltage.
- Exact motor driver fault polarity.
- Whether motor current is measured per motor or at the bus level for V1.
- Whether chassis ground is implemented as a distinct node.
