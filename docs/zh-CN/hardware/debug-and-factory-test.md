# 调试与工厂测试

V1 从文档阶段就预留调试和量产测试能力。

## 调试接口

- SWD。
- UART debug。
- USB-C CDC。
- Boot mode。
- 状态 LED。
- 蜂鸣器。
- OLED。

## 测试点

- BAT+ / BAT-。
- 12V、5V、3.3V。
- MCU reset 和 boot。
- SWDIO / SWCLK。
- IMU SPI。
- CAN TX/RX。
- RS485 TX/RX/DE。
- 电机驱动 enable。
- 编码器 A/B。

## 工厂测试模式

工厂测试模式独立于平衡应用，用于：

- 电源轨检测。
- IMU 通信检测。
- 编码器输入检测。
- 电机低功率点动。
- CAN/RS485 loopback。
- Flash 读写。
- 故障日志导出。

