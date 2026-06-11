# V1 Interface Matrix

This matrix records the functional and electrical intent for BalanceBot-X V1 interfaces. It does not freeze final connector models, pin numbers, or PCB placement.

## Freeze Level

| Level | Meaning |
| --- | --- |
| Functional intent | Required signals and behavior are fixed for V1 review. |
| Electrical intent | Voltage domain, protection direction, and test access are fixed. |
| Mechanical TBD | Connector model, pin order, and placement remain open until schematic and PCB review. |

## Power

| Interface | Signals | Direction | Voltage domain | Safety critical | Test access |
| --- | --- | --- | --- | --- | --- |
| Battery input | BAT+, BAT-, chassis/reference GND | Input | 3S/4S battery | Yes | BAT+, BAT-, protected BAT |
| Motor rail | VMOT/12V, GND | Output/internal | Battery derived | Yes | VMOT, motor GND |
| Logic rails | 5V, 3V3, GND | Output/internal | Regulated | Yes | 5V, 3V3, GND |
| Power sense | VBAT_ADC, CURRENT_SENSE, NTC | Input to MCU | 3V3 ADC | Yes | ADC node after protection/filter |

## Motor

| Interface | Signals | Direction | Voltage domain | Safety critical | Test access |
| --- | --- | --- | --- | --- | --- |
| Motor left | MOTOR_L+, MOTOR_L- | Output | VMOT | Yes | Motor output pads |
| Motor right | MOTOR_R+, MOTOR_R- | Output | VMOT | Yes | Motor output pads |
| Driver control | PWM_L/R, DIR_L/R, EN_L/R, FAULT_L/R | MCU to/from driver | 3V3 logic | Yes | PWM, EN, FAULT |
| Current monitor | IMOT or IBUS sense | Input to MCU | 3V3 ADC/I2C | Yes | Sense output |

## Encoder

| Interface | Signals | Direction | Voltage domain | Safety critical | Test access |
| --- | --- | --- | --- | --- | --- |
| Encoder left | ENC_L_A, ENC_L_B, VENC, GND | Input | 3V3 or 5V tolerant by design | Control critical | A/B probe pads |
| Encoder right | ENC_R_A, ENC_R_B, VENC, GND | Input | 3V3 or 5V tolerant by design | Control critical | A/B probe pads |

## IMU and Sensor

| Interface | Signals | Direction | Voltage domain | Safety critical | Test access |
| --- | --- | --- | --- | --- | --- |
| Primary IMU | SPI_SCK, SPI_MISO, SPI_MOSI, IMU_CS, IMU_INT | Bidirectional/input | 3V3 | Control critical | SPI and INT pads |
| Low-speed sensor bus | I2C_SCL, I2C_SDA, 3V3/5V, GND | Bidirectional | 3V3 or 5V per module | No | I2C pads |
| Expansion SPI | SPI_SCK, MISO, MOSI, CS, 3V3, GND | Bidirectional | 3V3 | No | SPI pads |

## Communication

| Interface | Signals | Direction | Voltage domain | Safety critical | Test access |
| --- | --- | --- | --- | --- | --- |
| USB-C | D+, D-, CC, VBUS sense, GND | Bidirectional | USB | No direct control | USB test pads |
| CAN FD | CANH, CANL, STB/EN optional | Bidirectional | CAN physical layer | Platform critical | CANH/CANL pads |
| RS485 | A, B, DE, RE optional | Bidirectional | RS485 physical layer | No direct control | A/B/DE pads |
| UART debug | TX, RX, GND | Bidirectional | 3V3 logic | Rescue/debug | TX/RX pads |
| SWD | SWDIO, SWCLK, NRST, 3V3 sense, GND | Debug | 3V3 logic | Rescue/debug | Connector required |

## Factory Test

| Coverage | Required access | Notes |
| --- | --- | --- |
| Power rails | BAT, VMOT, 5V, 3V3, GND | Measured before motor enable |
| MCU identity | SWD or factory shell | Read firmware version and board identity |
| IMU | SPI and INT observable through firmware | WHOAMI and sample stability |
| Encoder | ENC_A/B input stimulus | Direction and count verification |
| Motor | EN/PWM/DIR and low-power jog | Must run below safe duty limit |
| CAN/RS485 | Loopback fixture | Confirms transceiver and direction control |
| Flash | Factory shell command | Read/write/erase verification |
| E-stop | E-stop input and motor disable | Must force fault or inhibited output |

## Design Rules

- Safety critical signals must not depend on optional HMI or expansion connectors.
- Host and ROS2 links must not expose raw PWM or driver enable control.
- Every external communication interface needs ESD consideration.
- At least one debug UART and SWD path must remain available after USB failure.
- Connector pin order and mechanical keying are decided during schematic and PCB review.
