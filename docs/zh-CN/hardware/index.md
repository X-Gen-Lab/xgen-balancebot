# 硬件设计

BalanceBot-X 的硬件目标不是单一两轮平衡车，而是一个可演进的机器人 MCU 控制平台。V1 以 canonical 控制板为核心，优先服务两轮平衡验证，同时保留机器人底座的扩展能力。

## 先读页面

- [硬件完整实现路径](implementation-path.md)
- [原理图前评审包](schematic-pre-review-package.md)
- [V1 器件选型基线](component-selection-baseline.md)
- [原理图评审清单](schematic-review-checklist.md)
- [V1 pin 候选映射](v1-pin-candidate-map.md)
- [V1 接口矩阵](interface-matrix.md)
- [安全阈值与实时预算](safety-threshold-budget.md)
- [测试点布局草图](test-point-layout-sketch.md)
- [V1 物理实现](v1-physical-realization.md)
- [V1 最终验收](v1-final-acceptance.md)
- [PCB 层叠与布局](pcb-stackup-and-layout.md)
- [装配、线束与工装](assembly-harness-and-fixture.md)
- [PCB Release Package](pcb-release-package.md)
- [PCB Release Checklist](pcb-release-checklist.md)
- [V1 硬件架构](hardware-architecture.md)
- [V1 模块契约](module-contracts.md)
- [V1 canonical 控制板](v1-canonical-board.md)
- [V1 工程文件结构](v1-engineering-files.md)
- [V1 外设资源分配](v1-resource-allocation.md)
- [电源树](power-tree.md)
- [电源系统](power-system.md)
- [电机系统](motor-system.md)
- [IMU 与传感器](imu-and-sensors.md)
- [通信接口](communication-interfaces.md)
- [安全与保护](safety-and-protection.md)
- [调试与工厂测试](debug-and-factory-test.md)
- [BOM 方向](bom-direction.md)

## 评审入口

硬件评审按三层推进：

1. 架构层：确认电源域、控制域、运动域、传感域、通信域、安全域和工厂测试域的边界。
2. 模块层：确认每个模块的输入、输出、固件依赖、测试点和失败模式。
3. 接口层：确认电源、控制、通信和测试接口的信号意图。

`interface-matrix.md` 记录 V1 接口矩阵。它只冻结功能和电气意图，不冻结最终连接器型号、pinout 或 PCB 布局。

## V1 延后能力

- 完整无刷 FOC
- 视觉 AI
- 自主导航
- MicroSD
- ESP32-S3 通信协处理器实装
- 完整 PCB 文件
