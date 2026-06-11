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

- [V1 硬件架构](hardware-architecture.md)
- [V1 模块契约](module-contracts.md)
- [V1 canonical 控制板](v1-canonical-board.md)
- [V1 外设资源分配](v1-resource-allocation.md)
- [电源树](power-tree.md)

## 评审入口

硬件评审按三层进入：

1. 架构层：确认电源域、控制域、运动域、传感域、通信域、安全域和工厂测试域的边界。
2. 模块层：确认每个模块的输入、输出、固件依赖、测试点和失败模式。
3. 接口层：确认电源、控制、通信和工厂测试接口的信号契约。

仓库中的 `hardware/interfaces/interface-matrix.md` 记录 V1 接口矩阵。它只冻结功能和电气意图，不冻结最终连接器型号、pinout 或 PCB 布局。

## V1 延后能力

- 完整无刷 FOC。
- 视觉 AI。
- 自主导航。
- MicroSD。
- ESP32-S3 通信协处理器实装。
- 完整 PCB 文件。
