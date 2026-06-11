# V1 canonical 控制板

V1 canonical 控制板以 STM32H743/H750 为主控，目标是覆盖机器人 MCU 控制板的核心外设组合。

## 主要模块

| 模块 | V1 选择 | 说明 |
| --- | --- | --- |
| MCU | STM32H743/H750 | 高性能、外设余量大、适合 Zephyr |
| 电机 | 2 路有刷直流电机 | 降低首版 bring-up 风险 |
| 编码器 | 2 路 AB 相 | 速度和里程计输入 |
| IMU | ICM-42688-P / BMI088 | SPI 优先，预留 INT |
| 电流检测 | INA226 | 总线或电机电流监测 |
| CAN | TCAN1042 | CAN FD 物理层方向 |
| RS485 | MAX3485 | 半双工工业接口 |
| Flash | W25Q64 | 参数和日志 |
| 显示 | SSD1306 OLED | 调试状态显示 |

## 板级接口

- 2 个 Motor 接口。
- 2 个 Encoder 接口。
- 2 个 CAN 接口。
- 1 个 RS485 接口。
- 2 个 UART 扩展接口。
- 2 个 I2C 扩展接口。
- 1 个 SPI 扩展接口。
- 4 个 Servo PWM 接口。
- 4 个 ADC/GPIO 扩展接口。
- 1 个 USB-C。
- 1 个 SWD。
- 1 个 ESP32-S3 模块预留接口。
- 1 个 Host connector 预留接口。

## 评审重点

- 功率回路与信号回路分区。
- IMU 远离电机驱动和 DCDC 噪声源。
- 电源轨测试点可访问。
- 电机输出、外部接口、USB-C、CAN、RS485 具备 ESD/浪涌考虑。
- 急停链路具备硬件优先级。

