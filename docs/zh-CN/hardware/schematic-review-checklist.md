# 原理图评审清单

这份清单用于 V1 canonical 控制板 schematic review。它把架构、接口矩阵、资源分配、器件基线和安全阈值收敛成可逐项签核的问题。

## 使用方式

- 原理图评审前由设计者自查。
- 评审会议中逐项确认。
- 任一阻塞项未关闭，不进入 PCB layout。
- 评审结论必须记录版本、commit、参与人和遗留问题。

## 评审输入

- [V1 器件选型基线](component-selection-baseline.md)
- [V1 外设资源分配](v1-resource-allocation.md)
- [V1 pin 候选映射](v1-pin-candidate-map.md)
- [V1 接口矩阵](interface-matrix.md)
- [安全阈值与实时预算](safety-threshold-budget.md)
- [测试点布局草图](test-point-layout-sketch.md)
- [PCB 层叠与布局](pcb-stackup-and-layout.md)

## 1. 电源与保护

- [ ] 3S/4S 电池输入、保险丝、反接保护和 TVS 已表达。
- [ ] VMOT / 12V、5V、3V3 的供电对象清晰。
- [ ] 3V3 主电源没有使用 AMS1117 作为产品版主方案。
- [ ] VBAT、current、NTC 采样有分压、滤波和输入保护。
- [ ] 急停能让电机输出进入禁止或受控关闭。
- [ ] 所有电源轨都有测试点。

## 2. MCU 与救援路径

- [ ] STM32H743/H750 的供电、去耦、时钟、reset 和 boot 路径完整。
- [ ] SWD 长期保留且可接触。
- [ ] 至少一条 debug UART 不依赖 USB。
- [ ] watchdog reset 后电机默认禁能。
- [ ] boot mode 支持恢复刷机或救援。

## 3. 运动控制

- [ ] 左右电机 PWM、DIR、EN、FAULT 已独立表达。
- [ ] 电机 EN 默认关闭，且能被 safety gate 抢占。
- [ ] 电机电流或总线电流采样进入安全链路。
- [ ] 左右编码器 A/B 进入硬件计数或等效高优先级路径。
- [ ] 电机和编码器方向可以在 bring-up 中成对校验。

## 4. IMU 与传感

- [ ] 主 IMU 使用 SPI 优先链路。
- [ ] IMU INT 有独立中断入口。
- [ ] IMU 安装方向和坐标系能进入装配与校准文档。
- [ ] IMU 电源和地参考避开大电流噪声。
- [ ] 扩展传感器不抢占 IMU 实时资源。

## 5. 通信与外部接口

- [ ] USB-C 有 CC、VBUS sense、ESD 和 D+/D- 保护策略。
- [ ] CAN FD 有收发器、终端策略、ESD 和测试点。
- [ ] RS485 有 DE/RE 方向控制、终端策略和测试点。
- [ ] UART debug 和 factory shell 的权限边界清晰。
- [ ] Host / ROS2 没有 raw PWM 或 driver enable 控制入口。

## 6. 存储、HMI 与扩展

- [ ] W25Q64 或等价 SPI Flash 不与 IMU 抢关键实时链路。
- [ ] Flash 写入失败有参数回滚或恢复策略入口。
- [ ] OLED、蜂鸣器、LED、按键不占用安全关键资源。
- [ ] 扩展接口不会影响 V1 必选功能。

## 7. 安全链路

- [ ] 急停、低压、过流、过温、堵转、IMU 异常、通信超时和 watchdog 都有入口。
- [ ] `fault` 状态下电机不能自动恢复。
- [ ] 严重故障清除需要显式确认。
- [ ] safety gate 优先级高于 balance control。
- [ ] 每个安全输入都有测试点或注入路径。

## 8. 工厂测试与 DFT

- [ ] 电源轨、IMU、编码器、电机、通信、Flash 和急停都有测试入口。
- [ ] 工厂测试模式独立于正常平衡应用。
- [ ] CAN / RS485 loopback 可以通过夹具或工装执行。
- [ ] 校准值和故障日志可导出。
- [ ] 测试点适合探针或弹针夹具。

## 9. PCB 前置约束

- [ ] IMU 远离 DCDC、电机输出和大电流回流。
- [ ] 电源、模拟采样和控制信号有可解释回流路径。
- [ ] 外部接口保护器件靠近连接器。
- [ ] 固定孔、结构禁布区和线束出口已给 PCB 约束。
- [ ] 功率器件有散热策略。

## 阻塞项定义

以下问题必须在进入 PCB layout 前关闭：

- 电机关闭路径不明确。
- 急停需要 host 或 ROS2 才能生效。
- 电源采样不能进入安全状态机。
- IMU 资源与非关键外设冲突。
- SWD / UART 救援路径缺失。
- 工厂测试无法独立执行。
- 测试点无法覆盖关键安全输入。

## 评审输出

| 输出 | 内容 |
| --- | --- |
| 结论 | Pass / Pass with actions / Blocked |
| 行动项 | 负责人、截止时间、关闭证据 |
| 冻结项 | 已冻结接口、器件和电源路径 |
| 遗留项 | 留到 PCB、bring-up 或 V2 的非阻塞事项 |
| 追溯 | 原理图版本、commit、评审日期 |

## Done When

- 原理图评审可以按这份清单逐项签核。
- 所有阻塞项都有关闭标准。
- 评审通过后可以进入 PCB layout，而不是继续停在规划阶段。
