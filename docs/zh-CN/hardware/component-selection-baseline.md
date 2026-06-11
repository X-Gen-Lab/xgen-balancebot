# V1 器件选型基线

这份文档定义 V1 canonical 控制板进入原理图设计前的器件选型基线。它不是最终 BOM，也不是采购清单，而是让原理图、PCB、固件和测试团队在同一套器件假设上工作。

## 目标

- 明确每个关键模块的首选器件方向和备选策略。
- 明确器件选择背后的接口、固件、布局和测试影响。
- 避免原理图阶段反复更换关键器件导致资源分配失效。
- 保留供应链和功率等级调整空间。

## 冻结级别

| 级别 | 含义 |
| --- | --- |
| V1 baseline | 原理图设计默认按该方向展开。 |
| 备选 | 可替换，但必须保持接口和安全语义兼容。 |
| 延后 | 不进入 V1 原理图主目标，只保留扩展边界。 |

## 核心器件基线

| 模块 | V1 baseline | 备选 | 冻结理由 | 原理图影响 |
| --- | --- | --- | --- | --- |
| MCU | STM32H743 / STM32H750 | 同族 pin / 封装兼容型号 | 外设余量、定时器、DMA、FDCAN、USB、Zephyr 支持 | 时钟、boot、SWD、供电、去耦、外设复用 |
| IMU | ICM-42688-P | BMI088 | SPI 优先、INT 可用、适合姿态闭环 | SPI 独立、INT、低噪声布局、安装方向 |
| 有刷电机驱动 | DRV8871 方向 | BTS7960 模块化验证、按电机电流重选 | 降低 V1 bring-up 风险 | PWM/DIR/EN/FAULT、电流/故障采样、散热 |
| 电流检测 | INA226 方向 | INA219 或模拟采样方案 | 便于总线电流观测和故障记录 | I2C 或 ADC、采样电阻、Kelvin 走线 |
| CAN FD 收发器 | TCAN1042 方向 | TJA1051 系列等同类器件 | 工业总线扩展 | CANH/CANL、终端、ESD、STB/EN |
| RS485 收发器 | MAX3485 方向 | 同类 3V3 RS485 收发器 | 半双工工业接口 | A/B、DE/RE、ESD、终端策略 |
| 外部 Flash | W25Q64 | 同容量 SPI NOR | 参数、日志、黑匣子基础 | SPI2/SPI3、CS、擦写电源完整性 |
| OLED | SSD1306 | 无显示或同类 I2C OLED | 调试友好，不是安全关键 | I2C、5V/3V3 兼容、可选装 |
| USB-C | USB2.0 device 口 | USB Micro 仅限 V0 | 调试、CDC、日志导出 | CC、D+/D-、ESD、VBUS sense |
| E-stop | 独立按钮 / 回路 | 外部安全回路输入 | 安全链路一等入口 | 去抖、上拉/下拉、EXTI、硬件禁能 |

## 电源器件方向

| 电源块 | V1 方向 | 备注 |
| --- | --- | --- |
| 输入保护 | 保险丝、反接保护、TVS | 先冻结拓扑，具体料号按电流和封装评审 |
| VMOT / 12V | 电池派生或受控电机母线 | 需要急停和驱动禁能路径 |
| 5V buck | 同步 DCDC 优先 | 供外设、接口和部分模块 |
| 3V3 rail | DCDC + 必要后级滤波 / LDO | 产品版主 3V3 不使用 AMS1117 |
| 模拟采样 | 分压、RC、输入保护 | 采样值进入安全状态机 |

## 选型约束

- 关键器件必须有明确 datasheet、封装、供电和接口说明。
- 安全关键器件不能只依赖模块卖家描述。
- 电机驱动器按实际电机堵转电流、散热和保护能力重新评估。
- IMU 和电源器件的布局优先级高于 HMI 和扩展接口。
- 外部接口器件必须考虑 ESD、接地、端接和测试点。

## 固件影响

| 器件 | 固件依赖 |
| --- | --- |
| STM32H743/H750 | Zephyr board target、clock、pinmux、DMA、watchdog |
| IMU | SPI driver、INT path、sample timestamp、calibration |
| 电机驱动 | PWM driver、GPIO enable、fault input、safety gate |
| INA226 | I2C driver、current scale、fault threshold |
| Flash | SPI NOR、settings、blackbox log |
| CAN / RS485 | xgen-link transport、loopback test、bus diagnostics |

## 原理图评审问题

- 当前 baseline 是否能覆盖 V1 必选功能。
- 任一备选器件是否会破坏资源分配或接口矩阵。
- 关键器件是否都有测试点或可观测入口。
- 电源、IMU、电机驱动和通信收发器是否有布局约束。
- 是否有任何器件把 V1 推向 V2/V3 范围。

## 与其他文档关系

- [BOM 方向](bom-direction.md)
- [V1 外设资源分配](v1-resource-allocation.md)
- [V1 pin 候选映射](v1-pin-candidate-map.md)
- [V1 接口矩阵](interface-matrix.md)
- [原理图评审清单](schematic-review-checklist.md)

## Done When

- 原理图可以按 baseline 进入设计。
- 每个关键器件都有备选策略或明确的 V1 决策。
- 任一器件替换都能追溯到接口、固件和测试影响。
