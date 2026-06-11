# V1 接口矩阵

这份矩阵记录 BalanceBot-X V1 的功能和电气接口契约。它冻结的是接口意图和安全边界，不冻结最终连接器型号、pin 顺序或 PCB 位置。

## 冻结级别

| 级别 | 含义 |
| --- | --- |
| 功能意图 | V1 需要哪些信号、这些信号要完成什么行为。 |
| 电气意图 | 电压域、保护方向、测试入口和安全关系已经确定。 |
| 机械待定 | 最终连接器型号、pin 排布和板上位置留到 schematic / PCB 评审。 |

## 电源接口

| 接口 | 信号 | 方向 | 电压域 | 安全关键 | 测试入口 |
| --- | --- | --- | --- | --- | --- |
| 电池输入 | BAT+、BAT-、GND | 输入 | 3S/4S 电池 | 是 | BAT+、BAT-、保护后 BAT |
| 电机母线 | VMOT / 12V、GND | 输出 / 板内 | 电池派生 | 是 | VMOT、motor GND |
| 逻辑电源 | 5V、3V3、GND | 输出 / 板内 | 稳压输出 | 是 | 5V、3V3、GND |
| 电源采样 | VBAT_ADC、CURRENT_SENSE、NTC | MCU 输入 | 3V3 ADC | 是 | 保护 / 滤波后的采样节点 |

## 运动接口

| 接口 | 信号 | 方向 | 电压域 | 安全关键 | 测试入口 |
| --- | --- | --- | --- | --- | --- |
| 左电机 | MOTOR_L+、MOTOR_L- | 输出 | VMOT | 是 | 电机输出焊盘 |
| 右电机 | MOTOR_R+、MOTOR_R- | 输出 | VMOT | 是 | 电机输出焊盘 |
| 驱动控制 | PWM_L/R、DIR_L/R、EN_L/R、FAULT_L/R | MCU -> driver / driver -> MCU | 3V3 | 是 | PWM、EN、FAULT |
| 电流监测 | IMOT 或 IBUS sense | 输入到 MCU | 3V3 ADC / I2C | 是 | 采样输出 |

## 编码器接口

| 接口 | 信号 | 方向 | 电压域 | 安全关键 | 测试入口 |
| --- | --- | --- | --- | --- | --- |
| 左编码器 | ENC_L_A、ENC_L_B、VENC、GND | 输入 | 3V3 或 5V tolerant | 控制关键 | A/B 探针点 |
| 右编码器 | ENC_R_A、ENC_R_B、VENC、GND | 输入 | 3V3 或 5V tolerant | 控制关键 | A/B 探针点 |

## IMU 与传感接口

| 接口 | 信号 | 方向 | 电压域 | 安全关键 | 测试入口 |
| --- | --- | --- | --- | --- | --- |
| 主 IMU | SPI_SCK、SPI_MISO、SPI_MOSI、IMU_CS、IMU_INT | 双向 / 输入 | 3V3 | 控制关键 | SPI 和 INT 焊盘 |
| 低速传感总线 | I2C_SCL、I2C_SDA、3V3/5V、GND | 双向 | 3V3 或 5V | 否 | I2C 焊盘 |
| 扩展 SPI | SPI_SCK、MISO、MOSI、CS、3V3、GND | 双向 | 3V3 | 否 | SPI 焊盘 |

## 通信接口

| 接口 | 信号 | 方向 | 电压域 | 安全关键 | 测试入口 |
| --- | --- | --- | --- | --- | --- |
| USB-C | D+、D-、CC、VBUS sense、GND | 双向 | USB | 不直接控制电机 | USB 测试点 |
| CAN FD | CANH、CANL、STB/EN 可选 | 双向 | CAN 物理层 | 平台关键 | CANH/CANL 焊盘 |
| RS485 | A、B、DE、RE 可选 | 双向 | RS485 物理层 | 不直接控制电机 | A/B/DE 焊盘 |
| UART debug | TX、RX、GND | 双向 | 3V3 | 救援 / 调试 | TX/RX 焊盘 |
| SWD | SWDIO、SWCLK、NRST、3V3 sense、GND | 调试 | 3V3 | 救援 / 下载 | 必须有连接器 |

## 工厂测试接口

| 覆盖项 | 必要访问 | 说明 |
| --- | --- | --- |
| 电源轨 | BAT、VMOT、5V、3V3、GND | 上电前和电机使能前必须可测 |
| MCU 身份 | SWD 或 factory shell | 读取固件版本和板卡身份 |
| IMU | SPI 和 INT，结合固件检查 | WHOAMI 和采样稳定性 |
| 编码器 | ENC_A/B 刺激输入 | 方向和计数验证 |
| 电机 | EN/PWM/DIR 低功率点动 | 必须低于安全占空比 |
| CAN / RS485 | loopback fixture | 验证收发器和方向控制 |
| Flash | factory shell 命令 | 读 / 写 / 擦除验证 |
| 急停 | E-stop 输入和电机禁能 | 必须强制 fault 或禁止输出 |

## 设计规则

- 安全关键信号不能依赖可选 HMI 或扩展连接器。
- Host 和 ROS2 不能暴露 raw PWM 或驱动使能控制。
- 每个外部通信接口都需要 ESD 评审。
- 至少保留一条 debug UART 和 SWD 路径，不依赖 USB 生存。
- 连接器 pin 顺序和机械 keying 在 schematic / PCB 评审阶段冻结。

## 与其他文档关系

- [V1 外设资源分配](v1-resource-allocation.md)
- [V1 canonical 控制板](v1-canonical-board.md)
- [电源树](power-tree.md)
- [安全与保护](safety-and-protection.md)
- [调试与工厂测试](debug-and-factory-test.md)

## Done When

- 每个 V1 接口都能追溯到功能、信号和安全边界。
- 原理图工程师可以直接用这份矩阵开始做接口归位。
- 工厂测试和 bring-up 都能从这份矩阵找到测点和验证入口。
