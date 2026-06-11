# V1 canonical 控制板

V1 canonical 控制板是 BalanceBot-X 的首个固定硬件载体。它不是最终产品全集，而是机器人 MCU 控制平台的第一块可评审、可开板、可 bring-up 的板。

## 板级职责

- 承载两轮平衡的实时控制闭环。
- 提供电源、采样、通信、安全和调试基础设施。
- 作为 V0 验证结果回填后的 canonical 目标板。
- 为 V2/V3 的平台扩展保留余量，但不在 V1 里一次性做完所有变体。

## 主要模块

| 模块 | V1 选择 | 说明 |
| --- | --- | --- |
| MCU | STM32H743/H750 | 高性能、外设余量大、适合 Zephyr |
| 电机 | 2 路有刷直流电机 | 降低首版 bring-up 风险 |
| 编码器 | 2 路 AB 相 | 速度和里程计输入 |
| IMU | ICM-42688-P / BMI088 | SPI 优先，预留 INT |
| 电流检测 | INA226 | 总线或电机电流监测 |
| CAN | TCAN1042 | CAN FD 物理层 |
| RS485 | MAX3485 | 半双工工业接口 |
| Flash | W25Q64 | 参数和日志 |
| 显示 | SSD1306 OLED | 调试状态显示 |

## 板上子系统

### 控制子系统

- MCU 时钟、复位、boot、SWD、debug UART。
- Watchdog 与救援启动路径。
- Zephyr board target 所需的最小硬件资源。

### 动力子系统

- 3S/4S 电池输入。
- 12V 电机电源。
- 5V 外设电源。
- 3V3 MCU / 传感器电源。
- 保护、采样、急停和受控关断。

### 运动子系统

- 左右电机 PWM、方向、使能、故障反馈。
- 编码器 A/B 输入。
- 电流与堵转观测。

### 感知子系统

- SPI IMU。
- INT 中断。
- 低速传感器扩展接口。
- 校准与零偏保存。

### 通信子系统

- USB-C CDC。
- CAN FD。
- RS485。
- UART debug。
- SWD。

### 工厂测试子系统

- 电源轨测量点。
- IMU / 编码器 / 电机 / Flash 验证入口。
- loopback 和故障导出路径。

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
- 工厂测试入口与正常平衡路径隔离。

## 设计约束

- V1 只冻结 canonical 控制板功能，不冻结最终 pinout。
- 电机 PWM、编码器、IMU、急停和电源采样优先于显示、蜂鸣器和扩展传感器。
- 上位机和 ROS2 只能通过 xgen-link 表达命令意图，不能绕过 MCU 安全状态机。
- 工厂测试入口必须独立于正常平衡应用，避免测试逻辑污染控制逻辑。
- 所有安全相关输入和电机关闭路径必须能在原理图中被单独追踪。

## 原理图前必须确认

| 项目 | 确认内容 |
| --- | --- |
| 电源 | 3S/4S 输入、12V、5V、3V3、采样、保护和测试点 |
| 控制 | STM32H743/H750 时钟、reset、boot、SWD、debug UART |
| 运动 | 两路电机驱动、PWM、DIR、EN、FAULT、编码器 A/B |
| 传感 | SPI IMU、INT、安装方向、低速传感器扩展 |
| 通信 | USB-C CDC、CAN FD、RS485、UART 的保护和测试入口 |
| 安全 | 急停、低压、过流、过温、堵转、通信超时、watchdog |
| 工厂测试 | 电源轨、通信 loopback、IMU、编码器、电机点动、Flash |

## Done When

- V1 模块契约可以映射到原理图每个功能块。
- 关键接口都能在 `hardware/interfaces/interface-matrix.md` 中找到信号级契约。
- 硬件评审能独立回答 M1 验收清单中的资源、电源、安全、host 边界和工厂测试问题。
- canonical 板可以直接驱动后续 schematic、PCB 和 bring-up 任务分解。
