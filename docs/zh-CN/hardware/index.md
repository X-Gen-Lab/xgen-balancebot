# 硬件设计

BalanceBot-X V1 硬件目标是定义一块 canonical 机器人 MCU 控制板。它优先服务两轮平衡车验证，同时保留机器人平台扩展能力。

## V1 必选能力

- STM32H743 / STM32H750 主控。
- 3S/4S 锂电输入和多路电源轨。
- 两路有刷直流电机驱动。
- 两路 AB 相编码器。
- SPI IMU。
- USB-C、CAN FD、RS485、UART。
- 急停、低压、过流、过温、堵转、watchdog。
- SWD、UART debug、测试点、工厂测试入口。

## 先读页面

- [V1 canonical 控制板](v1-canonical-board.md)
- [V1 外设资源分配](v1-resource-allocation.md)
- [电源树](power-tree.md)

## V1 延后能力

- 完整无刷 FOC。
- 视觉 AI。
- 自主导航。
- MicroSD。
- ESP32-S3 通信协处理器实装。
- 完整 PCB 文件。

