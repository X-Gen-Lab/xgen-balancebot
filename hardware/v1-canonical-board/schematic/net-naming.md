# V1 Net Naming Rules

Net names must be stable across schematic, PCB, firmware board configuration, factory test scripts, and release records.

## Prefixes

| Prefix | Domain | Examples |
| --- | --- | --- |
| `PWR_` | Power rails and enables | `PWR_BAT`, `PWR_VMOT`, `PWR_5V`, `PWR_3V3` |
| `SNS_` | Analog or digital sensing | `SNS_VBAT_ADC`, `SNS_IBUS`, `SNS_NTC_PWR` |
| `MOT_` | Motor power and control | `MOT_L_PWM`, `MOT_L_EN`, `MOT_R_FAULT` |
| `ENC_` | Encoder signals | `ENC_L_A`, `ENC_L_B`, `ENC_R_A`, `ENC_R_B` |
| `IMU_` | IMU signals | `IMU_SPI_SCK`, `IMU_CS`, `IMU_INT` |
| `COM_` | External communication | `COM_CANH`, `COM_RS485_DE`, `COM_UART_DBG_TX` |
| `DBG_` | Debug and rescue | `DBG_SWDIO`, `DBG_SWCLK`, `DBG_NRST` |
| `SAFE_` | Safety state and fault signals | `SAFE_ESTOP_IN`, `SAFE_MOTOR_KILL`, `SAFE_FAULT_LATCH` |
| `TP_` | Named test point aliases | `TP_PWR_3V3`, `TP_SAFE_ESTOP` |

## Power Nets

Use explicit rail names:

- `PWR_BAT`
- `PWR_BAT_PROT`
- `PWR_VMOT`
- `PWR_5V`
- `PWR_3V3`
- `GND`
- `CHASSIS_GND` if a chassis reference is used

Avoid ambiguous names such as `VCC`, `VIN`, `12V`, or `3V3A` unless they are documented aliases.

## Active Polarity

- Use `_N` for active-low digital nets, for example `DBG_NRST_N`.
- Do not use mixed conventions like `RESET`, `nRESET`, and `RST#` in the same design.
- Fault inputs should state polarity in notes even when the net name is neutral.

## Safety Nets

Safety-related nets must use stable names:

- `SAFE_ESTOP_IN`
- `SAFE_DRIVER_FAULT_L`
- `SAFE_DRIVER_FAULT_R`
- `SAFE_MOTOR_EN_L`
- `SAFE_MOTOR_EN_R`
- `SAFE_MOTOR_KILL`

These nets must have test access or a documented observation path.

## Firmware Mapping

When a net maps to Zephyr board configuration, use the same semantic name in comments or labels:

- `MOT_L_PWM` -> left motor PWM channel.
- `ENC_L_A/B` -> left encoder counter inputs.
- `IMU_INT` -> IMU interrupt GPIO.
- `SNS_VBAT_ADC` -> battery ADC channel.

## Factory Test Mapping

Factory test scripts should refer to the semantic net group, not final MCU pin numbers:

- `power.3v3`
- `safety.estop`
- `motor.left_pwm`
- `encoder.right_ab`
- `comm.can_loopback`

Final pin numbers are release data, not high-level test semantics.
