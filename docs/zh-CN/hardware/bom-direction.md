# BOM 方向

V1 BOM 先定义方向，不在首版锁死所有料号。

详细 baseline 见 [V1 器件选型基线](component-selection-baseline.md)。本页保留快速方向，baseline 页用于原理图阶段评审。

| 模块 | 推荐方向 |
| --- | --- |
| MCU | STM32H743 / STM32H750 |
| IMU | ICM-42688-P / BMI088 |
| 电机驱动 | DRV8871 / BTS7960 |
| 电流检测 | INA226 |
| CAN transceiver | TCAN1042 |
| RS485 transceiver | MAX3485 |
| SPI Flash | W25Q64 |
| OLED | SSD1306 |
| TOF 扩展 | VL53L1X |
| 通信协处理器 | ESP32-S3 预留 |

## 选型原则

- 优先选择资料充分、可采购、社区或厂商支持较好的器件。
- 产品版电源器件优先同步 DCDC。
- 关键接口保留替代物料空间。
- 电机驱动按实际电机电流重新评估，不用验证模块参数替代产品设计。
